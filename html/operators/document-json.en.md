# JSON data

JSON data — the cJSON, Jansson, jsmn and netCDF libraries.

[All operator groups](../operators.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document.json`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Jansson | [Help](../../docs/core_catalog/bindings/acoustic_jansson.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_jansson.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L64156) | Parse, build and serialize JSON with reference-counted values. |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L65426) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| cJSON | [Help](../../docs/core_catalog/bindings/systems_cjson.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_cjson.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L63084) | JSON parsing and construction use an owned tree of cJSON nodes. |
| jsmn | [Help](../../docs/core_catalog/bindings/systems_jsmn.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_jsmn.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L65371) | A small allocation-free JSON tokenizer whose tokens are offsets into the caller's original text. |

<a id="adapter-examples"></a>
## Adapter examples in LMX

- [Retrieving allocation and deallocation functions through `json_get_alloc_funcs`](../../docs/core_catalog/signatures/examples/callback_cells.lm2#L8)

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

- [`document.json\NCJparse`](../../docs/core_catalog/bindings/document.lm2#L65450)

  Parse a string to NCjson

  **Call shape [`NCJparse`](../../docs/core_catalog/bindings/document.lm2#L65450):**

  ```lm2
  document.json\netcdf\NCJparse(input_text input_flags input_jsonp)
  ```

  **C implementation:** [ncjson.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-143)

  Source: [ncjson.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-71) · [LMX adapter: document.lm2:65440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65440) · [ncjson.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-72) · [LMX adapter: document.lm2:65440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65440)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c9bf49a1a6b15e60).

  <a id="reading-method-capi_c9bf49a1a6b15e60"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.json\NCJparsen`](../../docs/core_catalog/bindings/document.lm2#L65719)

  Parse a counted string to NCjson

  **Call shape [`NCJparsen`](../../docs/core_catalog/bindings/document.lm2#L65719):**

  ```lm2
  document.json\netcdf\NCJparsen(input_len input_text input_flags input_jsonp)
  ```

  **C implementation:** [ncjson.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-150)

  Source: [ncjson.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-74) · [LMX adapter: document.lm2:65707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65707) · [ncjson.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-75) · [LMX adapter: document.lm2:65707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65707)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_528ac750b599817b).

  <a id="reading-method-capi_528ac750b599817b"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.json\Parse`](../../docs/core_catalog/bindings/document.lm2#L63290)

  Supply a block of JSON, and this returns a cJSON object you can interrogate.

  **Call shape [`cJSON_Parse`](../../docs/core_catalog/bindings/document.lm2#L63290):**

  ```lm2
  document.json\cjson\Parse(input_value)
  ```

  **C implementation:** [cJSON.c:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1222)

  Source: [cJSON.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-153) · [LMX adapter: document.lm2:63284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63284) · [cJSON.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-154) · [LMX adapter: document.lm2:63284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63284)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_c222152e596a3f84).

  <a id="reading-method-capi_c222152e596a3f84"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`document.json\ParseWithLength`](../../docs/core_catalog/bindings/document.lm2#L63532)

  **Call shape [`cJSON_ParseWithLength`](../../docs/core_catalog/bindings/document.lm2#L63532):**

  ```lm2
  document.json\cjson\ParseWithLength(input_value input_buffer_length)
  ```

  <a id="worked-capi_38d234b288ea6b0c"></a>
  **LMX example · `cJSON_ParseWithLength`**

  Save the address returned by `ParseWithLength` and check it before accessing the data.

  ```lm2
  address :@document.json\cjson\cJSON document.json\cjson\ParseWithLength(givenValue buffer_length)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [cJSON.c:1227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1227)

  Source: [cJSON.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-155) · [LMX adapter: document.lm2:63525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63525)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_38d234b288ea6b0c).

  <a id="reading-method-capi_38d234b288ea6b0c"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`document.json\ParseWithLengthOpts`](../../docs/core_catalog/bindings/document.lm2#L63550)

  **Call shape [`cJSON_ParseWithLengthOpts`](../../docs/core_catalog/bindings/document.lm2#L63550):**

  ```lm2
  document.json\cjson\ParseWithLengthOpts(input_value input_buffer_length input_return_parse_end input_require_null_terminated)
  ```

  **C implementation:** [cJSON.c:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1142)

  Source: [cJSON.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-159) · [LMX adapter: document.lm2:63537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63537)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_2f39b2e2b0a8865a).

  <a id="reading-method-capi_2f39b2e2b0a8865a"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`document.json\ParseWithOpts`](../../docs/core_catalog/bindings/document.lm2#L63508)

  If you supply a ptr in return_parse_end and parsing fails, then return_parse_end will contain a pointer to the error so will match cJSON_GetErrorPtr().

  **Call shape [`cJSON_ParseWithOpts`](../../docs/core_catalog/bindings/document.lm2#L63508):**

  ```lm2
  document.json\cjson\ParseWithOpts(input_value input_return_parse_end input_require_null_terminated)
  ```

  **C implementation:** [cJSON.c:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1126)

  Source: [cJSON.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-157) · [LMX adapter: document.lm2:63495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63495) · [cJSON.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-158) · [LMX adapter: document.lm2:63495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63495)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_dd90774df991f74c).

  <a id="reading-method-capi_dd90774df991f74c"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`document.json\jsmn_parse`](../../docs/core_catalog/bindings/document.lm2#L65389)

  Run JSON parser. It parses a JSON data string into and array of tokens, each describing a single JSON object.

  **Call shape [`jsmn_parse`](../../docs/core_catalog/bindings/document.lm2#L65389):**

  ```lm2
  document.json\jsmn\jsmn_parse(input_parser input_js input_len input_tokens input_num_tokens)
  ```

  **Implementation in header:** [jsmn.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=en#line-265) · [LMX adapter: document.lm2:65375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65375)

  Source: [jsmn.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=en#line-94) · [LMX adapter: document.lm2:65375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65375) · [jsmn.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=en#line-99) · [LMX adapter: document.lm2:65375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65375)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_jsmn.md#method-capi_b68087f984a35ebb).

  <a id="reading-method-capi_b68087f984a35ebb"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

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
          inputBytes :[]char "{\"ok\":true,\"n\":7}\0"
          const: input :@char @inputBytes[0]
          parser :document.json\jsmn\jsmn_parser
          tokens :@document.json\jsmn\jsmntok_t standard.malloc(8 * sizeof(document.json\jsmn\jsmntok_t))
          standard.assert(tokens != 0)
          document.json\jsmn_init(@parser)
          standard.assert(document.json\jsmn_parse(@parser, input, 10, tokens, 8) = jsmn.JSMN_ERROR_PART())
          count :int document.json\jsmn_parse(@parser, input, standard.strlen(input), tokens, 8)
          standard.assert(count = 5)
          standard.free(tokens)
          standard.assert(count = 5)
          standard.puts("incomplete -> complete: 5 tokens")
          return: 0
  ```

  The first call returns JSMN_ERROR_PART and the second returns five tokens for the complete object. Tokens refer to slices of the original string, so retain both the input and token buffer while parsing.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jsmn_incremental.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jsmn_incremental.lm3&lang=en&ref=main#line-1)

- [`document.json\load_callback`](../../docs/core_catalog/bindings/document.lm2#L64321)

  **Call shape [`json_load_callback`](../../docs/core_catalog/bindings/document.lm2#L64321):**

  ```lm2
  document.json\jansson\load_callback(input_callback input_data input_flags input_error)
  ```

  **C implementation:** [load.c:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=en#line-1081)

  Source: [jansson.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-376) · [LMX adapter: document.lm2:64308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64308)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_acbecc7c12490e3c).

  <a id="reading-method-capi_acbecc7c12490e3c"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`document.json\load_file`](../../docs/core_catalog/bindings/document.lm2#L64260)

  **Call shape [`json_load_file`](../../docs/core_catalog/bindings/document.lm2#L64260):**

  ```lm2
  document.json\jansson\load_file(input_path input_flags input_error)
  ```

  **C implementation:** [load.c:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=en#line-1031)

  Source: [jansson.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-374) · [LMX adapter: document.lm2:64250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64250)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_36896f715ddbdb93).

  <a id="reading-method-capi_36896f715ddbdb93"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`document.json\loadb`](../../docs/core_catalog/bindings/document.lm2#L64276)

  **Call shape [`json_loadb`](../../docs/core_catalog/bindings/document.lm2#L64276):**

  ```lm2
  document.json\jansson\loadb(input_buffer input_buflen input_flags input_error)
  ```

  **C implementation:** [load.c:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=en#line-943)

  Source: [jansson.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-368) · [LMX adapter: document.lm2:64265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64265)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_5bf3eaac1de535e5).

  <a id="reading-method-capi_5bf3eaac1de535e5"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`document.json\loadf`](../../docs/core_catalog/bindings/document.lm2#L64360)

  **Call shape [`json_loadf`](../../docs/core_catalog/bindings/document.lm2#L64360):**

  ```lm2
  document.json\jansson\loadf(input_input input_flags input_error)
  ```

  **C implementation:** [load.c:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=en#line-968)

  Source: [jansson.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-370) · [LMX adapter: document.lm2:64350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64350)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_e3b35f6ca70aec5d).

  <a id="reading-method-capi_e3b35f6ca70aec5d"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`document.json\loadfd`](../../docs/core_catalog/bindings/document.lm2#L64303)

  **Call shape [`json_loadfd`](../../docs/core_catalog/bindings/document.lm2#L64303):**

  ```lm2
  document.json\jansson\loadfd(input_input input_flags input_error)
  ```

  **C implementation:** [load.c:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=en#line-1003)

  Source: [jansson.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-372) · [LMX adapter: document.lm2:64293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64293)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_28c0cf96ce9ee470).

  <a id="reading-method-capi_28c0cf96ce9ee470"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`document.json\loads`](../../docs/core_catalog/bindings/document.lm2#L64246)

  **Call shape [`json_loads`](../../docs/core_catalog/bindings/document.lm2#L64246):**

  ```lm2
  document.json\jansson\loads(input_input input_flags input_error)
  ```

  **C implementation:** [load.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fload.c&lang=en#line-902)

  Source: [jansson.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-366) · [LMX adapter: document.lm2:64236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64236)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_3e2b03b8970c9712).

  <a id="reading-method-capi_3e2b03b8970c9712"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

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
          []char:
              duplicateKeysJson := "{\"mode\":\"safe\",\"mode\":\"fast\"}\0"
              validJson := "{\"name\":\"\\u03b1\",\"count\":42}\0"
              nameKey := "name\0"
              countKey := "count\0"
          invalid :@document.json\jansson\json_t document.json\loads(@duplicateKeysJson[0], jansson.JSON_REJECT_DUPLICATES(), 0)
          standard.assert(invalid = 0)
          root :@document.json\jansson\json_t document.json\loads(@validJson[0], jansson.JSON_REJECT_DUPLICATES(), 0)
          standard.assert(root != 0)
          const: name :@char document.json\string_value(document.json\object_get(root, @nameKey[0]))
          standard.assert(name != 0 && standard.strcmp(name, "α") = 0)
          standard.assert(document.json\integer_value(document.json\object_get(root, @countKey[0])) = 42)
          standard.assert(standard.strcmp(name "α") = 0)
          standard.puts("decoded name: α")
          document.json\decref(root)
          return: 0
  ```

  The duplicate-key document is rejected. The valid document yields the string α and count 42; the string belongs to the tree and is read before that tree is released.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jansson_strict_decode.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jansson_strict_decode.lm3&lang=en&ref=main#line-1)

<a id="example-capi_b68087f984a35ebb"></a>
### LMX example · `jsmn_parse`

Initialize the parser with `jsmn_init`. The object `{"a":1}` occupies seven bytes. Reserve three token records to describe its parts.

```lm2
ReadJsonObject:
    parser :@document.json\jsmn\jsmn_parser
    const: json :@char
    tokens :@document.json\jsmn\jsmntok_t
    return: int
    run:
        const: length :size_t 7
        const: capacity :uint 3
        return: document.json\jsmn\jsmn_parse(parser json length tokens capacity)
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

- [`document.json\cJSONUtils_SortObject`](../../docs/core_catalog/bindings/document.lm2#L63163)

  Sorts the members of the object into alphabetical order.

  **Call shape [`cJSONUtils_SortObject`](../../docs/core_catalog/bindings/document.lm2#L63163):**

  ```lm2
  document.json\cjson\cJSONUtils_SortObject(input_object)
  ```

  **C implementation:** [cJSON_Utils.c:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1311)

  Source: [cJSON_Utils.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-80) · [LMX adapter: document.lm2:63158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63158) · [cJSON_Utils.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-81) · [LMX adapter: document.lm2:63158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63158)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_fefb9b455083d88c).

  <a id="reading-method-capi_fefb9b455083d88c"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\AddArrayToObject`](../../docs/core_catalog/bindings/document.lm2#L63362)

  **Call shape [`cJSON_AddArrayToObject`](../../docs/core_catalog/bindings/document.lm2#L63362):**

  ```lm2
  document.json\cjson\AddArrayToObject(input_object input_name)
  ```

  **C implementation:** [cJSON.c:2231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2231)

  Source: [cJSON.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-278) · [LMX adapter: document.lm2:63355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63355)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_c928ad112b484a48).

  <a id="reading-method-capi_c928ad112b484a48"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.json\AddBoolToObject`](../../docs/core_catalog/bindings/document.lm2#L63402)

  **Call shape [`cJSON_AddBoolToObject`](../../docs/core_catalog/bindings/document.lm2#L63402):**

  ```lm2
  document.json\cjson\AddBoolToObject(input_object input_name input_boolean)
  ```

  **C implementation:** [cJSON.c:2171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2171)

  Source: [cJSON.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-273) · [LMX adapter: document.lm2:63393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63393)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_ae503c3f6aa00f53).

  <a id="reading-method-capi_ae503c3f6aa00f53"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\AddFalseToObject`](../../docs/core_catalog/bindings/document.lm2#L63368)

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

  **Call shape [`cJSON_AddFalseToObject`](../../docs/core_catalog/bindings/document.lm2#L63368):**

  ```lm2
  document.json\cjson\AddFalseToObject(input_object input_name)
  ```

  **C implementation:** [cJSON.c:2159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2159)

  Source: [cJSON.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-272) · [LMX adapter: document.lm2:63355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63355) · [test.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=en#line-174)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_619bfe8fef63a269).

  <a id="reading-method-capi_619bfe8fef63a269"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\AddItemReferenceToObject`](../../docs/core_catalog/bindings/document.lm2#L63680)

  **Call shape [`cJSON_AddItemReferenceToObject`](../../docs/core_catalog/bindings/document.lm2#L63680):**

  ```lm2
  document.json\cjson\AddItemReferenceToObject(input_object input_string input_item)
  ```

  **C implementation:** [cJSON.c:2125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2125)

  Source: [cJSON.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-236) · [LMX adapter: document.lm2:63671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63671)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_ccb9c7b509eb5562).

  <a id="reading-method-capi_ccb9c7b509eb5562"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\AddItemToObject`](../../docs/core_catalog/bindings/document.lm2#L63687)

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

  **Call shape [`cJSON_AddItemToObject`](../../docs/core_catalog/bindings/document.lm2#L63687):**

  ```lm2
  document.json\cjson\AddItemToObject(input_object input_string input_item)
  ```

  **C implementation:** [cJSON.c:2104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2104)

  Source: [cJSON.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-229) · [LMX adapter: document.lm2:63671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63671) · [test.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=en#line-169)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_a7bba9352476a968).

  <a id="reading-method-capi_a7bba9352476a968"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\AddItemToObjectCS`](../../docs/core_catalog/bindings/document.lm2#L63697)

  Use this when string is definitely const (i.e. a literal, or as good as), and will definitely survive the cJSON object. WARNING: When this function was used, make sure to always check that (item->type & cJSON_StringIsConst) is zero before writing to `item->string`

  **Call shape [`cJSON_AddItemToObjectCS`](../../docs/core_catalog/bindings/document.lm2#L63697):**

  ```lm2
  document.json\cjson\AddItemToObjectCS(input_object input_string input_item)
  ```

  **C implementation:** [cJSON.c:2110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2110)

  Source: [cJSON.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-230) · [LMX adapter: document.lm2:63671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63671) · [cJSON.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-233) · [LMX adapter: document.lm2:63671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63671)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_8f0b8b8e2e420729).

  <a id="reading-method-capi_8f0b8b8e2e420729"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\AddNullToObject`](../../docs/core_catalog/bindings/document.lm2#L63376)

  Helper functions for creating and adding items to an object at the same time. They return the added item or NULL on failure.

  **Call shape [`cJSON_AddNullToObject`](../../docs/core_catalog/bindings/document.lm2#L63376):**

  ```lm2
  document.json\cjson\AddNullToObject(input_object input_name)
  ```

  **C implementation:** [cJSON.c:2135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2135)

  Source: [cJSON.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-268) · [LMX adapter: document.lm2:63355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63355) · [cJSON.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-270) · [LMX adapter: document.lm2:63355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63355)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_0b051d5f7a7d4b73).

  <a id="reading-method-capi_0b051d5f7a7d4b73"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\AddNumberToObject`](../../docs/core_catalog/bindings/document.lm2#L63456)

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

  **Call shape [`cJSON_AddNumberToObject`](../../docs/core_catalog/bindings/document.lm2#L63456):**

  ```lm2
  document.json\cjson\AddNumberToObject(input_object input_name input_number)
  ```

  <a id="worked-capi_baa5a20a052977bd"></a>
  **LMX example · `cJSON_AddNumberToObject`**

  Save the address returned by `AddNumberToObject` and check it before accessing the data.

  ```lm2
  address :@document.json\cjson\cJSON document.json\cjson\AddNumberToObject(object name number)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [cJSON.c:2183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2183)

  Source: [cJSON.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-274) · [LMX adapter: document.lm2:63447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63447) · [test.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=en#line-172)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_baa5a20a052977bd).

  <a id="reading-method-capi_baa5a20a052977bd"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\AddObjectToObject`](../../docs/core_catalog/bindings/document.lm2#L63382)

  **Call shape [`cJSON_AddObjectToObject`](../../docs/core_catalog/bindings/document.lm2#L63382):**

  ```lm2
  document.json\cjson\AddObjectToObject(input_object input_name)
  ```

  **C implementation:** [cJSON.c:2219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2219)

  Source: [cJSON.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-277) · [LMX adapter: document.lm2:63355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63355)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_ad1fcafe6f903629).

  <a id="reading-method-capi_ad1fcafe6f903629"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\AddRawToObject`](../../docs/core_catalog/bindings/document.lm2#L63415)

  **Call shape [`cJSON_AddRawToObject`](../../docs/core_catalog/bindings/document.lm2#L63415):**

  ```lm2
  document.json\cjson\AddRawToObject(input_object input_name input_raw)
  ```

  **C implementation:** [cJSON.c:2207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2207)

  Source: [cJSON.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-276) · [LMX adapter: document.lm2:63407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63407)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_2b2aade8d745c3fa).

  <a id="reading-method-capi_2b2aade8d745c3fa"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\AddStringToObject`](../../docs/core_catalog/bindings/document.lm2#L63427)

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

  **Call shape [`cJSON_AddStringToObject`](../../docs/core_catalog/bindings/document.lm2#L63427):**

  ```lm2
  document.json\cjson\AddStringToObject(input_object input_name input_string)
  ```

  **C implementation:** [cJSON.c:2195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2195)

  Source: [cJSON.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-275) · [LMX adapter: document.lm2:63419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63419) · [test.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=en#line-171)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_123a39cfe586905a).

  <a id="reading-method-capi_123a39cfe586905a"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\AddTrueToObject`](../../docs/core_catalog/bindings/document.lm2#L63388)

  **Call shape [`cJSON_AddTrueToObject`](../../docs/core_catalog/bindings/document.lm2#L63388):**

  ```lm2
  document.json\cjson\AddTrueToObject(input_object input_name)
  ```

  **C implementation:** [cJSON.c:2147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2147)

  Source: [cJSON.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-271) · [LMX adapter: document.lm2:63355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63355)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_96b4a336b95e6828).

  <a id="reading-method-capi_96b4a336b95e6828"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\CreateObject`](../../docs/core_catalog/bindings/document.lm2#L63887)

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

  **Call shape [`cJSON_CreateObject`](../../docs/core_catalog/bindings/document.lm2#L63887):**

  ```lm2
  document.json\cjson\CreateObject()
  ```

  **C implementation:** [cJSON.c:2594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2594)

  Source: [cJSON.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-210) · [LMX adapter: document.lm2:63866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63866) · [test.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=en#line-168)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_06f026ea9c0a7001).

  <a id="reading-method-capi_06f026ea9c0a7001"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\CreateObjectReference`](../../docs/core_catalog/bindings/document.lm2#L63978)

  Create an object/array that only references it's elements so they will not be freed by cJSON_Delete

  **Call shape [`cJSON_CreateObjectReference`](../../docs/core_catalog/bindings/document.lm2#L63978):**

  ```lm2
  document.json\cjson\CreateObjectReference(input_child)
  ```

  **C implementation:** [cJSON.c:2545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2545)

  Source: [cJSON.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-215) · [LMX adapter: document.lm2:63967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63967) · [cJSON.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-217) · [LMX adapter: document.lm2:63967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63967)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_4572a5afe012f72c).

  <a id="reading-method-capi_4572a5afe012f72c"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\DeleteItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L63648)

  **Call shape [`cJSON_DeleteItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L63648):**

  ```lm2
  document.json\cjson\DeleteItemFromObject(input_object input_string)
  ```

  **C implementation:** [cJSON.c:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2308)

  Source: [cJSON.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-244) · [LMX adapter: document.lm2:63642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63642)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_6a81a6b560582431).

  <a id="reading-method-capi_6a81a6b560582431"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\DetachItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L63632)

  **Call shape [`cJSON_DetachItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L63632):**

  ```lm2
  document.json\cjson\DetachItemFromObject(input_object input_string)
  ```

  **C implementation:** [cJSON.c:2294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2294)

  Source: [cJSON.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-242) · [LMX adapter: document.lm2:63625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63625)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_b7e2e074353e57a1).

  <a id="reading-method-capi_b7e2e074353e57a1"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\IsObject`](../../docs/core_catalog/bindings/document.lm2#L63209)

  **Call shape [`cJSON_IsObject`](../../docs/core_catalog/bindings/document.lm2#L63209):**

  ```lm2
  document.json\cjson\IsObject(input_item)
  ```

  **C implementation:** [cJSON.c:3037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3037)

  Source: [cJSON.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-197) · [LMX adapter: document.lm2:63173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63173)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_a563c3dcd6c9d40b).

  <a id="reading-method-capi_a563c3dcd6c9d40b"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\ReplaceItemInObject`](../../docs/core_catalog/bindings/document.lm2#L63710)

  **Call shape [`cJSON_ReplaceItemInObject`](../../docs/core_catalog/bindings/document.lm2#L63710):**

  ```lm2
  document.json\cjson\ReplaceItemInObject(input_object input_string input_newitem)
  ```

  **C implementation:** [cJSON.c:2435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2435)

  Source: [cJSON.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-251) · [LMX adapter: document.lm2:63701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63701)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_b287c1ebacdd63b8).

  <a id="reading-method-capi_b287c1ebacdd63b8"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object`](../../docs/core_catalog/bindings/document.lm2#L64836)

  construction, destruction, reference counting

  **Call shape [`json_object`](../../docs/core_catalog/bindings/document.lm2#L64836):**

  ```lm2
  document.json\jansson\object()
  ```

  **C implementation:** [value.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-65)

  Source: [jansson.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-93) · [LMX adapter: document.lm2:64814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64814) · [jansson.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-95) · [LMX adapter: document.lm2:64814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64814)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_df3b87cba35b0d34).

  <a id="reading-method-capi_df3b87cba35b0d34"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_set`](../../docs/core_catalog/bindings/document.lm2#L64578)

  **Call shape [`json_object_set`](../../docs/core_catalog/bindings/document.lm2#L64578):**

  ```lm2
  document.json\jansson\object_set(input_object input_key input_value)
  ```

  **Implementation in header:** [jansson.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-248) · [LMX adapter: document.lm2:64569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64569)

  Source: [jansson.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-248) · [LMX adapter: document.lm2:64569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64569)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_6926838d71aa1297).

  <a id="reading-method-capi_6926838d71aa1297"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_set_new`](../../docs/core_catalog/bindings/document.lm2#L64585)

  **Call shape [`json_object_set_new`](../../docs/core_catalog/bindings/document.lm2#L64585):**

  ```lm2
  document.json\jansson\object_set_new(input_object input_key input_value)
  ```

  **C implementation:** [value.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-146)

  Source: [jansson.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-193) · [LMX adapter: document.lm2:64569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64569)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_a1600c98a4ec8a45).

  <a id="reading-method-capi_a1600c98a4ec8a45"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_set_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64592)

  **Call shape [`json_object_set_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64592):**

  ```lm2
  document.json\jansson\object_set_new_nocheck(input_object input_key input_value)
  ```

  **C implementation:** [value.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-117)

  Source: [jansson.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-195) · [LMX adapter: document.lm2:64569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64569)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_9fa00a26348d6396).

  <a id="reading-method-capi_9fa00a26348d6396"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64599)

  **Call shape [`json_object_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64599):**

  ```lm2
  document.json\jansson\object_set_nocheck(input_object input_key input_value)
  ```

  **Implementation in header:** [jansson.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-257) · [LMX adapter: document.lm2:64569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64569)

  Source: [jansson.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-257) · [LMX adapter: document.lm2:64569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64569)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_db2cdf4417e59ae4).

  <a id="reading-method-capi_db2cdf4417e59ae4"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_setn`](../../docs/core_catalog/bindings/document.lm2#L64649)

  **Call shape [`json_object_setn`](../../docs/core_catalog/bindings/document.lm2#L64649):**

  ```lm2
  document.json\jansson\object_setn(input_object input_key input_key_len input_value)
  ```

  **Implementation in header:** [jansson.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-252) · [LMX adapter: document.lm2:64638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64638)

  Source: [jansson.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-252) · [LMX adapter: document.lm2:64638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64638)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_604d5b2e90993f06).

  <a id="reading-method-capi_604d5b2e90993f06"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_setn_new`](../../docs/core_catalog/bindings/document.lm2#L64657)

  **Call shape [`json_object_setn_new`](../../docs/core_catalog/bindings/document.lm2#L64657):**

  ```lm2
  document.json\jansson\object_setn_new(input_object input_key input_key_len input_value)
  ```

  **C implementation:** [value.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-155)

  Source: [jansson.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-194) · [LMX adapter: document.lm2:64638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64638)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_0832371603b01bc9).

  <a id="reading-method-capi_0832371603b01bc9"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_setn_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64665)

  **Call shape [`json_object_setn_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64665):**

  ```lm2
  document.json\jansson\object_setn_new_nocheck(input_object input_key input_key_len input_value)
  ```

  **C implementation:** [value.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-125)

  Source: [jansson.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-196) · [LMX adapter: document.lm2:64638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64638)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_7a445da625e4a061).

  <a id="reading-method-capi_7a445da625e4a061"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64673)

  **Call shape [`json_object_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64673):**

  ```lm2
  document.json\jansson\object_setn_nocheck(input_object input_key input_key_len input_value)
  ```

  **Implementation in header:** [jansson.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-262) · [LMX adapter: document.lm2:64638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64638)

  Source: [jansson.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-262) · [LMX adapter: document.lm2:64638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64638)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_ed03800cc7758b22).

  <a id="reading-method-capi_ed03800cc7758b22"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_update`](../../docs/core_catalog/bindings/document.lm2#L65034)

  **Call shape [`json_object_update`](../../docs/core_catalog/bindings/document.lm2#L65034):**

  ```lm2
  document.json\jansson\object_update(input_object input_other)
  ```

  **C implementation:** [value.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-193)

  Source: [jansson.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-201) · [LMX adapter: document.lm2:65028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65028)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_8cf319e82df3b81f).

  <a id="reading-method-capi_8cf319e82df3b81f"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_update_existing`](../../docs/core_catalog/bindings/document.lm2#L65040)

  **Call shape [`json_object_update_existing`](../../docs/core_catalog/bindings/document.lm2#L65040):**

  ```lm2
  document.json\jansson\object_update_existing(input_object input_other)
  ```

  **C implementation:** [value.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-209)

  Source: [jansson.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-202) · [LMX adapter: document.lm2:65028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65028)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_96450ad155847e8d).

  <a id="reading-method-capi_96450ad155847e8d"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_update_existing_new`](../../docs/core_catalog/bindings/document.lm2#L65046)

  **Call shape [`json_object_update_existing_new`](../../docs/core_catalog/bindings/document.lm2#L65046):**

  ```lm2
  document.json\jansson\object_update_existing_new(input_object input_other)
  ```

  **Implementation in header:** [jansson.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-277) · [LMX adapter: document.lm2:65028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65028)

  Source: [jansson.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-277) · [LMX adapter: document.lm2:65028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65028)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_d53ae2f80899f516).

  <a id="reading-method-capi_d53ae2f80899f516"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_update_missing`](../../docs/core_catalog/bindings/document.lm2#L65052)

  **Call shape [`json_object_update_missing`](../../docs/core_catalog/bindings/document.lm2#L65052):**

  ```lm2
  document.json\jansson\object_update_missing(input_object input_other)
  ```

  **C implementation:** [value.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-225)

  Source: [jansson.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-203) · [LMX adapter: document.lm2:65028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65028)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_12b42e93aae5309c).

  <a id="reading-method-capi_12b42e93aae5309c"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_update_missing_new`](../../docs/core_catalog/bindings/document.lm2#L65058)

  **Call shape [`json_object_update_missing_new`](../../docs/core_catalog/bindings/document.lm2#L65058):**

  ```lm2
  document.json\jansson\object_update_missing_new(input_object input_other)
  ```

  **Implementation in header:** [jansson.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-283) · [LMX adapter: document.lm2:65028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65028)

  Source: [jansson.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-283) · [LMX adapter: document.lm2:65028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65028)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_f9b786af0ae451a1).

  <a id="reading-method-capi_f9b786af0ae451a1"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_update_new`](../../docs/core_catalog/bindings/document.lm2#L65064)

  **Call shape [`json_object_update_new`](../../docs/core_catalog/bindings/document.lm2#L65064):**

  ```lm2
  document.json\jansson\object_update_new(input_object input_other)
  ```

  **Implementation in header:** [jansson.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-271) · [LMX adapter: document.lm2:65028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65028)

  Source: [jansson.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-271) · [LMX adapter: document.lm2:65028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65028)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_246acb6a7ed3e814).

  <a id="reading-method-capi_246acb6a7ed3e814"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_update_recursive`](../../docs/core_catalog/bindings/document.lm2#L65070)

  **Call shape [`json_object_update_recursive`](../../docs/core_catalog/bindings/document.lm2#L65070):**

  ```lm2
  document.json\jansson\object_update_recursive(input_object input_other)
  ```

  **C implementation:** [value.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-276)

  Source: [jansson.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-204) · [LMX adapter: document.lm2:65028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65028)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_8668468f258e04fe).

  <a id="reading-method-capi_8668468f258e04fe"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

### Finding and iterating fields

| Arguments | Meaning and use |
| --- | --- |
| `object`, `value` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `iter`, `key`, `string`, `key_len` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |

- [`document.json\GetObjectItem`](../../docs/core_catalog/bindings/document.lm2#L63484)

  Get item "string" from object. Case insensitive.

  **Call shape [`cJSON_GetObjectItem`](../../docs/core_catalog/bindings/document.lm2#L63484):**

  ```lm2
  document.json\cjson\GetObjectItem(input_object input_string)
  ```

  **C implementation:** [cJSON.c:1968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1968)

  Source: [cJSON.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-177) · [LMX adapter: document.lm2:63476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63476) · [cJSON.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-178) · [LMX adapter: document.lm2:63476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63476)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_4fc6f4796a64735d).

  <a id="reading-method-capi_4fc6f4796a64735d"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\GetObjectItemCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63490)

  **Call shape [`cJSON_GetObjectItemCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63490):**

  ```lm2
  document.json\cjson\GetObjectItemCaseSensitive(input_object input_string)
  ```

  **C implementation:** [cJSON.c:1973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1973)

  Source: [cJSON.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-179) · [LMX adapter: document.lm2:63476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63476)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_d0b754680b26cd14).

  <a id="reading-method-capi_d0b754680b26cd14"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\HasObjectItem`](../../docs/core_catalog/bindings/document.lm2#L63817)

  **Call shape [`cJSON_HasObjectItem`](../../docs/core_catalog/bindings/document.lm2#L63817):**

  ```lm2
  document.json\cjson\HasObjectItem(input_object input_string)
  ```

  **C implementation:** [cJSON.c:1978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1978)

  Source: [cJSON.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-180) · [LMX adapter: document.lm2:63810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63810)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_0c8915191b68c279).

  <a id="reading-method-capi_0c8915191b68c279"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_get`](../../docs/core_catalog/bindings/document.lm2#L64372)

  **Call shape [`json_object_get`](../../docs/core_catalog/bindings/document.lm2#L64372):**

  ```lm2
  document.json\jansson\object_get(input_object input_key)
  ```

  **C implementation:** [value.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-100)

  Source: [jansson.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-189) · [LMX adapter: document.lm2:64365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64365)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_afffdcd3a11c9e43).

  <a id="reading-method-capi_afffdcd3a11c9e43"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_getn`](../../docs/core_catalog/bindings/document.lm2#L64399)

  **Call shape [`json_object_getn`](../../docs/core_catalog/bindings/document.lm2#L64399):**

  ```lm2
  document.json\jansson\object_getn(input_object input_key input_key_len)
  ```

  **C implementation:** [value.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-107)

  Source: [jansson.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-191) · [LMX adapter: document.lm2:64390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64390)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_1642e37251124437).

  <a id="reading-method-capi_1642e37251124437"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_iter`](../../docs/core_catalog/bindings/document.lm2#L65088)

  **Call shape [`json_object_iter`](../../docs/core_catalog/bindings/document.lm2#L65088):**

  ```lm2
  document.json\jansson\object_iter(input_object)
  ```

  **C implementation:** [value.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-288)

  Source: [jansson.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-205) · [LMX adapter: document.lm2:65083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65083)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_e72b38bd02231c31).

  <a id="reading-method-capi_e72b38bd02231c31"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_iter_at`](../../docs/core_catalog/bindings/document.lm2#L64547)

  **Call shape [`json_object_iter_at`](../../docs/core_catalog/bindings/document.lm2#L64547):**

  ```lm2
  document.json\jansson\object_iter_at(input_object input_key)
  ```

  **C implementation:** [value.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-298)

  Source: [jansson.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-206) · [LMX adapter: document.lm2:64540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64540)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_a9f9ed56186d5497).

  <a id="reading-method-capi_a9f9ed56186d5497"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_iter_key`](../../docs/core_catalog/bindings/document.lm2#L64852)

  **Call shape [`json_object_iter_key`](../../docs/core_catalog/bindings/document.lm2#L64852):**

  ```lm2
  document.json\jansson\object_iter_key(input_iter)
  ```

  **C implementation:** [value.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-318)

  Source: [jansson.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-209) · [LMX adapter: document.lm2:64847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64847)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_16bd40e6dde5530b).

  <a id="reading-method-capi_16bd40e6dde5530b"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_iter_key_len`](../../docs/core_catalog/bindings/document.lm2#L64870)

  **Call shape [`json_object_iter_key_len`](../../docs/core_catalog/bindings/document.lm2#L64870):**

  ```lm2
  document.json\jansson\object_iter_key_len(input_iter)
  ```

  **C implementation:** [value.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-325)

  Source: [jansson.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-210) · [LMX adapter: document.lm2:64865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64865)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_194636187f291866).

  <a id="reading-method-capi_194636187f291866"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_iter_next`](../../docs/core_catalog/bindings/document.lm2#L64709)

  **Call shape [`json_object_iter_next`](../../docs/core_catalog/bindings/document.lm2#L64709):**

  ```lm2
  document.json\jansson\object_iter_next(input_object input_iter)
  ```

  **C implementation:** [value.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-308)

  Source: [jansson.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-208) · [LMX adapter: document.lm2:64702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64702)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_b18e5190b4f150a7).

  <a id="reading-method-capi_b18e5190b4f150a7"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_iter_set`](../../docs/core_catalog/bindings/document.lm2#L64723)

  **Call shape [`json_object_iter_set`](../../docs/core_catalog/bindings/document.lm2#L64723):**

  ```lm2
  document.json\jansson\object_iter_set(input_object input_iter input_value)
  ```

  **Implementation in header:** [jansson.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-267) · [LMX adapter: document.lm2:64714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64714)

  Source: [jansson.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-267) · [LMX adapter: document.lm2:64714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64714)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_bc4ba060d23de549).

  <a id="reading-method-capi_bc4ba060d23de549"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_iter_set_new`](../../docs/core_catalog/bindings/document.lm2#L64730)

  **Call shape [`json_object_iter_set_new`](../../docs/core_catalog/bindings/document.lm2#L64730):**

  ```lm2
  document.json\jansson\object_iter_set_new(input_object input_iter input_value)
  ```

  **C implementation:** [value.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-339)

  Source: [jansson.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-212) · [LMX adapter: document.lm2:64714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64714)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_1ad545e32d6ba13e).

  <a id="reading-method-capi_1ad545e32d6ba13e"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_iter_value`](../../docs/core_catalog/bindings/document.lm2#L64861)

  **Call shape [`json_object_iter_value`](../../docs/core_catalog/bindings/document.lm2#L64861):**

  ```lm2
  document.json\jansson\object_iter_value(input_iter)
  ```

  **C implementation:** [value.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-332)

  Source: [jansson.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-211) · [LMX adapter: document.lm2:64856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64856)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_a0e6b0b13694788d).

  <a id="reading-method-capi_a0e6b0b13694788d"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_key_to_iter`](../../docs/core_catalog/bindings/document.lm2#L64165)

  **Call shape [`json_object_key_to_iter`](../../docs/core_catalog/bindings/document.lm2#L64165):**

  ```lm2
  document.json\jansson\object_key_to_iter(input_key)
  ```

  **C implementation:** [value.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-349)

  Source: [jansson.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-207) · [LMX adapter: document.lm2:64160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64160)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_df16e3d0369d958f).

  <a id="reading-method-capi_df16e3d0369d958f"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_size`](../../docs/core_catalog/bindings/document.lm2#L64918)

  **Call shape [`json_object_size`](../../docs/core_catalog/bindings/document.lm2#L64918):**

  ```lm2
  document.json\jansson\object_size(input_object)
  ```

  <a id="worked-capi_7a1ab211076e92c9"></a>
  **LMX example · `json_object_size`**

  Compare the result of `object_size` with a threshold of 16, including the boundary.

  ```lm2
  measured :size_t document.json\jansson\object_size(object)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [value.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-90)

  Source: [jansson.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-188) · [LMX adapter: document.lm2:64913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64913)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_7a1ab211076e92c9).

  <a id="reading-method-capi_7a1ab211076e92c9"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

### Updating, detaching and deleting

| Arguments | Meaning and use |
| --- | --- |
| `object`, `newitem`, `target` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `string`, `key`, `key_len` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |

- [`document.json\cJSONUtils_FindPointerFromObjectTo`](../../docs/core_catalog/bindings/document.lm2#L63254)

  Given a root object and a target object, construct a pointer from one to the other.

  **Call shape [`cJSONUtils_FindPointerFromObjectTo`](../../docs/core_catalog/bindings/document.lm2#L63254):**

  ```lm2
  document.json\cjson\cJSONUtils_FindPointerFromObjectTo(input_object input_target)
  ```

  **C implementation:** [cJSON_Utils.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-198)

  Source: [cJSON_Utils.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-77) · [LMX adapter: document.lm2:63247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63247) · [cJSON_Utils.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-78) · [LMX adapter: document.lm2:63247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63247)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_49935e5612b8f5ae).

  <a id="reading-method-capi_49935e5612b8f5ae"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\cJSONUtils_SortObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63168)

  **Call shape [`cJSONUtils_SortObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63168):**

  ```lm2
  document.json\cjson\cJSONUtils_SortObjectCaseSensitive(input_object)
  ```

  **C implementation:** [cJSON_Utils.c:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1316)

  Source: [cJSON_Utils.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-82) · [LMX adapter: document.lm2:63158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63158)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_9981830564d954f0).

  <a id="reading-method-capi_9981830564d954f0"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\DeleteItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63654)

  **Call shape [`cJSON_DeleteItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63654):**

  ```lm2
  document.json\cjson\DeleteItemFromObjectCaseSensitive(input_object input_string)
  ```

  **C implementation:** [cJSON.c:2313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2313)

  Source: [cJSON.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-245) · [LMX adapter: document.lm2:63642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63642)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_0f9e66223f1bfa29).

  <a id="reading-method-capi_0f9e66223f1bfa29"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\DetachItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63638)

  **Call shape [`cJSON_DetachItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63638):**

  ```lm2
  document.json\cjson\DetachItemFromObjectCaseSensitive(input_object input_string)
  ```

  **C implementation:** [cJSON.c:2301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2301)

  Source: [cJSON.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-243) · [LMX adapter: document.lm2:63625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63625)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_a7e695f9f8d08be0).

  <a id="reading-method-capi_a7e695f9f8d08be0"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\ReplaceItemInObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63717)

  **Call shape [`cJSON_ReplaceItemInObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63717):**

  ```lm2
  document.json\cjson\ReplaceItemInObjectCaseSensitive(input_object input_string input_newitem)
  ```

  **C implementation:** [cJSON.c:2440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2440)

  Source: [cJSON.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-252) · [LMX adapter: document.lm2:63701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63701)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_91544beecd21763f).

  <a id="reading-method-capi_91544beecd21763f"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_clear`](../../docs/core_catalog/bindings/document.lm2#L65079)

  **Call shape [`json_object_clear`](../../docs/core_catalog/bindings/document.lm2#L65079):**

  ```lm2
  document.json\jansson\object_clear(input_object)
  ```

  **C implementation:** [value.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-181)

  Source: [jansson.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-200) · [LMX adapter: document.lm2:65074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65074)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_200ba5602528a847).

  <a id="reading-method-capi_200ba5602528a847"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_del`](../../docs/core_catalog/bindings/document.lm2#L64536)

  **Call shape [`json_object_del`](../../docs/core_catalog/bindings/document.lm2#L64536):**

  ```lm2
  document.json\jansson\object_del(input_object input_key)
  ```

  **C implementation:** [value.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-164)

  Source: [jansson.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-198) · [LMX adapter: document.lm2:64529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64529)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_4da1123788a4be94).

  <a id="reading-method-capi_4da1123788a4be94"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_deln`](../../docs/core_catalog/bindings/document.lm2#L64613)

  **Call shape [`json_object_deln`](../../docs/core_catalog/bindings/document.lm2#L64613):**

  ```lm2
  document.json\jansson\object_deln(input_object input_key input_key_len)
  ```

  **C implementation:** [value.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-171)

  Source: [jansson.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-199) · [LMX adapter: document.lm2:64604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64604)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_d9b3ba101d370768).

  <a id="reading-method-capi_d9b3ba101d370768"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

- [`document.json\object_seed`](../../docs/core_catalog/bindings/document.lm2#L65117)

  getters, setters, manipulation

  **Call shape [`json_object_seed`](../../docs/core_catalog/bindings/document.lm2#L65117):**

  ```lm2
  document.json\jansson\object_seed(input_seed)
  ```

  <a id="worked-capi_907532dff4e6022c"></a>
  **LMX example · `json_object_seed`**

  Count calls to `object_seed` while processing the next item.

  ```lm2
  if: hasItem
      document.json\jansson\object_seed(seed)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  <details>
  <summary>Details from the library documentation</summary>

  Fall back to a thread-unsafe version

  </details>

  **C implementation — source variants:** [hashtable_seed.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=en#line-199) · [hashtable_seed.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=en#line-220) · [hashtable_seed.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=en#line-247) · [hashtable_seed.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=en#line-267)

  Source: [hashtable_seed.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fhashtable_seed.c&lang=en#line-266) · [jansson.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-185) · [LMX adapter: document.lm2:65112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65112)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_907532dff4e6022c).

  <a id="reading-method-capi_907532dff4e6022c"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

<a id="purpose-arrays"></a>
## Arrays and elements

An array stores ordered values. An index selects an element and size counts elements; insertion, replacement, detachment and deletion differ in how node ownership is handled.

| Arguments | Meaning and use |
| --- | --- |
| `array`, `value`, `item`, `parent`, `newitem`, `child`, `replacement` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `index`, `which`, `count`, `ind` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |
| `numbers`, `strings` | A scalar, source text or value array used to create JSON. In NCJ, sort denotes the JSON node kind. |

- [`document.json\cJSONUtils_AddPatchToArray`](../../docs/core_catalog/bindings/document.lm2#L63442)

  Utility for generating patch array entries.

  **Call shape [`cJSONUtils_AddPatchToArray`](../../docs/core_catalog/bindings/document.lm2#L63442):**

  ```lm2
  document.json\cjson\cJSONUtils_AddPatchToArray(input_array input_operation input_path input_value)
  ```

  **C implementation:** [cJSON_Utils.c:1136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1136)

  Source: [cJSON_Utils.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-41) · [LMX adapter: document.lm2:63432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63432) · [cJSON_Utils.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-42) · [LMX adapter: document.lm2:63432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63432)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_a07c7d30624aa936).

  <a id="reading-method-capi_a07c7d30624aa936"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.json\AddItemReferenceToArray`](../../docs/core_catalog/bindings/document.lm2#L63914)

  Append reference to item to the specified array/object. Use this when you want to add an existing cJSON to a new cJSON, but don't want to corrupt your existing cJSON.

  **Call shape [`cJSON_AddItemReferenceToArray`](../../docs/core_catalog/bindings/document.lm2#L63914):**

  ```lm2
  document.json\cjson\AddItemReferenceToArray(input_array input_item)
  ```

  **C implementation:** [cJSON.c:2115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2115)

  Source: [cJSON.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-234) · [LMX adapter: document.lm2:63906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63906) · [cJSON.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-235) · [LMX adapter: document.lm2:63906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63906)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_b4e1b120b313bb47).

  <a id="reading-method-capi_b4e1b120b313bb47"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.json\AddItemToArray`](../../docs/core_catalog/bindings/document.lm2#L63921)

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

  **Call shape [`cJSON_AddItemToArray`](../../docs/core_catalog/bindings/document.lm2#L63921):**

  ```lm2
  document.json\cjson\AddItemToArray(input_array input_item)
  ```

  **C implementation:** [cJSON.c:2046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2046)

  Source: [cJSON.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-227) · [LMX adapter: document.lm2:63906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63906) · [cJSON.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-228) · [LMX adapter: document.lm2:63906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63906)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_ef79228db58cf768).

  <a id="reading-method-capi_ef79228db58cf768"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.json\CreateArray`](../../docs/core_catalog/bindings/document.lm2#L63871)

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

  **Call shape [`cJSON_CreateArray`](../../docs/core_catalog/bindings/document.lm2#L63871):**

  ```lm2
  document.json\cjson\CreateArray()
  ```

  **C implementation:** [cJSON.c:2583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2583)

  Source: [cJSON.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-209) · [LMX adapter: document.lm2:63866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63866) · [test.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=en#line-194)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_ddc3525e2fb4c934).

  <a id="reading-method-capi_ddc3525e2fb4c934"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.json\CreateArrayReference`](../../docs/core_catalog/bindings/document.lm2#L63972)

  **Call shape [`cJSON_CreateArrayReference`](../../docs/core_catalog/bindings/document.lm2#L63972):**

  ```lm2
  document.json\cjson\CreateArrayReference(input_child)
  ```

  **C implementation:** [cJSON.c:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2556)

  Source: [cJSON.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-218) · [LMX adapter: document.lm2:63967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63967)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_12d7a6c318ff6b47).

  <a id="reading-method-capi_12d7a6c318ff6b47"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.json\CreateDoubleArray`](../../docs/core_catalog/bindings/document.lm2#L63562)

  **Call shape [`cJSON_CreateDoubleArray`](../../docs/core_catalog/bindings/document.lm2#L63562):**

  ```lm2
  document.json\cjson\CreateDoubleArray(input_numbers input_count)
  ```

  **C implementation:** [cJSON.c:2686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2686)

  Source: [cJSON.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-224) · [LMX adapter: document.lm2:63555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63555)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_6de62591e40aaef6).

  <a id="reading-method-capi_6de62591e40aaef6"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.json\CreateFloatArray`](../../docs/core_catalog/bindings/document.lm2#L63574)

  **Call shape [`cJSON_CreateFloatArray`](../../docs/core_catalog/bindings/document.lm2#L63574):**

  ```lm2
  document.json\cjson\CreateFloatArray(input_numbers input_count)
  ```

  **C implementation:** [cJSON.c:2646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2646)

  Source: [cJSON.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-223) · [LMX adapter: document.lm2:63567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63567)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_73a73a8a11767810).

  <a id="reading-method-capi_73a73a8a11767810"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.json\CreateIntArray`](../../docs/core_catalog/bindings/document.lm2#L63588)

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

  **Call shape [`cJSON_CreateIntArray`](../../docs/core_catalog/bindings/document.lm2#L63588):**

  ```lm2
  document.json\cjson\CreateIntArray(input_numbers input_count)
  ```

  **C implementation:** [cJSON.c:2606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2606)

  Source: [cJSON.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-220) · [LMX adapter: document.lm2:63579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63579) · [cJSON.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-222) · [LMX adapter: document.lm2:63579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63579)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_d868d9881e6c8bea).

  <a id="reading-method-capi_d868d9881e6c8bea"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.json\CreateStringArray`](../../docs/core_catalog/bindings/document.lm2#L63520)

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

  **Call shape [`cJSON_CreateStringArray`](../../docs/core_catalog/bindings/document.lm2#L63520):**

  ```lm2
  document.json\cjson\CreateStringArray(input_strings input_count)
  ```

  **C implementation:** [cJSON.c:2726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2726)

  Source: [cJSON.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-225) · [LMX adapter: document.lm2:63513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63513) · [test.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=en#line-185)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_6a4825ad69241e2d).

  <a id="reading-method-capi_6a4825ad69241e2d"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.json\DeleteItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L63752)

  **Call shape [`cJSON_DeleteItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L63752):**

  ```lm2
  document.json\cjson\DeleteItemFromArray(input_array input_which)
  ```

  **C implementation:** [cJSON.c:2289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2289)

  Source: [cJSON.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-241) · [LMX adapter: document.lm2:63746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63746)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_5516e9f341108c34).

  <a id="reading-method-capi_5516e9f341108c34"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.json\DetachItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L63742)

  **Call shape [`cJSON_DetachItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L63742):**

  ```lm2
  document.json\cjson\DetachItemFromArray(input_array input_which)
  ```

  **C implementation:** [cJSON.c:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2279)

  Source: [cJSON.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-240) · [LMX adapter: document.lm2:63735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63735)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_96fd59068a047c58).

  <a id="reading-method-capi_96fd59068a047c58"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.json\DetachItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L63601)

  Remove/Detach items from Arrays/Objects.

  **Call shape [`cJSON_DetachItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L63601):**

  ```lm2
  document.json\cjson\DetachItemViaPointer(input_parent input_item)
  ```

  **C implementation:** [cJSON.c:2243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2243)

  Source: [cJSON.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-238) · [LMX adapter: document.lm2:63593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63593) · [cJSON.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-239) · [LMX adapter: document.lm2:63593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63593)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_c0efa9342246610d).

  <a id="reading-method-capi_c0efa9342246610d"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\GetArrayItem`](../../docs/core_catalog/bindings/document.lm2#L63830)

  Retrieve item number "index" from array "array". Returns NULL if unsuccessful.

  **Call shape [`cJSON_GetArrayItem`](../../docs/core_catalog/bindings/document.lm2#L63830):**

  ```lm2
  document.json\cjson\GetArrayItem(input_array input_index)
  ```

  **C implementation:** [cJSON.c:1926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1926)

  Source: [cJSON.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-175) · [LMX adapter: document.lm2:63822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63822) · [cJSON.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-176) · [LMX adapter: document.lm2:63822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63822)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_7ab11c51415909db).

  <a id="reading-method-capi_7ab11c51415909db"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

  <a id="scenario-data_json_array_total"></a>
  **Read a numeric JSON array**

  Find the price array in a JSON document and visit its elements. Read the array size instead of assuming how many items the document contains.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"

  JsonArrayTotal:
      return: int
      run:
          []char:
              pricesJson := "{\"prices\":[12,18,7]}\0"
              pricesKey := "prices\0"
          root :@document.json\cjson\cJSON document.json\Parse(@pricesJson[0])
          standard.assert(root != 0)
          prices :@document.json\cjson\cJSON document.json\GetObjectItemCaseSensitive(root, @pricesKey[0])
          standard.assert(document.json\IsArray(prices))
          count :int document.json\GetArraySize(prices)
          total :double 0
          i :int 0
          while: i < count
              total := total + document.json\GetNumberValue(document.json\GetArrayItem(prices, i))
              i := i + 1
          standard.assert(count = 3 && total = 37)
          document.json\Delete(root)
          standard.assert(count = 3 && total = 37)
          standard.puts("prices: 3, total: 37")
          return: 0
  ```

  The values 12, 18 and 7 sum to 37. Deleting the root also releases its array and elements; the program prints prices: 3, total: 37.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_array_total.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_array_total.lm3&lang=en&ref=main#line-1)

- [`document.json\GetArraySize`](../../docs/core_catalog/bindings/document.lm2#L63963)

  Returns the number of items in an array (or object).

  **Call shape [`cJSON_GetArraySize`](../../docs/core_catalog/bindings/document.lm2#L63963):**

  ```lm2
  document.json\cjson\GetArraySize(input_array)
  ```

  **C implementation:** [cJSON.c:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1884)

  Source: [cJSON.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-173) · [LMX adapter: document.lm2:63957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63957) · [cJSON.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-174) · [LMX adapter: document.lm2:63957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63957)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_7996a557560719f4).

  <a id="reading-method-capi_7996a557560719f4"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.json\InsertItemInArray`](../../docs/core_catalog/bindings/document.lm2#L63767)

  Update array items.

  **Call shape [`cJSON_InsertItemInArray`](../../docs/core_catalog/bindings/document.lm2#L63767):**

  ```lm2
  document.json\cjson\InsertItemInArray(input_array input_which input_newitem)
  ```

  **C implementation:** [cJSON.c:2319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2319)

  Source: [cJSON.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-247) · [LMX adapter: document.lm2:63757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63757) · [cJSON.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-248) · [LMX adapter: document.lm2:63757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63757)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_0f91941d3da3dfc9).

  <a id="reading-method-capi_0f91941d3da3dfc9"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.json\IsArray`](../../docs/core_catalog/bindings/document.lm2#L63178)

  **Call shape [`cJSON_IsArray`](../../docs/core_catalog/bindings/document.lm2#L63178):**

  ```lm2
  document.json\cjson\IsArray(input_item)
  ```

  **C implementation:** [cJSON.c:3027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3027)

  Source: [cJSON.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-196) · [LMX adapter: document.lm2:63173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63173)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_40f72071b318024b).

  <a id="reading-method-capi_40f72071b318024b"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.json\ReplaceItemInArray`](../../docs/core_catalog/bindings/document.lm2#L63774)

  **Call shape [`cJSON_ReplaceItemInArray`](../../docs/core_catalog/bindings/document.lm2#L63774):**

  ```lm2
  document.json\cjson\ReplaceItemInArray(input_array input_which input_newitem)
  ```

  **C implementation:** [cJSON.c:2402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2402)

  Source: [cJSON.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-250) · [LMX adapter: document.lm2:63757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63757)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_e8fcbd1498ab55f2).

  <a id="reading-method-capi_e8fcbd1498ab55f2"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.json\ReplaceItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L63313)

  **Call shape [`cJSON_ReplaceItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L63313):**

  ```lm2
  document.json\cjson\ReplaceItemViaPointer(input_parent input_item input_replacement)
  ```

  **C implementation:** [cJSON.c:2353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2353)

  Source: [cJSON.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-249) · [LMX adapter: document.lm2:63305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63305)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_e6ef052750e8a8e5).

  <a id="reading-method-capi_e6ef052750e8a8e5"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\array`](../../docs/core_catalog/bindings/document.lm2#L64820)

  array **

  **Call shape [`json_array`](../../docs/core_catalog/bindings/document.lm2#L64820):**

  ```lm2
  document.json\jansson\array()
  ```

  **C implementation:** [value.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-433)

  Source: [value.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-431) · [jansson.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-96) · [LMX adapter: document.lm2:64814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64814)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_93fa6a62ecd0e15c).

  <a id="reading-method-capi_93fa6a62ecd0e15c"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.json\array_append`](../../docs/core_catalog/bindings/document.lm2#L64995)

  **Call shape [`json_array_append`](../../docs/core_catalog/bindings/document.lm2#L64995):**

  ```lm2
  document.json\jansson\array_append(input_array input_value)
  ```

  **Implementation in header:** [jansson.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-303) · [LMX adapter: document.lm2:64989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64989)

  Source: [jansson.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-303) · [LMX adapter: document.lm2:64989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64989)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_869cd83e6124370b).

  <a id="reading-method-capi_869cd83e6124370b"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.json\array_append_new`](../../docs/core_catalog/bindings/document.lm2#L65001)

  **Call shape [`json_array_append_new`](../../docs/core_catalog/bindings/document.lm2#L65001):**

  ```lm2
  document.json\jansson\array_append_new(input_array input_value)
  ```

  **C implementation:** [value.c:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-533)

  Source: [jansson.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-293) · [LMX adapter: document.lm2:64989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64989)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_dcde2798940ca59e).

  <a id="reading-method-capi_dcde2798940ca59e"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.json\array_clear`](../../docs/core_catalog/bindings/document.lm2#L64985)

  **Call shape [`json_array_clear`](../../docs/core_catalog/bindings/document.lm2#L64985):**

  ```lm2
  document.json\jansson\array_clear(input_array)
  ```

  **C implementation:** [value.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-607)

  Source: [jansson.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-296) · [LMX adapter: document.lm2:64980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64980)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_aaee72289201d4b0).

  <a id="reading-method-capi_aaee72289201d4b0"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.json\array_extend`](../../docs/core_catalog/bindings/document.lm2#L64976)

  **Call shape [`json_array_extend`](../../docs/core_catalog/bindings/document.lm2#L64976):**

  ```lm2
  document.json\jansson\array_extend(input_array input_other)
  ```

  **C implementation:** [value.c:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-622)

  Source: [jansson.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-297) · [LMX adapter: document.lm2:64970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64970)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_3929a38ea37369b5).

  <a id="reading-method-capi_3929a38ea37369b5"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.json\array_get`](../../docs/core_catalog/bindings/document.lm2#L64471)

  **Call shape [`json_array_get`](../../docs/core_catalog/bindings/document.lm2#L64471):**

  ```lm2
  document.json\jansson\array_get(input_array input_index)
  ```

  **C implementation:** [value.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-468)

  Source: [jansson.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-290) · [LMX adapter: document.lm2:64464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64464)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_0fdd7fd9f7c002e2).

  <a id="reading-method-capi_0fdd7fd9f7c002e2"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.json\array_insert`](../../docs/core_catalog/bindings/document.lm2#L64774)

  **Call shape [`json_array_insert`](../../docs/core_catalog/bindings/document.lm2#L64774):**

  ```lm2
  document.json\jansson\array_insert(input_array input_ind input_value)
  ```

  **Implementation in header:** [jansson.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-307) · [LMX adapter: document.lm2:64765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64765)

  Source: [jansson.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-307) · [LMX adapter: document.lm2:64765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64765)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_e746b9dd76031947).

  <a id="reading-method-capi_e746b9dd76031947"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.json\array_insert_new`](../../docs/core_catalog/bindings/document.lm2#L64794)

  **Call shape [`json_array_insert_new`](../../docs/core_catalog/bindings/document.lm2#L64794):**

  ```lm2
  document.json\jansson\array_insert_new(input_array input_index input_value)
  ```

  **C implementation:** [value.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-556)

  Source: [jansson.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-294) · [LMX adapter: document.lm2:64785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64785)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_91fadc09aa8bb619).

  <a id="reading-method-capi_91fadc09aa8bb619"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.json\array_remove`](../../docs/core_catalog/bindings/document.lm2#L64760)

  **Call shape [`json_array_remove`](../../docs/core_catalog/bindings/document.lm2#L64760):**

  ```lm2
  document.json\jansson\array_remove(input_array input_index)
  ```

  **C implementation:** [value.c:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-586)

  Source: [jansson.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-295) · [LMX adapter: document.lm2:64753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64753)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_d40ab37dd578ba11).

  <a id="reading-method-capi_d40ab37dd578ba11"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.json\array_set`](../../docs/core_catalog/bindings/document.lm2#L64781)

  **Call shape [`json_array_set`](../../docs/core_catalog/bindings/document.lm2#L64781):**

  ```lm2
  document.json\jansson\array_set(input_array input_ind input_value)
  ```

  **Implementation in header:** [jansson.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-299) · [LMX adapter: document.lm2:64765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64765)

  Source: [jansson.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-299) · [LMX adapter: document.lm2:64765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64765)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_eb6cf46792a72f6e).

  <a id="reading-method-capi_eb6cf46792a72f6e"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.json\array_set_new`](../../docs/core_catalog/bindings/document.lm2#L64801)

  **Call shape [`json_array_set_new`](../../docs/core_catalog/bindings/document.lm2#L64801):**

  ```lm2
  document.json\jansson\array_set_new(input_array input_index input_value)
  ```

  **C implementation:** [value.c:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-480)

  Source: [jansson.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-292) · [LMX adapter: document.lm2:64785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64785)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_013046d98d4bfcf6).

  <a id="reading-method-capi_013046d98d4bfcf6"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

- [`document.json\array_size`](../../docs/core_catalog/bindings/document.lm2#L64890)

  **Call shape [`json_array_size`](../../docs/core_catalog/bindings/document.lm2#L64890):**

  ```lm2
  document.json\jansson\array_size(input_array)
  ```

  <a id="worked-capi_304891d655ed20f0"></a>
  **LMX example · `json_array_size`**

  Compare the result of `array_size` with a threshold of 16, including the boundary.

  ```lm2
  measured :size_t document.json\jansson\array_size(array)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [value.c:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-461)

  Source: [jansson.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-289) · [LMX adapter: document.lm2:64885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64885)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_304891d655ed20f0).

  <a id="reading-method-capi_304891d655ed20f0"></a>

  [Explore: How sequences, trees and searches organise a collection](../read.html?doc=html/reading/arrays-lists.en.md&lang=en)

<a id="example-capi_7996a557560719f4"></a>
### LMX example · `cJSON_GetArraySize`

Parse JSON `[1,2,3]` and verify that the result is an array. Find the zero-based index of its last item.

```lm2
LastItemIndex:
    const: items :@document.json\cjson\cJSON
    return: int
    run:
        length :int document.json\cjson\GetArraySize(items)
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

- [`document.json\NCJaddstring`](../../docs/core_catalog/bindings/document.lm2#L65568)

  Append an atomic value to an array or dict object.

  **Call shape [`NCJaddstring`](../../docs/core_catalog/bindings/document.lm2#L65568):**

  ```lm2
  document.json\netcdf\NCJaddstring(input_json input_sort input_s)
  ```

  **C implementation:** [ncjson.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-957)

  Source: [ncjson.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-98) · [LMX adapter: document.lm2:65558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65558) · [ncjson.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-99) · [LMX adapter: document.lm2:65558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65558)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e35390824b54e6ef).

  <a id="reading-method-capi_e35390824b54e6ef"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.json\NCJappendstring`](../../docs/core_catalog/bindings/document.lm2#L65582)

  Append string value to an array or dict object.

  **Call shape [`NCJappendstring`](../../docs/core_catalog/bindings/document.lm2#L65582):**

  ```lm2
  document.json\netcdf\NCJappendstring(input_object input_sort input_s)
  ```

  **C implementation:** [ncjson.c:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1071)

  Source: [ncjson.c:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1069) · [ncjson.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-104) · [LMX adapter: document.lm2:65572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65572)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7068552461a41a37).

  <a id="reading-method-capi_7068552461a41a37"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.json\NCJinsertstring`](../../docs/core_catalog/bindings/document.lm2#L65509)

  Insert key-value pair into a dict object. key and value will be copied

  **Call shape [`NCJinsertstring`](../../docs/core_catalog/bindings/document.lm2#L65509):**

  ```lm2
  document.json\netcdf\NCJinsertstring(input_object input_key input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Insert key-value pair into a dict object. key will be strdup'd

  </details>

  **C implementation:** [ncjson.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1016)

  Source: [ncjson.c:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1014) · [ncjson.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-113) · [LMX adapter: document.lm2:65500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65500)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9e6b722a66fac293).

  <a id="reading-method-capi_9e6b722a66fac293"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.json\NCJnewstring`](../../docs/core_catalog/bindings/document.lm2#L65465)

  Create new json object with given string content

  **Call shape [`NCJnewstring`](../../docs/core_catalog/bindings/document.lm2#L65465):**

  ```lm2
  document.json\netcdf\NCJnewstring(input_sort input_value input_jsonp)
  ```

  **C implementation:** [ncjson.c:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-599)

  Source: [ncjson.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-83) · [LMX adapter: document.lm2:65455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65455) · [ncjson.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-84) · [LMX adapter: document.lm2:65455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65455)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4839f8bbb92435c6).

  <a id="reading-method-capi_4839f8bbb92435c6"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.json\NCJnewstringn`](../../docs/core_catalog/bindings/document.lm2#L65495)

  Create new json object with given counted string content

  **Call shape [`NCJnewstringn`](../../docs/core_catalog/bindings/document.lm2#L65495):**

  ```lm2
  document.json\netcdf\NCJnewstringn(input_sort input_len input_value input_jsonp)
  ```

  **C implementation:** [ncjson.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-605)

  Source: [ncjson.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-86) · [LMX adapter: document.lm2:65483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65483) · [ncjson.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-87) · [LMX adapter: document.lm2:65483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65483)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7f3f63a2957bff6d).

  <a id="reading-method-capi_7f3f63a2957bff6d"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.json\CreateBool`](../../docs/core_catalog/bindings/document.lm2#L63123)

  **Call shape [`cJSON_CreateBool`](../../docs/core_catalog/bindings/document.lm2#L63123):**

  ```lm2
  document.json\cjson\CreateBool(input_boolean)
  ```

  **C implementation:** [cJSON.c:2479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2479)

  Source: [cJSON.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-204) · [LMX adapter: document.lm2:63118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63118)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_0ec1f23e77ce61c8).

  <a id="reading-method-capi_0ec1f23e77ce61c8"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\CreateFalse`](../../docs/core_catalog/bindings/document.lm2#L63876)

  **Call shape [`cJSON_CreateFalse`](../../docs/core_catalog/bindings/document.lm2#L63876):**

  ```lm2
  document.json\cjson\CreateFalse()
  ```

  **C implementation:** [cJSON.c:2468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2468)

  Source: [cJSON.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-203) · [LMX adapter: document.lm2:63866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63866)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_8d882cbd2e36b344).

  <a id="reading-method-capi_8d882cbd2e36b344"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\CreateNull`](../../docs/core_catalog/bindings/document.lm2#L63882)

  These calls create a cJSON item of the appropriate type.

  **Call shape [`cJSON_CreateNull`](../../docs/core_catalog/bindings/document.lm2#L63882):**

  ```lm2
  document.json\cjson\CreateNull()
  ```

  **C implementation:** [cJSON.c:2446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2446)

  Source: [cJSON.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-200) · [LMX adapter: document.lm2:63866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63866) · [cJSON.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-201) · [LMX adapter: document.lm2:63866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63866)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_55eb6cb3082f6b16).

  <a id="reading-method-capi_55eb6cb3082f6b16"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\CreateNumber`](../../docs/core_catalog/bindings/document.lm2#L63300)

  **Call shape [`cJSON_CreateNumber`](../../docs/core_catalog/bindings/document.lm2#L63300):**

  ```lm2
  document.json\cjson\CreateNumber(input_num)
  ```

  **C implementation:** [cJSON.c:2490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2490)

  Source: [cJSON.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-205) · [LMX adapter: document.lm2:63295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63295)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_72fec9bea70cfa89).

  <a id="reading-method-capi_72fec9bea70cfa89"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\CreateString`](../../docs/core_catalog/bindings/document.lm2#L63274)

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

  **Call shape [`cJSON_CreateString`](../../docs/core_catalog/bindings/document.lm2#L63274):**

  ```lm2
  document.json\cjson\CreateString(input_string)
  ```

  **C implementation:** [cJSON.c:2516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2516)

  Source: [cJSON.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-206) · [LMX adapter: document.lm2:63269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63269) · [test.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcjson%2Ftest.c&lang=en#line-169)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_0896bc4d15671f96).

  <a id="reading-method-capi_0896bc4d15671f96"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\CreateStringReference`](../../docs/core_catalog/bindings/document.lm2#L63280)

  Create a string where valuestring references a string so it will not be freed by cJSON_Delete

  **Call shape [`cJSON_CreateStringReference`](../../docs/core_catalog/bindings/document.lm2#L63280):**

  ```lm2
  document.json\cjson\CreateStringReference(input_string)
  ```

  **C implementation:** [cJSON.c:2533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2533)

  Source: [cJSON.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-212) · [LMX adapter: document.lm2:63269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63269) · [cJSON.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-214) · [LMX adapter: document.lm2:63269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63269)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_572f2d4478e81705).

  <a id="reading-method-capi_572f2d4478e81705"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\CreateTrue`](../../docs/core_catalog/bindings/document.lm2#L63892)

  **Call shape [`cJSON_CreateTrue`](../../docs/core_catalog/bindings/document.lm2#L63892):**

  ```lm2
  document.json\cjson\CreateTrue()
  ```

  **C implementation:** [cJSON.c:2457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2457)

  Source: [cJSON.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-202) · [LMX adapter: document.lm2:63866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63866)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_c22f956b8c477581).

  <a id="reading-method-capi_c22f956b8c477581"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\GetNumberValue`](../../docs/core_catalog/bindings/document.lm2#L63233)

  **Call shape [`cJSON_GetNumberValue`](../../docs/core_catalog/bindings/document.lm2#L63233):**

  ```lm2
  document.json\cjson\GetNumberValue(input_item)
  ```

  <a id="worked-capi_298964f847a81abd"></a>
  **LMX example · `cJSON_GetNumberValue`**

  The number node item stores a unit price of 12.5. Find the cost of three items.

  ```lm2
  double:
      unitPrice := document.json\cjson\GetNumberValue(item), total := 3.0 * unitPrice
  ```

  The total is 37.5. Check the node type first because other types yield NaN.

  **C implementation:** [cJSON.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-109)

  Source: [cJSON.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-186) · [LMX adapter: document.lm2:63228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63228)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_298964f847a81abd).

  <a id="reading-method-capi_298964f847a81abd"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\GetStringValue`](../../docs/core_catalog/bindings/document.lm2#L63243)

  Check item type and return its value

  **Call shape [`cJSON_GetStringValue`](../../docs/core_catalog/bindings/document.lm2#L63243):**

  ```lm2
  document.json\cjson\GetStringValue(input_item)
  ```

  **C implementation:** [cJSON.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-99)

  Source: [cJSON.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-184) · [LMX adapter: document.lm2:63237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63237) · [cJSON.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-185) · [LMX adapter: document.lm2:63237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63237)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_262fa54ff6113e0d).

  <a id="reading-method-capi_262fa54ff6113e0d"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\IsBool`](../../docs/core_catalog/bindings/document.lm2#L63183)

  **Call shape [`cJSON_IsBool`](../../docs/core_catalog/bindings/document.lm2#L63183):**

  ```lm2
  document.json\cjson\IsBool(input_item)
  ```

  **C implementation:** [cJSON.c:2988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2988)

  Source: [cJSON.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-192) · [LMX adapter: document.lm2:63173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63173)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_6a0ddea37a20d74e).

  <a id="reading-method-capi_6a0ddea37a20d74e"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\IsFalse`](../../docs/core_catalog/bindings/document.lm2#L63188)

  **Call shape [`cJSON_IsFalse`](../../docs/core_catalog/bindings/document.lm2#L63188):**

  ```lm2
  document.json\cjson\IsFalse(input_item)
  ```

  **C implementation:** [cJSON.c:2967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2967)

  Source: [cJSON.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-190) · [LMX adapter: document.lm2:63173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63173)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_c571cb2e33aa3ded).

  <a id="reading-method-capi_c571cb2e33aa3ded"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\IsInvalid`](../../docs/core_catalog/bindings/document.lm2#L63194)

  These functions check the type of an item

  **Call shape [`cJSON_IsInvalid`](../../docs/core_catalog/bindings/document.lm2#L63194):**

  ```lm2
  document.json\cjson\IsInvalid(input_item)
  ```

  **C implementation:** [cJSON.c:2957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2957)

  Source: [cJSON.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-188) · [LMX adapter: document.lm2:63173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63173) · [cJSON.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-189) · [LMX adapter: document.lm2:63173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63173)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_f6edb7b8f71c3b58).

  <a id="reading-method-capi_f6edb7b8f71c3b58"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\IsNull`](../../docs/core_catalog/bindings/document.lm2#L63199)

  **Call shape [`cJSON_IsNull`](../../docs/core_catalog/bindings/document.lm2#L63199):**

  ```lm2
  document.json\cjson\IsNull(input_item)
  ```

  **C implementation:** [cJSON.c:2997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2997)

  Source: [cJSON.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-193) · [LMX adapter: document.lm2:63173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63173)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_947bbfc53ed53b1c).

  <a id="reading-method-capi_947bbfc53ed53b1c"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\IsNumber`](../../docs/core_catalog/bindings/document.lm2#L63204)

  **Call shape [`cJSON_IsNumber`](../../docs/core_catalog/bindings/document.lm2#L63204):**

  ```lm2
  document.json\cjson\IsNumber(input_item)
  ```

  **C implementation:** [cJSON.c:3007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3007)

  Source: [cJSON.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-194) · [LMX adapter: document.lm2:63173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63173)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_b9de74b4c3d2ce70).

  <a id="reading-method-capi_b9de74b4c3d2ce70"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\IsRaw`](../../docs/core_catalog/bindings/document.lm2#L63214)

  **Call shape [`cJSON_IsRaw`](../../docs/core_catalog/bindings/document.lm2#L63214):**

  ```lm2
  document.json\cjson\IsRaw(input_item)
  ```

  **C implementation:** [cJSON.c:3047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3047)

  Source: [cJSON.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-198) · [LMX adapter: document.lm2:63173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63173)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_3c12740fda6d7661).

  <a id="reading-method-capi_3c12740fda6d7661"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\IsString`](../../docs/core_catalog/bindings/document.lm2#L63219)

  **Call shape [`cJSON_IsString`](../../docs/core_catalog/bindings/document.lm2#L63219):**

  ```lm2
  document.json\cjson\IsString(input_item)
  ```

  **C implementation:** [cJSON.c:3017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3017)

  Source: [cJSON.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-195) · [LMX adapter: document.lm2:63173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63173)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_cfea6d78c22a84c5).

  <a id="reading-method-capi_cfea6d78c22a84c5"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\IsTrue`](../../docs/core_catalog/bindings/document.lm2#L63224)

  **Call shape [`cJSON_IsTrue`](../../docs/core_catalog/bindings/document.lm2#L63224):**

  ```lm2
  document.json\cjson\IsTrue(input_item)
  ```

  **C implementation:** [cJSON.c:2977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2977)

  Source: [cJSON.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-191) · [LMX adapter: document.lm2:63173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63173)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_451fad2f91a06a8f).

  <a id="reading-method-capi_451fad2f91a06a8f"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\SetNumberHelper`](../../docs/core_catalog/bindings/document.lm2#L63730)

  helper for the cJSON_SetNumberValue macro

  **Call shape [`cJSON_SetNumberHelper`](../../docs/core_catalog/bindings/document.lm2#L63730):**

  ```lm2
  document.json\cjson\SetNumberHelper(input_object input_number)
  ```

  **C implementation:** [cJSON.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-411)

  Source: [cJSON.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-282) · [LMX adapter: document.lm2:63722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63722) · [cJSON.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-283) · [LMX adapter: document.lm2:63722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63722)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_64fd9ff7160b37f2).

  <a id="reading-method-capi_64fd9ff7160b37f2"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\SetValuestring`](../../docs/core_catalog/bindings/document.lm2#L63666)

  Change the valuestring of a cJSON_String object, only takes effect when type of object is cJSON_String

  **Call shape [`cJSON_SetValuestring`](../../docs/core_catalog/bindings/document.lm2#L63666):**

  ```lm2
  document.json\cjson\SetValuestring(input_object input_valuestring)
  ```

  **C implementation:** [cJSON.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-430)

  Source: [cJSON.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-285) · [LMX adapter: document.lm2:63658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63658) · [cJSON.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-286) · [LMX adapter: document.lm2:63658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63658)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_e0fcbbfe16a474bd).

  <a id="reading-method-capi_e0fcbbfe16a474bd"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\false`](../../docs/core_catalog/bindings/document.lm2#L64825)

  **Call shape [`json_false`](../../docs/core_catalog/bindings/document.lm2#L64825):**

  ```lm2
  document.json\jansson\false()
  ```

  **C implementation:** [value.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-981)

  Source: [jansson.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-104) · [LMX adapter: document.lm2:64814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64814)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_e8a81c1c0eb2c33b).

  <a id="reading-method-capi_e8a81c1c0eb2c33b"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\integer`](../../docs/core_catalog/bindings/document.lm2#L64213)

  integer **

  **Call shape [`json_integer`](../../docs/core_catalog/bindings/document.lm2#L64213):**

  ```lm2
  document.json\jansson\integer(input_value)
  ```

  **C implementation:** [value.c:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-884)

  Source: [value.c:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-882) · [jansson.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-101) · [LMX adapter: document.lm2:64207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64207)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_a7cffc64e44397ab).

  <a id="reading-method-capi_a7cffc64e44397ab"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\integer_set`](../../docs/core_catalog/bindings/document.lm2#L64697)

  **Call shape [`json_integer_set`](../../docs/core_catalog/bindings/document.lm2#L64697):**

  ```lm2
  document.json\jansson\integer_set(input_integer input_value)
  ```

  **C implementation:** [value.c:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-901)

  Source: [jansson.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-321) · [LMX adapter: document.lm2:64690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64690)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_3f0516e89a24bbe6).

  <a id="reading-method-capi_3f0516e89a24bbe6"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\integer_value`](../../docs/core_catalog/bindings/document.lm2#L64899)

  **Call shape [`json_integer_value`](../../docs/core_catalog/bindings/document.lm2#L64899):**

  ```lm2
  document.json\jansson\integer_value(input_integer)
  ```

  **C implementation:** [value.c:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-894)

  Source: [jansson.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-313) · [LMX adapter: document.lm2:64894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64894)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_a25c15bc972eb10a).

  <a id="reading-method-capi_a25c15bc972eb10a"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\null`](../../docs/core_catalog/bindings/document.lm2#L64830)

  **Call shape [`json_null`](../../docs/core_catalog/bindings/document.lm2#L64830):**

  ```lm2
  document.json\jansson\null()
  ```

  **C implementation:** [value.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-986)

  Source: [jansson.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-106) · [LMX adapter: document.lm2:64814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64814)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_d45d771b27ee3a11).

  <a id="reading-method-capi_d45d771b27ee3a11"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\number_value`](../../docs/core_catalog/bindings/document.lm2#L64909)

  number **

  **Call shape [`json_number_value`](../../docs/core_catalog/bindings/document.lm2#L64909):**

  ```lm2
  document.json\jansson\number_value(input_json)
  ```

  **C implementation:** [value.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-965)

  Source: [value.c:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-963) · [jansson.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-315) · [LMX adapter: document.lm2:64903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64903)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_d3554a9c0c990f82).

  <a id="reading-method-capi_d3554a9c0c990f82"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\real`](../../docs/core_catalog/bindings/document.lm2#L64190)

  real **

  **Call shape [`json_real`](../../docs/core_catalog/bindings/document.lm2#L64190):**

  ```lm2
  document.json\jansson\real(input_value)
  ```

  **C implementation:** [value.c:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-922)

  Source: [value.c:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-920) · [jansson.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-102) · [LMX adapter: document.lm2:64184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64184)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_e4e86c2173006d3f).

  <a id="reading-method-capi_e4e86c2173006d3f"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\real_set`](../../docs/core_catalog/bindings/document.lm2#L64685)

  **Call shape [`json_real_set`](../../docs/core_catalog/bindings/document.lm2#L64685):**

  ```lm2
  document.json\jansson\real_set(input_real input_value)
  ```

  **C implementation:** [value.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-944)

  Source: [jansson.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-322) · [LMX adapter: document.lm2:64678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64678)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_9c55e11a69a4709e).

  <a id="reading-method-capi_9c55e11a69a4709e"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\real_value`](../../docs/core_catalog/bindings/document.lm2#L64927)

  **Call shape [`json_real_value`](../../docs/core_catalog/bindings/document.lm2#L64927):**

  ```lm2
  document.json\jansson\real_value(input_real)
  ```

  **C implementation:** [value.c:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-937)

  Source: [jansson.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-314) · [LMX adapter: document.lm2:64922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64922)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_ddeb70d6e46238df).

  <a id="reading-method-capi_ddeb70d6e46238df"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\string`](../../docs/core_catalog/bindings/document.lm2#L64174)

  **Call shape [`json_string`](../../docs/core_catalog/bindings/document.lm2#L64174):**

  ```lm2
  document.json\jansson\string(input_value)
  ```

  **C implementation:** [value.c:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-751)

  Source: [jansson.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-97) · [LMX adapter: document.lm2:64169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64169)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_a7e78d2668b00673).

  <a id="reading-method-capi_a7e78d2668b00673"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\string_length`](../../docs/core_catalog/bindings/document.lm2#L64945)

  **Call shape [`json_string_length`](../../docs/core_catalog/bindings/document.lm2#L64945):**

  ```lm2
  document.json\jansson\string_length(input_string)
  ```

  **C implementation:** [value.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-772)

  Source: [jansson.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-312) · [LMX adapter: document.lm2:64940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64940)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_096d9072c0f40e04).

  <a id="reading-method-capi_096d9072c0f40e04"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\string_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64179)

  **Call shape [`json_string_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64179):**

  ```lm2
  document.json\jansson\string_nocheck(input_value)
  ```

  **C implementation:** [value.c:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-735)

  Source: [jansson.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-99) · [LMX adapter: document.lm2:64169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64169)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_8731e3f85109456f).

  <a id="reading-method-capi_8731e3f85109456f"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\string_set`](../../docs/core_catalog/bindings/document.lm2#L64558)

  **Call shape [`json_string_set`](../../docs/core_catalog/bindings/document.lm2#L64558):**

  ```lm2
  document.json\jansson\string_set(input_string input_value)
  ```

  **C implementation:** [value.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-805)

  Source: [jansson.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-317) · [LMX adapter: document.lm2:64551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64551)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_674aba17385188a5).

  <a id="reading-method-capi_674aba17385188a5"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\string_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64564)

  **Call shape [`json_string_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64564):**

  ```lm2
  document.json\jansson\string_set_nocheck(input_string input_value)
  ```

  **C implementation:** [value.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-779)

  Source: [jansson.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-319) · [LMX adapter: document.lm2:64551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64551)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_e93ebcd9c60f22c9).

  <a id="reading-method-capi_e93ebcd9c60f22c9"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\string_setn`](../../docs/core_catalog/bindings/document.lm2#L64626)

  **Call shape [`json_string_setn`](../../docs/core_catalog/bindings/document.lm2#L64626):**

  ```lm2
  document.json\jansson\string_setn(input_string input_value input_len)
  ```

  **C implementation:** [value.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-812)

  Source: [jansson.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-318) · [LMX adapter: document.lm2:64617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64617)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_dfce0d50b6d9b57d).

  <a id="reading-method-capi_dfce0d50b6d9b57d"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\string_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64633)

  **Call shape [`json_string_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64633):**

  ```lm2
  document.json\jansson\string_setn_nocheck(input_string input_value input_len)
  ```

  **C implementation:** [value.c:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-786)

  Source: [jansson.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-320) · [LMX adapter: document.lm2:64617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64617)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_8d5ae43ddf530b53).

  <a id="reading-method-capi_8d5ae43ddf530b53"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\string_value`](../../docs/core_catalog/bindings/document.lm2#L64936)

  **Call shape [`json_string_value`](../../docs/core_catalog/bindings/document.lm2#L64936):**

  ```lm2
  document.json\jansson\string_value(input_string)
  ```

  **C implementation:** [value.c:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-765)

  Source: [jansson.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-311) · [LMX adapter: document.lm2:64931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64931)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_109b988686584608).

  <a id="reading-method-capi_109b988686584608"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\stringn`](../../docs/core_catalog/bindings/document.lm2#L64225)

  **Call shape [`json_stringn`](../../docs/core_catalog/bindings/document.lm2#L64225):**

  ```lm2
  document.json\jansson\stringn(input_value input_len)
  ```

  **C implementation:** [value.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-758)

  Source: [jansson.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-98) · [LMX adapter: document.lm2:64218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64218)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_a64763c3bd53caa7).

  <a id="reading-method-capi_a64763c3bd53caa7"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\stringn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64231)

  **Call shape [`json_stringn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L64231):**

  ```lm2
  document.json\jansson\stringn_nocheck(input_value input_len)
  ```

  **C implementation:** [value.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-742)

  Source: [jansson.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-100) · [LMX adapter: document.lm2:64218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64218)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_0a007480efc1010f).

  <a id="reading-method-capi_0a007480efc1010f"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\true`](../../docs/core_catalog/bindings/document.lm2#L64842)

  simple values **

  **Call shape [`json_true`](../../docs/core_catalog/bindings/document.lm2#L64842):**

  ```lm2
  document.json\jansson\true()
  ```

  **C implementation:** [value.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-976)

  Source: [value.c:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-974) · [jansson.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-103) · [LMX adapter: document.lm2:64814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64814)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_6226aa7f87b4e3c0).

  <a id="reading-method-capi_6226aa7f87b4e3c0"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

<a id="purpose-serialization"></a>
## JSON serialization and writing

Serialization converts a tree to JSON text. The result can be a new buffer, output written into supplied storage or a sequence of output-callback calls.

| Arguments | Meaning and use |
| --- | --- |
| `json`, `item`, `object`, `value` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `key` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |
| `flags`, `fmt`, `buffer`, `output`, `length`, `prebuffer`, `format`, `callback` | Parse/output mode, diagnostic error and a text buffer or callback. A Jansson callback receives user data; output/textp receives allocated text where specified. |

- [`document.json\NCJdump`](../../docs/core_catalog/bindings/document.lm2#L65685)

  dump NCjson* object to output file

  **Call shape [`NCJdump`](../../docs/core_catalog/bindings/document.lm2#L65685):**

  ```lm2
  document.json\netcdf\NCJdump(input_json input_flags input_arg3)
  ```

  **C implementation:** [ncjson.c:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1301)

  Source: [ncjson.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-130) · [LMX adapter: document.lm2:65674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65674) · [ncjson.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-131) · [LMX adapter: document.lm2:65674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65674)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_73f88ac109857adb).

  <a id="reading-method-capi_73f88ac109857adb"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.json\NCJoverwrite`](../../docs/core_catalog/bindings/document.lm2#L65553)

  Overwrite key-value pair in a dict object. Act like NCJinsert if key not found

  **Call shape [`NCJoverwrite`](../../docs/core_catalog/bindings/document.lm2#L65553):**

  ```lm2
  document.json\netcdf\NCJoverwrite(input_object input_key input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Overwrite key-value pair in a dict object.
  If key does not exist, then act like NCJinsert().

  </details>

  **C implementation:** [ncjson.c:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1108)

  Source: [ncjson.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1104) · [ncjson.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-116) · [LMX adapter: document.lm2:65543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65543)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e847800ca78f9c91).

  <a id="reading-method-capi_e847800ca78f9c91"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.json\Print`](../../docs/core_catalog/bindings/document.lm2#L63988)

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

  **Call shape [`cJSON_Print`](../../docs/core_catalog/bindings/document.lm2#L63988):**

  ```lm2
  document.json\cjson\Print(input_item)
  ```

  <a id="worked-capi_daa1ad85f1c3d335"></a>
  **LMX example · `cJSON_Print`**

  Save the address returned by `Print` and check it before accessing the data.

  ```lm2
  address :@char document.json\cjson\Print(item)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [cJSON.c:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1302)

  Source: [cJSON.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-161) · [LMX adapter: document.lm2:63982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63982) · [cJSON.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-162) · [LMX adapter: document.lm2:63982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63982)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_daa1ad85f1c3d335).

  <a id="reading-method-capi_daa1ad85f1c3d335"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.json\PrintBuffered`](../../docs/core_catalog/bindings/document.lm2#L63846)

  Render a cJSON entity to text using a buffered strategy. prebuffer is a guess at the final size. guessing well reduces reallocation. fmt=0 gives unformatted, =1 gives formatted

  **Call shape [`cJSON_PrintBuffered`](../../docs/core_catalog/bindings/document.lm2#L63846):**

  ```lm2
  document.json\cjson\PrintBuffered(input_item input_prebuffer input_fmt)
  ```

  **C implementation:** [cJSON.c:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1312)

  Source: [cJSON.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-165) · [LMX adapter: document.lm2:63835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63835) · [cJSON.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-166) · [LMX adapter: document.lm2:63835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63835)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_637eec934817bced).

  <a id="reading-method-capi_637eec934817bced"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.json\PrintPreallocated`](../../docs/core_catalog/bindings/document.lm2#L63792)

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

  **Call shape [`cJSON_PrintPreallocated`](../../docs/core_catalog/bindings/document.lm2#L63792):**

  ```lm2
  document.json\cjson\PrintPreallocated(input_item input_buffer input_length input_format)
  ```

  **C implementation:** [cJSON.c:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1343)

  Source: [cJSON.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-168) · [LMX adapter: document.lm2:63779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63779) · [cJSON.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-169) · [LMX adapter: document.lm2:63779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63779)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_f95daf60173b78e0).

  <a id="reading-method-capi_f95daf60173b78e0"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.json\PrintUnformatted`](../../docs/core_catalog/bindings/document.lm2#L63994)

  Render a cJSON entity to text for transfer/storage without any formatting.

  **Call shape [`cJSON_PrintUnformatted`](../../docs/core_catalog/bindings/document.lm2#L63994):**

  ```lm2
  document.json\cjson\PrintUnformatted(input_item)
  ```

  **C implementation:** [cJSON.c:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-1307)

  Source: [cJSON.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-163) · [LMX adapter: document.lm2:63982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63982) · [cJSON.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-164) · [LMX adapter: document.lm2:63982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63982)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_7a063f6659c8e1d6).

  <a id="reading-method-capi_7a063f6659c8e1d6"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

  <a id="scenario-data_json_build_roundtrip"></a>
  **Build JSON and read it back**

  Create an object from individual fields and serialize it. The library escapes quotes inside the name; parse the resulting string and compare the new tree with the original.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"

  JsonBuildRoundtrip:
      return: int
      run:
          []char:
              nameKey := "name\0"
              personName := "Ada \"L.\"\0"
              tasksKey := "tasks\0"
          root :@document.json\cjson\cJSON document.json\CreateObject()
          standard.assert(root != 0)
          standard.assert(document.json\AddStringToObject(root, @nameKey[0], @personName[0]) != 0)
          standard.assert(document.json\AddNumberToObject(root, @tasksKey[0], 3) != 0)
          encoded :@char document.json\PrintUnformatted(root)
          standard.assert(encoded != 0)
          standard.assert(standard.strcmp(encoded, "{\"name\":\"Ada \\\"L.\\\"\",\"tasks\":3}") = 0)
          restored :@document.json\cjson\cJSON document.json\Parse(encoded)
          standard.assert(restored != 0 && document.json\Compare(root, restored, 1))
          standard.puts(encoded)
          document.json\Delete(restored)
          document.json\free(encoded)
          document.json\Delete(root)
          return: 0
  ```

  The two trees are equal. The serialized string and the trees are independently owned, so release all three after printing the result.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_build_roundtrip.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_build_roundtrip.lm3&lang=en&ref=main#line-1)

- [`document.json\dump_callback`](../../docs/core_catalog/bindings/document.lm2#L64430)

  **Call shape [`json_dump_callback`](../../docs/core_catalog/bindings/document.lm2#L64430):**

  ```lm2
  document.json\jansson\dump_callback(input_json input_callback input_data input_flags)
  ```

  **C implementation:** [dump.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=en#line-483)

  Source: [jansson.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-399) · [LMX adapter: document.lm2:64418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64418)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_af4b923613ae09d9).

  <a id="reading-method-capi_af4b923613ae09d9"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.json\dump_file`](../../docs/core_catalog/bindings/document.lm2#L64386)

  **Call shape [`json_dump_file`](../../docs/core_catalog/bindings/document.lm2#L64386):**

  ```lm2
  document.json\jansson\dump_file(input_json input_path input_flags)
  ```

  **C implementation:** [dump.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=en#line-468)

  Source: [jansson.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-398) · [LMX adapter: document.lm2:64377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64377)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_ef98f85adcfbd30b).

  <a id="reading-method-capi_ef98f85adcfbd30b"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.json\dumpb`](../../docs/core_catalog/bindings/document.lm2#L64459)

  **Call shape [`json_dumpb`](../../docs/core_catalog/bindings/document.lm2#L64459):**

  ```lm2
  document.json\jansson\dumpb(input_json input_buffer input_size input_flags)
  ```

  **C implementation:** [dump.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=en#line-451)

  Source: [jansson.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-395) · [LMX adapter: document.lm2:64449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64449)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_1a40d491e65c96a6).

  <a id="reading-method-capi_1a40d491e65c96a6"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.json\dumpf`](../../docs/core_catalog/bindings/document.lm2#L64444)

  **Call shape [`json_dumpf`](../../docs/core_catalog/bindings/document.lm2#L64444):**

  ```lm2
  document.json\jansson\dumpf(input_json input_output input_flags)
  ```

  **C implementation:** [dump.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=en#line-460)

  Source: [jansson.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-396) · [LMX adapter: document.lm2:64435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64435)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_1fde950fe44ebfe5).

  <a id="reading-method-capi_1fde950fe44ebfe5"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.json\dumpfd`](../../docs/core_catalog/bindings/document.lm2#L64413)

  **Call shape [`json_dumpfd`](../../docs/core_catalog/bindings/document.lm2#L64413):**

  ```lm2
  document.json\jansson\dumpfd(input_json input_output input_flags)
  ```

  **C implementation:** [dump.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=en#line-464)

  Source: [jansson.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-397) · [LMX adapter: document.lm2:64404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64404)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_6edc1ef179b468ac).

  <a id="reading-method-capi_6edc1ef179b468ac"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.json\dumps`](../../docs/core_catalog/bindings/document.lm2#L64482)

  **Call shape [`json_dumps`](../../docs/core_catalog/bindings/document.lm2#L64482):**

  ```lm2
  document.json\jansson\dumps(input_json input_flags)
  ```

  **C implementation:** [dump.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fdump.c&lang=en#line-428)

  Source: [jansson.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-394) · [LMX adapter: document.lm2:64475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64475)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_b9156ccd2ddf1730).

  <a id="reading-method-capi_b9156ccd2ddf1730"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.json\sprintf`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_f40f7612785b2f6b)

  sprintf

  **Call form `json_sprintf`:** variadic arguments require a finite typed specialization

  **C implementation:** [value.c:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-871)

  Source: [jansson.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-340) · [LMX description: acoustic_jansson.lmx:156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-156) · [jansson.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-342) · [LMX description: acoustic_jansson.lmx:156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-156)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_f40f7612785b2f6b).

  <a id="reading-method-capi_f40f7612785b2f6b"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.json\vsprintf`](../../docs/core_catalog/bindings/document.lm2#L64288)

  **Call shape [`json_vsprintf`](../../docs/core_catalog/bindings/document.lm2#L64288):**

  ```lm2
  document.json\jansson\vsprintf(input_fmt input_ap)
  ```

  **C implementation:** [value.c:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-839)

  Source: [jansson.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-344) · [LMX adapter: document.lm2:64281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64281)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_7f75ac2d2c3ad6b4).

  <a id="reading-method-capi_7f75ac2d2c3ad6b4"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.json\NCJunparse`](../../docs/core_catalog/bindings/document.lm2#L65702)

  Unparser to convert NCjson object to text in buffer

  **Call shape [`NCJunparse`](../../docs/core_catalog/bindings/document.lm2#L65702):**

  ```lm2
  document.json\netcdf\NCJunparse(input_json input_flags input_textp)
  ```

  **C implementation:** [ncjson.c:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1143)

  Source: [ncjson.c:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1140) · [ncjson.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-122) · [LMX adapter: document.lm2:65690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65690)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_63f397ee83c8f1ab).

  <a id="reading-method-capi_63f397ee83c8f1ab"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

<a id="purpose-resources"></a>
## Contexts, memory and comparison

Copying, comparison and cleanup operate on objects of the selected library. Allocator settings determine memory provenance; NCJ, cJSON and Jansson retain their own ownership rules.

### netCDF JSON helper values

| Arguments | Meaning and use |
| --- | --- |
| `object`, `json`, `value` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `key`, `n` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |
| `object`, `key`, `json`, `value`, `dict`, `clonep`, `valuep`, `outsort` | An NCJ value, dictionary key and locations for a node/copy/kind. Copying returns an independent representation through clonep. |

- [`document.json\NCJappend`](../../docs/core_catalog/bindings/document.lm2#L65750)

  Append value to an array or dict object.

  **Call shape [`NCJappend`](../../docs/core_catalog/bindings/document.lm2#L65750):**

  ```lm2
  document.json\netcdf\NCJappend(input_object input_value)
  ```

  **C implementation:** [ncjson.c:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1054)

  Source: [ncjson.c:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1052) · [ncjson.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-101) · [LMX adapter: document.lm2:65743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65743)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_661e470e6a3e732d).

  <a id="reading-method-capi_661e470e6a3e732d"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.json\NCJappendint`](../../docs/core_catalog/bindings/document.lm2#L65595)

  Append int value to an array or dict object.

  **Call shape [`NCJappendint`](../../docs/core_catalog/bindings/document.lm2#L65595):**

  ```lm2
  document.json\netcdf\NCJappendint(input_object input_n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Append int value into an array/dict object.

  </details>

  **C implementation:** [ncjson.c:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1090)

  Source: [ncjson.c:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1088) · [ncjson.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-107) · [LMX adapter: document.lm2:65587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65587)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_da1d17e1f998d296).

  <a id="reading-method-capi_da1d17e1f998d296"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.json\NCJclone`](../../docs/core_catalog/bindings/document.lm2#L65654)

  Deep clone a json object

  **Call shape [`NCJclone`](../../docs/core_catalog/bindings/document.lm2#L65654):**

  ```lm2
  document.json\netcdf\NCJclone(input_json input_clonep)
  ```

  **C implementation:** [ncjson.c:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-882)

  Source: [ncjson.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-125) · [LMX adapter: document.lm2:65645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65645) · [ncjson.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-126) · [LMX adapter: document.lm2:65645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65645)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_cbd23dda9812a0d9).

  <a id="reading-method-capi_cbd23dda9812a0d9"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.json\NCJcvt`](../../docs/core_catalog/bindings/document.lm2#L65640)

  Convert one json sort to value of another type; don't use union so we can know when to reclaim sval

  **Call shape [`NCJcvt`](../../docs/core_catalog/bindings/document.lm2#L65640):**

  ```lm2
  document.json\netcdf\NCJcvt(input_value input_outsort input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Convert a JSON value to an equivalent value of a specified sort

  </details>

  **C implementation:** [ncjson.c:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-731)

  Source: [ncjson.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-729) · [ncjson.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-95) · [LMX adapter: document.lm2:65628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65628)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9c5f6c395dde1360).

  <a id="reading-method-capi_9c5f6c395dde1360"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.json\NCJdictget`](../../docs/core_catalog/bindings/document.lm2#L65623)

  Get dict key value by name

  **Call shape [`NCJdictget`](../../docs/core_catalog/bindings/document.lm2#L65623):**

  ```lm2
  document.json\netcdf\NCJdictget(input_dict input_key input_valuep)
  ```

  **C implementation:** [ncjson.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-626)

  Source: [ncjson.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-89) · [LMX adapter: document.lm2:65613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65613) · [ncjson.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-90) · [LMX adapter: document.lm2:65613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65613)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4c6c927347fc31d1).

  <a id="reading-method-capi_4c6c927347fc31d1"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.json\NCJdictlookup`](../../docs/core_catalog/bindings/document.lm2#L65608)

  Functional version of NCJdictget

  **Call shape [`NCJdictlookup`](../../docs/core_catalog/bindings/document.lm2#L65608):**

  ```lm2
  document.json\netcdf\NCJdictlookup(input_dict input_key)
  ```

  **C implementation:** [ncjson.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-649)

  Source: [ncjson.c:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-647) · [ncjson.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-92) · [LMX adapter: document.lm2:65600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65600)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fa8736fb2695f30a).

  <a id="reading-method-capi_fa8736fb2695f30a"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.json\NCJdictsort`](../../docs/core_catalog/bindings/document.lm2#L65729)

  Sort a dictionary by key

  **Call shape [`NCJdictsort`](../../docs/core_catalog/bindings/document.lm2#L65729):**

  ```lm2
  document.json\netcdf\NCJdictsort(input_jdict)
  ```

  **C implementation:** [ncjson.c:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1318)

  Source: [ncjson.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-136) · [LMX adapter: document.lm2:65724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65724) · [ncjson.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-137) · [LMX adapter: document.lm2:65724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65724)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_454e151352c9664b).

  <a id="reading-method-capi_454e151352c9664b"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.json\NCJinsert`](../../docs/core_catalog/bindings/document.lm2#L65539)

  Insert (string)key-(NCjson*)value pair into a dict object. key will be copied; jvalue will not

  **Call shape [`NCJinsert`](../../docs/core_catalog/bindings/document.lm2#L65539):**

  ```lm2
  document.json\netcdf\NCJinsert(input_object input_key input_jvalue)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Insert key-value pair into a dict object. key will be strdup'd, jvalue will be used without copying.
  If key already exists, then it's value is overwritten

  </details>

  **C implementation:** [ncjson.c:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-977)

  Source: [ncjson.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-973) · [ncjson.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-110) · [LMX adapter: document.lm2:65529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65529)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c3fae8addd96309b).

  <a id="reading-method-capi_c3fae8addd96309b"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.json\NCJinsertint`](../../docs/core_catalog/bindings/document.lm2#L65524)

  Insert key-value pair into a dict object. key and value will be copied

  **Call shape [`NCJinsertint`](../../docs/core_catalog/bindings/document.lm2#L65524):**

  ```lm2
  document.json\netcdf\NCJinsertint(input_object input_key input_n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Insert key-value pair into a dict object. key will be strdup'd

  </details>

  **C implementation:** [ncjson.c:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1033)

  Source: [ncjson.c:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1031) · [ncjson.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-119) · [LMX adapter: document.lm2:65514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65514)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_423059d24ca92e9a).

  <a id="reading-method-capi_423059d24ca92e9a"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.json\NCJnew`](../../docs/core_catalog/bindings/document.lm2#L65478)

  Create a new JSON node of a given sort

  **Call shape [`NCJnew`](../../docs/core_catalog/bindings/document.lm2#L65478):**

  ```lm2
  document.json\netcdf\NCJnew(input_sort input_objectp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Build Functions

  </details>

  **C implementation:** [ncjson.c:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-569)

  Source: [ncjson.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-566) · [ncjson.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-80) · [LMX adapter: document.lm2:65470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65470)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_226285a09c93e559).

  <a id="reading-method-capi_226285a09c93e559"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.json\NCJreclaim`](../../docs/core_catalog/bindings/document.lm2#L65739)

  Reclaim a JSON tree

  **Call shape [`NCJreclaim`](../../docs/core_catalog/bindings/document.lm2#L65739):**

  ```lm2
  document.json\netcdf\NCJreclaim(input_json)
  ```

  <a id="worked-capi_09723d711859db97"></a>
  **LMX example · `NCJreclaim`**

  Count calls to `NCJreclaim` while processing the next item.

  ```lm2
  if: hasItem
      document.json\netcdf\NCJreclaim(json)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **C implementation:** [ncjson.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-526)

  Source: [ncjson.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-77) · [LMX adapter: document.lm2:65733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65733) · [ncjson.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-78) · [LMX adapter: document.lm2:65733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65733)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_09723d711859db97).

  <a id="reading-method-capi_09723d711859db97"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

- [`document.json\NCJtotext`](../../docs/core_catalog/bindings/document.lm2#L65669)

  convert NCjson* object to output string

  **Call shape [`NCJtotext`](../../docs/core_catalog/bindings/document.lm2#L65669):**

  ```lm2
  document.json\netcdf\NCJtotext(input_json input_flags)
  ```

  **C implementation:** [ncjson.c:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fncjson.c&lang=en#line-1287)

  Source: [ncjson.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-133) · [LMX adapter: document.lm2:65659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65659) · [ncjson.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fncjson.h&lang=en#line-134) · [LMX adapter: document.lm2:65659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65659)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_efe9d103c1218070).

  <a id="reading-method-capi_efe9d103c1218070"></a>

  [Explore: How scientific datasets keep large arrays together with their meaning](../read.html?doc=html/reading/scientific-arrays.en.md&lang=en)

### Comparison, copying and JSON Patch

| Arguments | Meaning and use |
| --- | --- |
| `object`, `value`, `target`, `item` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `from`, `to`, `patches`, `patch`, `a`, `b`, `value1`, `value2` | Source/destination documents, a JSON Patch or two values to compare. Recurse selects deep copying; case_sensitive controls cJSON key comparison. |

- [`document.json\cJSONUtils_ApplyPatches`](../../docs/core_catalog/bindings/document.lm2#L63325)

  Returns 0 for success.

  **Call shape [`cJSONUtils_ApplyPatches`](../../docs/core_catalog/bindings/document.lm2#L63325):**

  ```lm2
  document.json\cjson\cJSONUtils_ApplyPatches(input_object input_patches)
  ```

  **C implementation:** [cJSON_Utils.c:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1038)

  Source: [cJSON_Utils.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-43) · [LMX adapter: document.lm2:63318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63318) · [cJSON_Utils.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-44) · [LMX adapter: document.lm2:63318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63318)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_6f3e6a0190bcb582).

  <a id="reading-method-capi_6f3e6a0190bcb582"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\cJSONUtils_ApplyPatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63331)

  **Call shape [`cJSONUtils_ApplyPatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63331):**

  ```lm2
  document.json\cjson\cJSONUtils_ApplyPatchesCaseSensitive(input_object input_patches)
  ```

  **C implementation:** [cJSON_Utils.c:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1067)

  Source: [cJSON_Utils.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-45) · [LMX adapter: document.lm2:63318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63318)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_0d65ca09e311aefb).

  <a id="reading-method-capi_0d65ca09e311aefb"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

  <a id="scenario-data_json_patch"></a>
  **Apply JSON Patch operations**

  JSON Patch represents edits as an array of operations. Replace a task priority and append another tag without rebuilding the entire document.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"

  JsonPatch:
      return: int
      run:
          []char:
              taskJson := "{\"priority\":1,\"tags\":[\"todo\"]}\0"
              changesJson := "[{\"op\":\"replace\",\"path\":\"/priority\",\"value\":3},{\"op\":\"add\",\"path\":\"/tags/-\",\"value\":\"review\"}]\0"
              priorityKey := "priority\0"
              tagsKey := "tags\0"
          @document.json\cjson\cJSON:
              root := document.json\Parse(@taskJson[0])
              patch := document.json\Parse(@changesJson[0])
          standard.assert(root != 0 && patch != 0)
          standard.assert(document.json\cJSONUtils_ApplyPatchesCaseSensitive(root, patch) = 0)
          standard.assert(document.json\GetNumberValue(document.json\GetObjectItemCaseSensitive(root, @priorityKey[0])) = 3)
          standard.assert(document.json\GetArraySize(document.json\GetObjectItemCaseSensitive(root, @tagsKey[0])) = 2)
          encoded :@char document.json\PrintUnformatted(root)
          standard.assert(encoded != 0)
          standard.puts(encoded)
          document.json\free(encoded)
          document.json\Delete(patch)
          document.json\Delete(root)
          return: 0
  ```

  The priority becomes 3 and the tag array contains two elements. Print the updated document and release both it and the patch array.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_patch.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_json_patch.lm3&lang=en&ref=main#line-1)

- [`document.json\cJSONUtils_GenerateMergePatch`](../../docs/core_catalog/bindings/document.lm2#L63135)

  NOTE: This modifies objects in 'from' and 'to' by sorting the elements by their key

  **Call shape [`cJSONUtils_GenerateMergePatch`](../../docs/core_catalog/bindings/document.lm2#L63135):**

  ```lm2
  document.json\cjson\cJSONUtils_GenerateMergePatch(input_from input_to)
  ```

  **C implementation:** [cJSON_Utils.c:1473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1473)

  Source: [cJSON_Utils.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-73) · [LMX adapter: document.lm2:63128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63128) · [cJSON_Utils.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-74) · [LMX adapter: document.lm2:63128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63128)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_fb19933555533426).

  <a id="reading-method-capi_fb19933555533426"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\cJSONUtils_GenerateMergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63141)

  **Call shape [`cJSONUtils_GenerateMergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63141):**

  ```lm2
  document.json\cjson\cJSONUtils_GenerateMergePatchCaseSensitive(input_from input_to)
  ```

  **C implementation:** [cJSON_Utils.c:1478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1478)

  Source: [cJSON_Utils.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-75) · [LMX adapter: document.lm2:63128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63128)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_fdea25977f4a30bd).

  <a id="reading-method-capi_fdea25977f4a30bd"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\cJSONUtils_GeneratePatches`](../../docs/core_catalog/bindings/document.lm2#L63148)

  NOTE: This modifies objects in 'from' and 'to' by sorting the elements by their key

  **Call shape [`cJSONUtils_GeneratePatches`](../../docs/core_catalog/bindings/document.lm2#L63148):**

  ```lm2
  document.json\cjson\cJSONUtils_GeneratePatches(input_from input_to)
  ```

  <a id="worked-capi_da0dc2df211ea13d"></a>
  **LMX example · `cJSONUtils_GeneratePatches`**

  Save the address returned by `cJSONUtils_GeneratePatches` and check it before accessing the data.

  ```lm2
  address :@document.json\cjson\cJSON document.json\cjson\cJSONUtils_GeneratePatches(from to)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [cJSON_Utils.c:1281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1281)

  Source: [cJSON_Utils.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-38) · [LMX adapter: document.lm2:63128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63128) · [cJSON_Utils.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-39) · [LMX adapter: document.lm2:63128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63128)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_da0dc2df211ea13d).

  <a id="reading-method-capi_da0dc2df211ea13d"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\cJSONUtils_GeneratePatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63154)

  **Call shape [`cJSONUtils_GeneratePatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63154):**

  ```lm2
  document.json\cjson\cJSONUtils_GeneratePatchesCaseSensitive(input_from input_to)
  ```

  **C implementation:** [cJSON_Utils.c:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1296)

  Source: [cJSON_Utils.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-40) · [LMX adapter: document.lm2:63128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63128)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_c1342475a3494547).

  <a id="reading-method-capi_c1342475a3494547"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\cJSONUtils_MergePatch`](../../docs/core_catalog/bindings/document.lm2#L63614)

  target will be modified by patch. return value is new ptr for target.

  **Call shape [`cJSONUtils_MergePatch`](../../docs/core_catalog/bindings/document.lm2#L63614):**

  ```lm2
  document.json\cjson\cJSONUtils_MergePatch(input_target input_patch)
  ```

  **C implementation:** [cJSON_Utils.c:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1381)

  Source: [cJSON_Utils.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-69) · [LMX adapter: document.lm2:63606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63606) · [cJSON_Utils.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-70) · [LMX adapter: document.lm2:63606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63606)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_3027d21dc7dec654).

  <a id="reading-method-capi_3027d21dc7dec654"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\cJSONUtils_MergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63620)

  **Call shape [`cJSONUtils_MergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63620):**

  ```lm2
  document.json\cjson\cJSONUtils_MergePatchCaseSensitive(input_target input_patch)
  ```

  **C implementation:** [cJSON_Utils.c:1386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-1386)

  Source: [cJSON_Utils.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-71) · [LMX adapter: document.lm2:63606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63606)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_5e58eb7d4eeafcb5).

  <a id="reading-method-capi_5e58eb7d4eeafcb5"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\Compare`](../../docs/core_catalog/bindings/document.lm2#L63471)

  Recursively compare two cJSON items for equality. If either a or b is NULL or invalid, they will be considered unequal. case_sensitive determines if object keys are treated case sensitive (1) or case insensitive (0)

  **Call shape [`cJSON_Compare`](../../docs/core_catalog/bindings/document.lm2#L63471):**

  ```lm2
  document.json\cjson\Compare(input_a input_b input_case_sensitive)
  ```

  **C implementation:** [cJSON.c:3057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3057)

  Source: [cJSON.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-259) · [LMX adapter: document.lm2:63461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63461) · [cJSON.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-261) · [LMX adapter: document.lm2:63461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63461)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_8f265bd96daedb57).

  <a id="reading-method-capi_8f265bd96daedb57"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\Duplicate`](../../docs/core_catalog/bindings/document.lm2#L63805)

  Duplicate a cJSON item

  **Call shape [`cJSON_Duplicate`](../../docs/core_catalog/bindings/document.lm2#L63805):**

  ```lm2
  document.json\cjson\Duplicate(input_item input_recurse)
  ```

  **C implementation:** [cJSON.c:2769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2769)

  Source: [cJSON.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-254) · [LMX adapter: document.lm2:63797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63797) · [cJSON.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-255) · [LMX adapter: document.lm2:63797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63797)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_bc19b8166d03b36f).

  <a id="reading-method-capi_bc19b8166d03b36f"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\copy`](../../docs/core_catalog/bindings/document.lm2#L65098)

  copying

  **Call shape [`json_copy`](../../docs/core_catalog/bindings/document.lm2#L65098):**

  ```lm2
  document.json\jansson\copy(input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  copying **

  </details>

  **C implementation:** [value.c:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-1058)

  Source: [value.c:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-1056) · [jansson.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-351) · [LMX adapter: document.lm2:65092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65092)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_7f90e103d223f411).

  <a id="reading-method-capi_7f90e103d223f411"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\deep_copy`](../../docs/core_catalog/bindings/document.lm2#L64965)

  **Call shape [`json_deep_copy`](../../docs/core_catalog/bindings/document.lm2#L64965):**

  ```lm2
  document.json\jansson\deep_copy(input_value)
  ```

  **C implementation:** [value.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-1082)

  Source: [jansson.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-354) · [LMX adapter: document.lm2:64960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64960)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_8bffdc5ee66d3cd2).

  <a id="reading-method-capi_8bffdc5ee66d3cd2"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

  <a id="scenario-data_jansson_deep_copy"></a>
  **Modify an independent JSON copy**

  Deep-copy a document with nested settings. Editing the nested object in the copy must leave the original unchanged, unlike reusing the same tree.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"

  JanssonDeepCopy:
      return: int
      run:
          []char:
              settingsJson := "{\"settings\":{\"retries\":3}}\0"
              settingsKey := "settings\0"
              retriesKey := "retries\0"
          original :@document.json\jansson\json_t document.json\loads(@settingsJson[0], 0, 0)
          standard.assert(original != 0)
          copy :@document.json\jansson\json_t document.json\deep_copy(original)
          standard.assert(copy != 0)
          settings :@document.json\jansson\json_t document.json\object_get(copy, @settingsKey[0])
          standard.assert(settings != 0)
          replacement :@document.json\jansson\json_t document.json\integer(7)
          standard.assert(replacement != 0)
          standard.assert(document.json\object_set_new(settings, @retriesKey[0], replacement) = 0)
          standard.assert(document.json\integer_value(document.json\object_get(document.json\object_get(original, @settingsKey[0]), @retriesKey[0])) = 3)
          standard.assert(document.json\integer_value(document.json\object_get(settings, @retriesKey[0])) = 7)
          document.json\decref(copy)
          document.json\decref(original)
          standard.puts("retries: original 3, copy 7")
          return: 0
  ```

  The original retry count remains 3 and the copy contains 7. Release both documents separately; set_new transfers ownership of the new integer to its object.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jansson_deep_copy.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jansson_deep_copy.lm3&lang=en&ref=main#line-1)

- [`document.json\equal`](../../docs/core_catalog/bindings/document.lm2#L64956)

  equality

  **Call shape [`json_equal`](../../docs/core_catalog/bindings/document.lm2#L64956):**

  ```lm2
  document.json\jansson\equal(input_value1 input_value2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  equality **

  </details>

  **C implementation:** [value.c:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-1022)

  Source: [value.c:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-1020) · [jansson.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-347) · [LMX adapter: document.lm2:64949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64949)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_c0c2021a34cf995c).

  <a id="reading-method-capi_c0c2021a34cf995c"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

### Memory, ownership and version information

| Arguments | Meaning and use |
| --- | --- |
| `json`, `object`, `item` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `fmt`, `malloc_fn`, `free_fn`, `error`, `flags`, `realloc_fn`, `pointer`, `hooks` | Compatible allocators and allocated memory, a pack/unpack format or a version triple to compare. |

- [`document.json\cJSONUtils_GetPointer`](../../docs/core_catalog/bindings/document.lm2#L63344)

  Implement RFC6901 (https://tools.ietf.org/html/rfc6901) JSON Pointer spec.

  **Call shape [`cJSONUtils_GetPointer`](../../docs/core_catalog/bindings/document.lm2#L63344):**

  ```lm2
  document.json\cjson\cJSONUtils_GetPointer(input_object input_pointer)
  ```

  **C implementation:** [cJSON_Utils.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-348)

  Source: [cJSON_Utils.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-33) · [LMX adapter: document.lm2:63336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63336) · [cJSON_Utils.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-34) · [LMX adapter: document.lm2:63336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63336)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_1489abc5688aab5d).

  <a id="reading-method-capi_1489abc5688aab5d"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\cJSONUtils_GetPointerCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63350)

  **Call shape [`cJSONUtils_GetPointerCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L63350):**

  ```lm2
  document.json\cjson\cJSONUtils_GetPointerCaseSensitive(input_object input_pointer)
  ```

  **C implementation:** [cJSON_Utils.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.c&lang=en#line-353)

  Source: [cJSON_Utils.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON_Utils.h&lang=en#line-35) · [LMX adapter: document.lm2:63336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63336)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_1081368bfd397ef5).

  <a id="reading-method-capi_1081368bfd397ef5"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\CreateRaw`](../../docs/core_catalog/bindings/document.lm2#L63265)

  raw json

  **Call shape [`cJSON_CreateRaw`](../../docs/core_catalog/bindings/document.lm2#L63265):**

  ```lm2
  document.json\cjson\CreateRaw(input_raw)
  ```

  **C implementation:** [cJSON.c:2566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2566)

  Source: [cJSON.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-207) · [LMX adapter: document.lm2:63259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63259) · [cJSON.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-208) · [LMX adapter: document.lm2:63259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63259)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_15c90a02fae96779).

  <a id="reading-method-capi_15c90a02fae96779"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\Delete`](../../docs/core_catalog/bindings/document.lm2#L63930)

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

  **Call shape [`cJSON_Delete`](../../docs/core_catalog/bindings/document.lm2#L63930):**

  ```lm2
  document.json\cjson\Delete(input_item)
  ```

  **C implementation:** [cJSON.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-253)

  Source: [cJSON.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-170) · [LMX adapter: document.lm2:63925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63925) · [cJSON.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-171) · [LMX adapter: document.lm2:63925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63925)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_c285911607d0ab37).

  <a id="reading-method-capi_c285911607d0ab37"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\GetErrorPtr`](../../docs/core_catalog/bindings/document.lm2#L63857)

  For analysing failed parses. This returns a pointer to the parse error. You'll probably need to look a few chars back to make sense of it. Defined when cJSON_Parse() returns 0. 0 when cJSON_Parse() succeeds.

  **Call shape [`cJSON_GetErrorPtr`](../../docs/core_catalog/bindings/document.lm2#L63857):**

  ```lm2
  document.json\cjson\GetErrorPtr()
  ```

  **C implementation:** [cJSON.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-94)

  Source: [cJSON.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-181) · [LMX adapter: document.lm2:63850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63850) · [cJSON.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-182) · [LMX adapter: document.lm2:63850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63850)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_34d6625128c4b72a).

  <a id="reading-method-capi_34d6625128c4b72a"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\InitHooks`](../../docs/core_catalog/bindings/document.lm2#L63940)

  Supply malloc, realloc and free functions to cJSON

  **Call shape [`cJSON_InitHooks`](../../docs/core_catalog/bindings/document.lm2#L63940):**

  ```lm2
  document.json\cjson\InitHooks(input_hooks)
  ```

  **C implementation:** [cJSON.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-209)

  Source: [cJSON.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-149) · [LMX adapter: document.lm2:63935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63935) · [cJSON.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-150) · [LMX adapter: document.lm2:63935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63935)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_df737a5add77b3f8).

  <a id="reading-method-capi_df737a5add77b3f8"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\Minify`](../../docs/core_catalog/bindings/document.lm2#L63952)

  Minify a strings, remove blank characters(such as ' ', '\t', '\r', '\n') from strings. The input pointer json cannot point to a read-only address area, such as a string constant, but should point to a readable and writable address area.

  **Call shape [`cJSON_Minify`](../../docs/core_catalog/bindings/document.lm2#L63952):**

  ```lm2
  document.json\cjson\Minify(input_json)
  ```

  **C implementation:** [cJSON.c:2909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-2909)

  Source: [cJSON.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-263) · [LMX adapter: document.lm2:63945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63945) · [cJSON.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-266) · [LMX adapter: document.lm2:63945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63945)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_b9b4174e0abfe58c).

  <a id="reading-method-capi_b9b4174e0abfe58c"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\Version`](../../docs/core_catalog/bindings/document.lm2#L63863)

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

  **Call shape [`cJSON_Version`](../../docs/core_catalog/bindings/document.lm2#L63863):**

  ```lm2
  document.json\cjson\Version()
  ```

  <a id="worked-capi_f06f233d0a8ebb48"></a>
  **LMX example · `cJSON_Version`**

  Save the address returned by `Version` and check it before accessing the data.

  ```lm2
  const: address :@char document.json\cjson\Version()
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [cJSON.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-124)

  Source: [cJSON.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-146) · [LMX adapter: document.lm2:63850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63850) · [cJSON.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-147) · [LMX adapter: document.lm2:63850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63850)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_f06f233d0a8ebb48).

  <a id="reading-method-capi_f06f233d0a8ebb48"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\free`](../../docs/core_catalog/bindings/document.lm2#L63901)

  **Call shape [`cJSON_free`](../../docs/core_catalog/bindings/document.lm2#L63901):**

  ```lm2
  document.json\cjson\free(input_object)
  ```

  **C implementation:** [cJSON.c:3187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3187)

  Source: [cJSON.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-300) · [LMX adapter: document.lm2:63897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63897)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_82f823ad5301e890).

  <a id="reading-method-capi_82f823ad5301e890"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\malloc`](../../docs/core_catalog/bindings/document.lm2#L64005)

  malloc/free objects using the malloc/free functions that have been set with cJSON_InitHooks

  **Call shape [`cJSON_malloc`](../../docs/core_catalog/bindings/document.lm2#L64005):**

  ```lm2
  document.json\cjson\malloc(input_size)
  ```

  **C implementation:** [cJSON.c:3182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.c&lang=en#line-3182)

  Source: [cJSON.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-298) · [LMX adapter: document.lm2:63999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63999) · [cJSON.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcjson%2FcJSON.h&lang=en#line-299) · [LMX adapter: document.lm2:63999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-63999)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_a969b97d074e0f05).

  <a id="reading-method-capi_a969b97d074e0f05"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\jansson_version_cmp`](../../docs/core_catalog/bindings/document.lm2#L64202)

  **LMX example:**

  ```lm2
  document.json\jansson\jansson_version_cmp(2 15 1)
  ```

  Expected result — `0`.

  **Call shape [`jansson_version_cmp`](../../docs/core_catalog/bindings/document.lm2#L64202):**

  ```lm2
  document.json\jansson\jansson_version_cmp(input_major input_minor input_micro)
  ```

  **C implementation:** [version.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fversion.c&lang=en#line-16)

  Source: [jansson.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-419) · [LMX adapter: document.lm2:64195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64195)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_49f65f3906c14e7d).

  <a id="reading-method-capi_49f65f3906c14e7d"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\jansson_version_str`](../../docs/core_catalog/bindings/document.lm2#L64811)

  runtime version checking

  **Call shape [`jansson_version_str`](../../docs/core_catalog/bindings/document.lm2#L64811):**

  ```lm2
  document.json\jansson\jansson_version_str()
  ```

  **C implementation:** [version.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fversion.c&lang=en#line-14)

  Source: [jansson.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-416) · [LMX adapter: document.lm2:64805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64805) · [jansson.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-418) · [LMX adapter: document.lm2:64805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64805)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_6219d15ac036be8f).

  <a id="reading-method-capi_6219d15ac036be8f"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\jsmn_init`](../../docs/core_catalog/bindings/document.lm2#L65399)

  Create JSON parser over an array of tokens

  **Call shape [`jsmn_init`](../../docs/core_catalog/bindings/document.lm2#L65399):**

  ```lm2
  document.json\jsmn\jsmn_init(input_parser)
  ```

  **Implementation in header:** [jsmn.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=en#line-456) · [LMX adapter: document.lm2:65394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65394)

  Source: [jsmn.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=en#line-89) · [LMX adapter: document.lm2:65394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65394) · [jsmn.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=en#line-92) · [LMX adapter: document.lm2:65394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65394)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_jsmn.md#method-capi_9ce7ca0b18ad1db1).

  <a id="reading-method-capi_9ce7ca0b18ad1db1"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\decref`](../../docs/core_catalog/bindings/document.lm2#L65018)

  **Call shape [`json_decref`](../../docs/core_catalog/bindings/document.lm2#L65018):**

  ```lm2
  document.json\jansson\decref(input_json)
  ```

  **Implementation in header:** [jansson.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-131) · [LMX adapter: document.lm2:65014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65014)

  Source: [jansson.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-131) · [LMX adapter: document.lm2:65014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65014)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_708542bb97f5a051).

  <a id="reading-method-capi_708542bb97f5a051"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\decrefp`](../../docs/core_catalog/bindings/document.lm2#L65107)

  **Call shape [`json_decrefp`](../../docs/core_catalog/bindings/document.lm2#L65107):**

  ```lm2
  document.json\jansson\decrefp(input_json)
  ```

  **Implementation in header:** [jansson.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-137) · [LMX adapter: document.lm2:65103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65103)

  Source: [jansson.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-137) · [LMX adapter: document.lm2:65103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65103)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_3d295399b7bf484e).

  <a id="reading-method-capi_3d295399b7bf484e"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\delete`](../../docs/core_catalog/bindings/document.lm2#L65024)

  do not call json_delete directly

  **Call shape [`json_delete`](../../docs/core_catalog/bindings/document.lm2#L65024):**

  ```lm2
  document.json\jansson\delete(input_json)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deletion **

  </details>

  **C implementation:** [value.c:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-993)

  Source: [value.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fvalue.c&lang=en#line-991) · [jansson.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-128) · [LMX adapter: document.lm2:65014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65014)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_67f111ced3c6be18).

  <a id="reading-method-capi_67f111ced3c6be18"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\error_code`](../../docs/core_catalog/bindings/document.lm2#L64880)

  **Call shape [`json_error_code`](../../docs/core_catalog/bindings/document.lm2#L64880):**

  ```lm2
  document.json\jansson\error_code(input_e)
  ```

  **Implementation in header:** [jansson.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-181) · [LMX adapter: document.lm2:64875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64875)

  Source: [jansson.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-181) · [LMX adapter: document.lm2:64875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64875)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_3e7862ae784863ec).

  <a id="reading-method-capi_3e7862ae784863ec"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\get_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L64511)

  **Call shape [`json_get_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L64511):**

  ```lm2
  document.json\jansson\get_alloc_funcs(input_malloc_fn input_free_fn)
  ```

  **C implementation:** [memory.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=en#line-89)

  Source: [jansson.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-409) · [LMX adapter: document.lm2:64505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64505)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_50943e125e697b05).

  <a id="reading-method-capi_50943e125e697b05"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\get_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L64524)

  **Call shape [`json_get_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L64524):**

  ```lm2
  document.json\jansson\get_alloc_funcs2(input_malloc_fn input_realloc_fn input_free_fn)
  ```

  **C implementation:** [memory.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=en#line-95)

  Source: [jansson.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-413) · [LMX adapter: document.lm2:64516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64516)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_26df8d67bd5428e0).

  <a id="reading-method-capi_26df8d67bd5428e0"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\incref`](../../docs/core_catalog/bindings/document.lm2#L65010)

  **Call shape [`json_incref`](../../docs/core_catalog/bindings/document.lm2#L65010):**

  ```lm2
  document.json\jansson\incref(input_json)
  ```

  **Implementation in header:** [jansson.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-122) · [LMX adapter: document.lm2:65005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65005)

  Source: [jansson.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-122) · [LMX adapter: document.lm2:65005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-65005)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_f7915f7939ceff4e).

  <a id="reading-method-capi_f7915f7939ceff4e"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\pack`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_e79c0d07a7e298e0)

  pack, unpack

  **Call form `json_pack`:** variadic arguments require a finite typed specialization

  **C implementation:** [pack_unpack.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=en#line-885)

  Source: [jansson.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-324) · [LMX description: acoustic_jansson.lmx:148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-148) · [jansson.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-326) · [LMX description: acoustic_jansson.lmx:148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-148)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_e79c0d07a7e298e0).

  <a id="reading-method-capi_e79c0d07a7e298e0"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\pack_ex`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_71617a4fd8e6cc18)

  **Call form `json_pack_ex`:** variadic arguments require a finite typed specialization

  **C implementation:** [pack_unpack.c:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=en#line-874)

  Source: [jansson.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-327) · [LMX description: acoustic_jansson.lmx:149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-149)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_71617a4fd8e6cc18).

  <a id="reading-method-capi_71617a4fd8e6cc18"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\set_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L64332)

  **Call shape [`json_set_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L64332):**

  ```lm2
  document.json\jansson\set_alloc_funcs(input_malloc_fn input_free_fn)
  ```

  **C implementation:** [memory.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=en#line-76)

  Source: [jansson.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-408) · [LMX adapter: document.lm2:64326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64326)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_e4c39e7be7f1d60f).

  <a id="reading-method-capi_e4c39e7be7f1d60f"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\set_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L64345)

  **Call shape [`json_set_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L64345):**

  ```lm2
  document.json\jansson\set_alloc_funcs2(input_malloc_fn input_realloc_fn input_free_fn)
  ```

  **C implementation:** [memory.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fmemory.c&lang=en#line-82)

  Source: [jansson.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-411) · [LMX adapter: document.lm2:64337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64337)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_b8d9340d0ff3b406).

  <a id="reading-method-capi_b8d9340d0ff3b406"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\unpack`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_17c5e2a3a6a0f997)

  **Call form `json_unpack`:** variadic arguments require a finite typed specialization

  **C implementation:** [pack_unpack.c:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=en#line-947)

  Source: [jansson.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-335) · [LMX description: acoustic_jansson.lmx:169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-169)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_17c5e2a3a6a0f997).

  <a id="reading-method-capi_17c5e2a3a6a0f997"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\unpack_ex`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_9a3840dc1fb199cd)

  **Call form `json_unpack_ex`:** variadic arguments require a finite typed specialization

  **C implementation:** [pack_unpack.c:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=en#line-935)

  Source: [jansson.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-336) · [LMX description: acoustic_jansson.lmx:170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_jansson.lmx&lang=en#line-170)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_9a3840dc1fb199cd).

  <a id="reading-method-capi_9a3840dc1fb199cd"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\vpack_ex`](../../docs/core_catalog/bindings/document.lm2#L64500)

  **Call shape [`json_vpack_ex`](../../docs/core_catalog/bindings/document.lm2#L64500):**

  ```lm2
  document.json\jansson\vpack_ex(input_error input_flags input_fmt input_ap)
  ```

  **C implementation:** [pack_unpack.c:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=en#line-839)

  Source: [jansson.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-329) · [LMX adapter: document.lm2:64487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64487)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_f55b97655a34bc95).

  <a id="reading-method-capi_f55b97655a34bc95"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

- [`document.json\vunpack_ex`](../../docs/core_catalog/bindings/document.lm2#L64748)

  **Call shape [`json_vunpack_ex`](../../docs/core_catalog/bindings/document.lm2#L64748):**

  ```lm2
  document.json\jansson\vunpack_ex(input_root input_error input_flags input_fmt input_ap)
  ```

  **C implementation:** [pack_unpack.c:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fpack_unpack.c&lang=en#line-896)

  Source: [jansson.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjansson%2Fsrc%2Fjansson.h&lang=en#line-337) · [LMX adapter: document.lm2:64735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-64735)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_2f16ad575d7351f6).

  <a id="reading-method-capi_2f16ad575d7351f6"></a>

  [Explore: How JSON represents nested data as readable text](../read.html?doc=html/reading/json.en.md&lang=en)

<a id="example-capi_49f65f3906c14e7d"></a>
#### LMX example · `jansson_version_cmp`

The application needs Jansson 2.15.1 or later. Compare the loaded version with that minimum.

```lm2
HasRequiredJansson:
    return: int
    run:
        int:
            major := 2
            minor := 15
            patch := 1
            order := document.json\jansson\jansson_version_cmp(major minor patch)
        return: order >= 0
```

Zero means an exact match. A newer version gives a positive result. Either satisfies the requirement.

[`jansson_version_cmp`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_49f65f3906c14e7d) · [Reference inputs](../../docs/core_catalog/bindings/acoustic_jansson.help.lm2#L49) · [Call check](../../docs/core_catalog/bindings/acoustic_jansson.help.lm2#L61)

**Practical examples**

- [Modify an independent JSON copy](../../docs/core_catalog/bindings/help/acoustic_jansson.md#scenario-data_jansson_deep_copy)
- [Reject duplicate keys and decode Unicode](../../docs/core_catalog/bindings/help/acoustic_jansson.md#scenario-data_jansson_strict_decode)
