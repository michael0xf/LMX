# JSON data

JSON data — the cJSON, Jansson, jsmn and netCDF libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\json`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Jansson | [Help](../../docs/core_catalog/bindings/acoustic_jansson.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L59013) | Parse, build and serialize JSON with reference-counted values. |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L60169) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| cJSON | [Help](../../docs/core_catalog/bindings/systems_cjson.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L57967) | JSON parsing and construction use an owned tree of cJSON nodes. |
| jsmn | [Help](../../docs/core_catalog/bindings/systems_jsmn.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L60135) | A small allocation-free JSON tokenizer whose tokens are offsets into the caller's original text. |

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

- [`document\json\NCJparse`](../../docs/core_catalog/bindings/document.lm2#L60280)

  Parse a string to NCjson

  **Call shape [`NCJparse`](../../docs/core_catalog/bindings/document.lm2#L60280):**

  ```lm2
  document\json\netcdf\NCJparse(input_text input_flags input_jsonp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ncjson.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L71) · [ncjson.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c9bf49a1a6b15e60).

- [`document\json\NCJparsen`](../../docs/core_catalog/bindings/document.lm2#L60443)

  Parse a counted string to NCjson

  **Call shape [`NCJparsen`](../../docs/core_catalog/bindings/document.lm2#L60443):**

  ```lm2
  document\json\netcdf\NCJparsen(input_len input_text input_flags input_jsonp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ncjson.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L74) · [ncjson.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_528ac750b599817b).

- [`document\json\Parse`](../../docs/core_catalog/bindings/document.lm2#L58186)

  Supply a block of JSON, and this returns a cJSON object you can interrogate.

  **Call shape [`cJSON_Parse`](../../docs/core_catalog/bindings/document.lm2#L58186):**

  ```lm2
  document\json\cjson\Parse(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:153](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L153) · [cJSON.h:154](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_c222152e596a3f84).

- [`document\json\ParseWithLength`](../../docs/core_catalog/bindings/document.lm2#L58474)

  **Call shape [`cJSON_ParseWithLength`](../../docs/core_catalog/bindings/document.lm2#L58474):**

  ```lm2
  document\json\cjson\ParseWithLength(input_value input_buffer_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:155](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L155)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_38d234b288ea6b0c).

- [`document\json\ParseWithLengthOpts`](../../docs/core_catalog/bindings/document.lm2#L58490)

  **Call shape [`cJSON_ParseWithLengthOpts`](../../docs/core_catalog/bindings/document.lm2#L58490):**

  ```lm2
  document\json\cjson\ParseWithLengthOpts(input_value input_buffer_length input_return_parse_end input_require_null_terminated)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:159](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_2f39b2e2b0a8865a).

- [`document\json\ParseWithOpts`](../../docs/core_catalog/bindings/document.lm2#L58462)

  If you supply a ptr in return_parse_end and parsing fails, then return_parse_end will contain a pointer to the error so will match cJSON_GetErrorPtr().

  **Call shape [`cJSON_ParseWithOpts`](../../docs/core_catalog/bindings/document.lm2#L58462):**

  ```lm2
  document\json\cjson\ParseWithOpts(input_value input_return_parse_end input_require_null_terminated)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:157](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L157) · [cJSON.h:158](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_dd90774df991f74c).

- [`document\json\jsmn_parse`](../../docs/core_catalog/bindings/document.lm2#L60152)

  Run JSON parser. It parses a JSON data string into and array of tokens, each describing a single JSON object.

  **Call shape [`jsmn_parse`](../../docs/core_catalog/bindings/document.lm2#L60152):**

  ```lm2
  document\json\jsmn\jsmn_parse(input_parser input_js input_len input_tokens input_num_tokens)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jsmn.h:94](https://github.com/zserge/jsmn/blob/fdcef3ebf886fa210d14956d3c068a653e76a24e/jsmn.h#L94) · [jsmn.h:99](https://github.com/zserge/jsmn/blob/fdcef3ebf886fa210d14956d3c068a653e76a24e/jsmn.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_jsmn.md#method-capi_b68087f984a35ebb).

- [`document\json\load_callback`](../../docs/core_catalog/bindings/document.lm2#L59183)

  **Call shape [`json_load_callback`](../../docs/core_catalog/bindings/document.lm2#L59183):**

  ```lm2
  document\json\jansson\load_callback(input_callback input_data input_flags input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:376](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_acbecc7c12490e3c).

- [`document\json\load_file`](../../docs/core_catalog/bindings/document.lm2#L59264)

  **Call shape [`json_load_file`](../../docs/core_catalog/bindings/document.lm2#L59264):**

  ```lm2
  document\json\jansson\load_file(input_path input_flags input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:374](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L374)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_36896f715ddbdb93).

- [`document\json\loadb`](../../docs/core_catalog/bindings/document.lm2#L59280)

  **Call shape [`json_loadb`](../../docs/core_catalog/bindings/document.lm2#L59280):**

  ```lm2
  document\json\jansson\loadb(input_buffer input_buflen input_flags input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:368](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L368)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_5bf3eaac1de535e5).

- [`document\json\loadf`](../../docs/core_catalog/bindings/document.lm2#L59430)

  **Call shape [`json_loadf`](../../docs/core_catalog/bindings/document.lm2#L59430):**

  ```lm2
  document\json\jansson\loadf(input_input input_flags input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:370](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L370)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_e3b35f6ca70aec5d).

- [`document\json\loadfd`](../../docs/core_catalog/bindings/document.lm2#L59416)

  **Call shape [`json_loadfd`](../../docs/core_catalog/bindings/document.lm2#L59416):**

  ```lm2
  document\json\jansson\loadfd(input_input input_flags input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:372](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L372)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_28c0cf96ce9ee470).

- [`document\json\loads`](../../docs/core_catalog/bindings/document.lm2#L59251)

  **Call shape [`json_loads`](../../docs/core_catalog/bindings/document.lm2#L59251):**

  ```lm2
  document\json\jansson\loads(input_input input_flags input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:366](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L366)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_3e2b03b8970c9712).

<a id="example-capi_b68087f984a35ebb"></a>
### Call template: `document\json\jsmn_parse`

Tokenize the seven-byte JSON object {"a":1}; expect object, key and primitive tokens.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @c.jsmn_parser: parser
        c.lmx_systems_jsmn_readonly_char_ce5e7b48c5: js
        c.lmx_systems_jsmn_readonly_size_t_eff0fa6a4c: len
        @c.jsmntok_t: tokens
        c.lmx_systems_jsmn_readonly_unsigned_int_9fd80b1acd: num_tokens
        return: int
        run:
            return: document\json\jsmn_parse(parser js len tokens num_tokens)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `parser` | A jsmn_parser freshly initialized by jsmn_init. |
| `js` | A readable buffer containing exactly the seven UTF-8 bytes of {"a":1}. |
| `len` | `7` — Input byte count, excluding any NUL terminator. |
| `tokens` | An admitted writable array of at least three jsmntok_t objects with the selected JSMN_PARENT_LINKS layout. |
| `num_tokens` | `3` — Token capacity. |

Conditions of this example:

- The parser does not allocate or copy text. Keep the original bytes and token array live while consumers interpret token start/end offsets.

The check expects the native result: `3`.

The check observes the result and output data:

| Observation | Expected |
| --- | --- |
| Read tokens[0].type from the actual parsed token array. The outer token spans the complete object. | `1` |
| Read tokens[0].start from the actual parsed token array. The outer token spans the complete object. | `0` |
| Read tokens[0].end from the actual parsed token array. The outer token spans the complete object. | `7` |
| Read tokens[1].type from the actual parsed token array. The key token points to a without the quote bytes. | `3` |
| Read tokens[1].start from the actual parsed token array. The key token points to a without the quote bytes. | `2` |
| Read tokens[1].end from the actual parsed token array. The key token points to a without the quote bytes. | `3` |
| Read tokens[2].type from the actual parsed token array. The value token points to the digit 1. | `4` |
| Read tokens[2].start from the actual parsed token array. The value token points to the digit 1. | `5` |
| Read tokens[2].end from the actual parsed token array. The value token points to the digit 1. | `6` |

[LMX example](../../docs/core_catalog/bindings/systems_jsmn.help.lm2#L77) · [LMX test](../../docs/core_catalog/bindings/systems_jsmn.help.lm2#L148)

Test execution status: `NOT_RUN`.

<a id="purpose-objects"></a>
## Objects and fields

An object maps string keys to values. In cJSON, AddItem transfers node ownership to the container, while AddItemReference adds a reference. In Jansson, _new variants take reference ownership, and lookup normally returns a borrowed reference.

### Creating and populating objects

| Arguments | Meaning and use |
| --- | --- |
| `object`, `value`, `item`, `child`, `newitem` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `name`, `key`, `string`, `key_len` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |
| `number`, `boolean`, `raw` | A scalar, source text or value array used to create JSON. In NCJ, sort denotes the JSON node kind. |

- [`document\json\cJSONUtils_SortObject`](../../docs/core_catalog/bindings/document.lm2#L58016)

  Sorts the members of the object into alphabetical order.

  **Call shape [`cJSONUtils_SortObject`](../../docs/core_catalog/bindings/document.lm2#L58016):**

  ```lm2
  document\json\cjson\cJSONUtils_SortObject(input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON_Utils.h:80](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L80) · [cJSON_Utils.h:81](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_fefb9b455083d88c).

- [`document\json\AddArrayToObject`](../../docs/core_catalog/bindings/document.lm2#L58257)

  **Call shape [`cJSON_AddArrayToObject`](../../docs/core_catalog/bindings/document.lm2#L58257):**

  ```lm2
  document\json\cjson\AddArrayToObject(input_object input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:278](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_c928ad112b484a48).

- [`document\json\AddBoolToObject`](../../docs/core_catalog/bindings/document.lm2#L58229)

  **Call shape [`cJSON_AddBoolToObject`](../../docs/core_catalog/bindings/document.lm2#L58229):**

  ```lm2
  document\json\cjson\AddBoolToObject(input_object input_name input_boolean)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:273](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L273)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_ae503c3f6aa00f53).

- [`document\json\AddFalseToObject`](../../docs/core_catalog/bindings/document.lm2#L58263)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

  **Call shape [`cJSON_AddFalseToObject`](../../docs/core_catalog/bindings/document.lm2#L58263):**

  ```lm2
  document\json\cjson\AddFalseToObject(input_object input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:272](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L272) · [test.c:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_619bfe8fef63a269).

- [`document\json\AddItemReferenceToObject`](../../docs/core_catalog/bindings/document.lm2#L58632)

  **Call shape [`cJSON_AddItemReferenceToObject`](../../docs/core_catalog/bindings/document.lm2#L58632):**

  ```lm2
  document\json\cjson\AddItemReferenceToObject(input_object input_string input_item)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:236](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L236)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_ccb9c7b509eb5562).

- [`document\json\AddItemToObject`](../../docs/core_catalog/bindings/document.lm2#L58639)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

  **Call shape [`cJSON_AddItemToObject`](../../docs/core_catalog/bindings/document.lm2#L58639):**

  ```lm2
  document\json\cjson\AddItemToObject(input_object input_string input_item)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:229](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L229) · [test.c:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_a7bba9352476a968).

- [`document\json\AddItemToObjectCS`](../../docs/core_catalog/bindings/document.lm2#L58649)

  Use this when string is definitely const (i.e. a literal, or as good as), and will definitely survive the cJSON object. WARNING: When this function was used, make sure to always check that (item->type & cJSON_StringIsConst) is zero before writing to `item->string`

  **Call shape [`cJSON_AddItemToObjectCS`](../../docs/core_catalog/bindings/document.lm2#L58649):**

  ```lm2
  document\json\cjson\AddItemToObjectCS(input_object input_string input_item)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:230](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L230) · [cJSON.h:233](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_8f0b8b8e2e420729).

- [`document\json\AddNullToObject`](../../docs/core_catalog/bindings/document.lm2#L58271)

  Helper functions for creating and adding items to an object at the same time. They return the added item or NULL on failure.

  **Call shape [`cJSON_AddNullToObject`](../../docs/core_catalog/bindings/document.lm2#L58271):**

  ```lm2
  document\json\cjson\AddNullToObject(input_object input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:268](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L268) · [cJSON.h:270](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L270)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_0b051d5f7a7d4b73).

- [`document\json\AddNumberToObject`](../../docs/core_catalog/bindings/document.lm2#L58297)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

  **Call shape [`cJSON_AddNumberToObject`](../../docs/core_catalog/bindings/document.lm2#L58297):**

  ```lm2
  document\json\cjson\AddNumberToObject(input_object input_name input_number)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:274](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L274) · [test.c:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_baa5a20a052977bd).

- [`document\json\AddObjectToObject`](../../docs/core_catalog/bindings/document.lm2#L58277)

  **Call shape [`cJSON_AddObjectToObject`](../../docs/core_catalog/bindings/document.lm2#L58277):**

  ```lm2
  document\json\cjson\AddObjectToObject(input_object input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:277](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_ad1fcafe6f903629).

- [`document\json\AddRawToObject`](../../docs/core_catalog/bindings/document.lm2#L58344)

  **Call shape [`cJSON_AddRawToObject`](../../docs/core_catalog/bindings/document.lm2#L58344):**

  ```lm2
  document\json\cjson\AddRawToObject(input_object input_name input_raw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:276](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L276)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_2b2aade8d745c3fa).

- [`document\json\AddStringToObject`](../../docs/core_catalog/bindings/document.lm2#L58357)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

  **Call shape [`cJSON_AddStringToObject`](../../docs/core_catalog/bindings/document.lm2#L58357):**

  ```lm2
  document\json\cjson\AddStringToObject(input_object input_name input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:275](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L275) · [test.c:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_123a39cfe586905a).

- [`document\json\AddTrueToObject`](../../docs/core_catalog/bindings/document.lm2#L58283)

  **Call shape [`cJSON_AddTrueToObject`](../../docs/core_catalog/bindings/document.lm2#L58283):**

  ```lm2
  document\json\cjson\AddTrueToObject(input_object input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:271](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L271)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_96b4a336b95e6828).

- [`document\json\CreateObject`](../../docs/core_catalog/bindings/document.lm2#L58785)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

  **Call shape [`cJSON_CreateObject`](../../docs/core_catalog/bindings/document.lm2#L58785):**

  ```lm2
  document\json\cjson\CreateObject()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [cJSON.h:210](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L210) · [test.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_06f026ea9c0a7001).

- [`document\json\CreateObjectReference`](../../docs/core_catalog/bindings/document.lm2#L58047)

  Create an object/array that only references it's elements so they will not be freed by cJSON_Delete

  **Call shape [`cJSON_CreateObjectReference`](../../docs/core_catalog/bindings/document.lm2#L58047):**

  ```lm2
  document\json\cjson\CreateObjectReference(input_child)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:215](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L215) · [cJSON.h:217](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_4572a5afe012f72c).

- [`document\json\DeleteItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L58600)

  **Call shape [`cJSON_DeleteItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L58600):**

  ```lm2
  document\json\cjson\DeleteItemFromObject(input_object input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:244](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L244)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_6a81a6b560582431).

- [`document\json\DetachItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L58584)

  **Call shape [`cJSON_DetachItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L58584):**

  ```lm2
  document\json\cjson\DetachItemFromObject(input_object input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:242](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_b7e2e074353e57a1).

- [`document\json\IsObject`](../../docs/core_catalog/bindings/document.lm2#L58104)

  **Call shape [`cJSON_IsObject`](../../docs/core_catalog/bindings/document.lm2#L58104):**

  ```lm2
  document\json\cjson\IsObject(input_item)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:197](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L197)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_a563c3dcd6c9d40b).

- [`document\json\ReplaceItemInObject`](../../docs/core_catalog/bindings/document.lm2#L58662)

  **Call shape [`cJSON_ReplaceItemInObject`](../../docs/core_catalog/bindings/document.lm2#L58662):**

  ```lm2
  document\json\cjson\ReplaceItemInObject(input_object input_string input_newitem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:251](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L251)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_b287c1ebacdd63b8).

- [`document\json\object`](../../docs/core_catalog/bindings/document.lm2#L59782)

  construction, destruction, reference counting

  **Call shape [`json_object`](../../docs/core_catalog/bindings/document.lm2#L59782):**

  ```lm2
  document\json\jansson\object()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [jansson.h:93](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L93) · [jansson.h:95](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_df3b87cba35b0d34).

- [`document\json\object_set`](../../docs/core_catalog/bindings/document.lm2#L59536)

  **Call shape [`json_object_set`](../../docs/core_catalog/bindings/document.lm2#L59536):**

  ```lm2
  document\json\jansson\object_set(input_object input_key input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:248](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L248)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_6926838d71aa1297).

- [`document\json\object_set_new`](../../docs/core_catalog/bindings/document.lm2#L59543)

  **Call shape [`json_object_set_new`](../../docs/core_catalog/bindings/document.lm2#L59543):**

  ```lm2
  document\json\jansson\object_set_new(input_object input_key input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:193](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L193)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_a1600c98a4ec8a45).

- [`document\json\object_set_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59550)

  **Call shape [`json_object_set_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59550):**

  ```lm2
  document\json\jansson\object_set_new_nocheck(input_object input_key input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:195](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_9fa00a26348d6396).

- [`document\json\object_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59557)

  **Call shape [`json_object_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59557):**

  ```lm2
  document\json\jansson\object_set_nocheck(input_object input_key input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:257](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L257)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_db2cdf4417e59ae4).

- [`document\json\object_setn`](../../docs/core_catalog/bindings/document.lm2#L59607)

  **Call shape [`json_object_setn`](../../docs/core_catalog/bindings/document.lm2#L59607):**

  ```lm2
  document\json\jansson\object_setn(input_object input_key input_key_len input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:252](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L252)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_604d5b2e90993f06).

- [`document\json\object_setn_new`](../../docs/core_catalog/bindings/document.lm2#L59615)

  **Call shape [`json_object_setn_new`](../../docs/core_catalog/bindings/document.lm2#L59615):**

  ```lm2
  document\json\jansson\object_setn_new(input_object input_key input_key_len input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:194](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L194)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_0832371603b01bc9).

- [`document\json\object_setn_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59623)

  **Call shape [`json_object_setn_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59623):**

  ```lm2
  document\json\jansson\object_setn_new_nocheck(input_object input_key input_key_len input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:196](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L196)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_7a445da625e4a061).

- [`document\json\object_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59631)

  **Call shape [`json_object_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59631):**

  ```lm2
  document\json\jansson\object_setn_nocheck(input_object input_key input_key_len input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:262](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_ed03800cc7758b22).

- [`document\json\object_update`](../../docs/core_catalog/bindings/document.lm2#L59888)

  **Call shape [`json_object_update`](../../docs/core_catalog/bindings/document.lm2#L59888):**

  ```lm2
  document\json\jansson\object_update(input_object input_other)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:201](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L201)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_8cf319e82df3b81f).

- [`document\json\object_update_existing`](../../docs/core_catalog/bindings/document.lm2#L59894)

  **Call shape [`json_object_update_existing`](../../docs/core_catalog/bindings/document.lm2#L59894):**

  ```lm2
  document\json\jansson\object_update_existing(input_object input_other)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:202](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L202)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_96450ad155847e8d).

- [`document\json\object_update_existing_new`](../../docs/core_catalog/bindings/document.lm2#L59900)

  **Call shape [`json_object_update_existing_new`](../../docs/core_catalog/bindings/document.lm2#L59900):**

  ```lm2
  document\json\jansson\object_update_existing_new(input_object input_other)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:277](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_d53ae2f80899f516).

- [`document\json\object_update_missing`](../../docs/core_catalog/bindings/document.lm2#L59906)

  **Call shape [`json_object_update_missing`](../../docs/core_catalog/bindings/document.lm2#L59906):**

  ```lm2
  document\json\jansson\object_update_missing(input_object input_other)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:203](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_12b42e93aae5309c).

- [`document\json\object_update_missing_new`](../../docs/core_catalog/bindings/document.lm2#L59912)

  **Call shape [`json_object_update_missing_new`](../../docs/core_catalog/bindings/document.lm2#L59912):**

  ```lm2
  document\json\jansson\object_update_missing_new(input_object input_other)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:283](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_f9b786af0ae451a1).

- [`document\json\object_update_new`](../../docs/core_catalog/bindings/document.lm2#L59918)

  **Call shape [`json_object_update_new`](../../docs/core_catalog/bindings/document.lm2#L59918):**

  ```lm2
  document\json\jansson\object_update_new(input_object input_other)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:271](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L271)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_246acb6a7ed3e814).

- [`document\json\object_update_recursive`](../../docs/core_catalog/bindings/document.lm2#L59924)

  **Call shape [`json_object_update_recursive`](../../docs/core_catalog/bindings/document.lm2#L59924):**

  ```lm2
  document\json\jansson\object_update_recursive(input_object input_other)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:204](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L204)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_8668468f258e04fe).

### Finding and iterating fields

| Arguments | Meaning and use |
| --- | --- |
| `object`, `value` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `iter`, `key`, `string`, `key_len` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |

- [`document\json\GetObjectItem`](../../docs/core_catalog/bindings/document.lm2#L58440)

  Get item "string" from object. Case insensitive.

  **Call shape [`cJSON_GetObjectItem`](../../docs/core_catalog/bindings/document.lm2#L58440):**

  ```lm2
  document\json\cjson\GetObjectItem(input_object input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:177](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L177) · [cJSON.h:178](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L178)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_4fc6f4796a64735d).

- [`document\json\GetObjectItemCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58446)

  **Call shape [`cJSON_GetObjectItemCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58446):**

  ```lm2
  document\json\cjson\GetObjectItemCaseSensitive(input_object input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:179](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L179)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_d0b754680b26cd14).

- [`document\json\HasObjectItem`](../../docs/core_catalog/bindings/document.lm2#L58382)

  **Call shape [`cJSON_HasObjectItem`](../../docs/core_catalog/bindings/document.lm2#L58382):**

  ```lm2
  document\json\cjson\HasObjectItem(input_object input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:180](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L180)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_0c8915191b68c279).

- [`document\json\object_get`](../../docs/core_catalog/bindings/document.lm2#L59308)

  **Call shape [`json_object_get`](../../docs/core_catalog/bindings/document.lm2#L59308):**

  ```lm2
  document\json\jansson\object_get(input_object input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:189](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L189)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_afffdcd3a11c9e43).

- [`document\json\object_getn`](../../docs/core_catalog/bindings/document.lm2#L59335)

  **Call shape [`json_object_getn`](../../docs/core_catalog/bindings/document.lm2#L59335):**

  ```lm2
  document\json\jansson\object_getn(input_object input_key input_key_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:191](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L191)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_1642e37251124437).

- [`document\json\object_iter`](../../docs/core_catalog/bindings/document.lm2#L59942)

  **Call shape [`json_object_iter`](../../docs/core_catalog/bindings/document.lm2#L59942):**

  ```lm2
  document\json\jansson\object_iter(input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:205](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_e72b38bd02231c31).

- [`document\json\object_iter_at`](../../docs/core_catalog/bindings/document.lm2#L59505)

  **Call shape [`json_object_iter_at`](../../docs/core_catalog/bindings/document.lm2#L59505):**

  ```lm2
  document\json\jansson\object_iter_at(input_object input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:206](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L206)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_a9f9ed56186d5497).

- [`document\json\object_iter_key`](../../docs/core_catalog/bindings/document.lm2#L59798)

  **Call shape [`json_object_iter_key`](../../docs/core_catalog/bindings/document.lm2#L59798):**

  ```lm2
  document\json\jansson\object_iter_key(input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:209](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L209)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_16bd40e6dde5530b).

- [`document\json\object_iter_key_len`](../../docs/core_catalog/bindings/document.lm2#L59816)

  **Call shape [`json_object_iter_key_len`](../../docs/core_catalog/bindings/document.lm2#L59816):**

  ```lm2
  document\json\jansson\object_iter_key_len(input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:210](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_194636187f291866).

- [`document\json\object_iter_next`](../../docs/core_catalog/bindings/document.lm2#L59655)

  **Call shape [`json_object_iter_next`](../../docs/core_catalog/bindings/document.lm2#L59655):**

  ```lm2
  document\json\jansson\object_iter_next(input_object input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:208](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_b18e5190b4f150a7).

- [`document\json\object_iter_set`](../../docs/core_catalog/bindings/document.lm2#L59669)

  **Call shape [`json_object_iter_set`](../../docs/core_catalog/bindings/document.lm2#L59669):**

  ```lm2
  document\json\jansson\object_iter_set(input_object input_iter input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:267](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_bc4ba060d23de549).

- [`document\json\object_iter_set_new`](../../docs/core_catalog/bindings/document.lm2#L59676)

  **Call shape [`json_object_iter_set_new`](../../docs/core_catalog/bindings/document.lm2#L59676):**

  ```lm2
  document\json\jansson\object_iter_set_new(input_object input_iter input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:212](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L212)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_1ad545e32d6ba13e).

- [`document\json\object_iter_value`](../../docs/core_catalog/bindings/document.lm2#L59807)

  **Call shape [`json_object_iter_value`](../../docs/core_catalog/bindings/document.lm2#L59807):**

  ```lm2
  document\json\jansson\object_iter_value(input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:211](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_a0e6b0b13694788d).

- [`document\json\object_key_to_iter`](../../docs/core_catalog/bindings/document.lm2#L59032)

  **Call shape [`json_object_key_to_iter`](../../docs/core_catalog/bindings/document.lm2#L59032):**

  ```lm2
  document\json\jansson\object_key_to_iter(input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:207](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L207)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_df16e3d0369d958f).

- [`document\json\object_size`](../../docs/core_catalog/bindings/document.lm2#L59094)

  **Call shape [`json_object_size`](../../docs/core_catalog/bindings/document.lm2#L59094):**

  ```lm2
  document\json\jansson\object_size(input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:188](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L188)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_7a1ab211076e92c9).

### Updating, detaching and deleting

| Arguments | Meaning and use |
| --- | --- |
| `object`, `newitem`, `target` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `string`, `key`, `key_len` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |

- [`document\json\cJSONUtils_FindPointerFromObjectTo`](../../docs/core_catalog/bindings/document.lm2#L58150)

  Given a root object and a target object, construct a pointer from one to the other.

  **Call shape [`cJSONUtils_FindPointerFromObjectTo`](../../docs/core_catalog/bindings/document.lm2#L58150):**

  ```lm2
  document\json\cjson\cJSONUtils_FindPointerFromObjectTo(input_object input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON_Utils.h:77](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L77) · [cJSON_Utils.h:78](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_49935e5612b8f5ae).

- [`document\json\cJSONUtils_SortObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58021)

  **Call shape [`cJSONUtils_SortObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58021):**

  ```lm2
  document\json\cjson\cJSONUtils_SortObjectCaseSensitive(input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON_Utils.h:82](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_9981830564d954f0).

- [`document\json\DeleteItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58606)

  **Call shape [`cJSON_DeleteItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58606):**

  ```lm2
  document\json\cjson\DeleteItemFromObjectCaseSensitive(input_object input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:245](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L245)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_0f9e66223f1bfa29).

- [`document\json\DetachItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58590)

  **Call shape [`cJSON_DetachItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58590):**

  ```lm2
  document\json\cjson\DetachItemFromObjectCaseSensitive(input_object input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:243](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_a7e695f9f8d08be0).

- [`document\json\ReplaceItemInObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58669)

  **Call shape [`cJSON_ReplaceItemInObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58669):**

  ```lm2
  document\json\cjson\ReplaceItemInObjectCaseSensitive(input_object input_string input_newitem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:252](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L252)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_91544beecd21763f).

- [`document\json\object_clear`](../../docs/core_catalog/bindings/document.lm2#L59933)

  **Call shape [`json_object_clear`](../../docs/core_catalog/bindings/document.lm2#L59933):**

  ```lm2
  document\json\jansson\object_clear(input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:200](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L200)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_200ba5602528a847).

- [`document\json\object_del`](../../docs/core_catalog/bindings/document.lm2#L59494)

  **Call shape [`json_object_del`](../../docs/core_catalog/bindings/document.lm2#L59494):**

  ```lm2
  document\json\jansson\object_del(input_object input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:198](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_4da1123788a4be94).

- [`document\json\object_deln`](../../docs/core_catalog/bindings/document.lm2#L59571)

  **Call shape [`json_object_deln`](../../docs/core_catalog/bindings/document.lm2#L59571):**

  ```lm2
  document\json\jansson\object_deln(input_object input_key input_key_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:199](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_d9b3ba101d370768).

- [`document\json\object_seed`](../../docs/core_catalog/bindings/document.lm2#L59971)

  getters, setters, manipulation

  **Call shape [`json_object_seed`](../../docs/core_catalog/bindings/document.lm2#L59971):**

  ```lm2
  document\json\jansson\object_seed(input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hashtable_seed.c:266](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/hashtable_seed.c#L266) · [jansson.h:185](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_907532dff4e6022c).

<a id="purpose-arrays"></a>
## Arrays and elements

An array stores ordered values. An index selects an element and size counts elements; insertion, replacement, detachment and deletion differ in how node ownership is handled.

| Arguments | Meaning and use |
| --- | --- |
| `array`, `value`, `item`, `parent`, `newitem`, `child`, `replacement` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `index`, `which`, `count`, `ind` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |
| `numbers`, `strings` | A scalar, source text or value array used to create JSON. In NCJ, sort denotes the JSON node kind. |

- [`document\json\cJSONUtils_AddPatchToArray`](../../docs/core_catalog/bindings/document.lm2#L58245)

  Utility for generating patch array entries.

  **Call shape [`cJSONUtils_AddPatchToArray`](../../docs/core_catalog/bindings/document.lm2#L58245):**

  ```lm2
  document\json\cjson\cJSONUtils_AddPatchToArray(input_array input_operation input_path input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON_Utils.h:41](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L41) · [cJSON_Utils.h:42](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_a07c7d30624aa936).

- [`document\json\AddItemReferenceToArray`](../../docs/core_catalog/bindings/document.lm2#L58813)

  Append reference to item to the specified array/object. Use this when you want to add an existing cJSON to a new cJSON, but don't want to corrupt your existing cJSON.

  **Call shape [`cJSON_AddItemReferenceToArray`](../../docs/core_catalog/bindings/document.lm2#L58813):**

  ```lm2
  document\json\cjson\AddItemReferenceToArray(input_array input_item)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:234](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L234) · [cJSON.h:235](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_b4e1b120b313bb47).

- [`document\json\AddItemToArray`](../../docs/core_catalog/bindings/document.lm2#L58820)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

  **Call shape [`cJSON_AddItemToArray`](../../docs/core_catalog/bindings/document.lm2#L58820):**

  ```lm2
  document\json\cjson\AddItemToArray(input_array input_item)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:227](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L227) · [cJSON.h:228](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L228)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_ef79228db58cf768).

- [`document\json\CreateArray`](../../docs/core_catalog/bindings/document.lm2#L58769)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

  **Call shape [`cJSON_CreateArray`](../../docs/core_catalog/bindings/document.lm2#L58769):**

  ```lm2
  document\json\cjson\CreateArray()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [cJSON.h:209](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L209) · [test.c:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L194)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_ddc3525e2fb4c934).

- [`document\json\CreateArrayReference`](../../docs/core_catalog/bindings/document.lm2#L58041)

  **Call shape [`cJSON_CreateArrayReference`](../../docs/core_catalog/bindings/document.lm2#L58041):**

  ```lm2
  document\json\cjson\CreateArrayReference(input_child)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:218](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L218)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_12d7a6c318ff6b47).

- [`document\json\CreateDoubleArray`](../../docs/core_catalog/bindings/document.lm2#L58514)

  **Call shape [`cJSON_CreateDoubleArray`](../../docs/core_catalog/bindings/document.lm2#L58514):**

  ```lm2
  document\json\cjson\CreateDoubleArray(input_numbers input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:224](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L224)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_6de62591e40aaef6).

- [`document\json\CreateFloatArray`](../../docs/core_catalog/bindings/document.lm2#L58526)

  **Call shape [`cJSON_CreateFloatArray`](../../docs/core_catalog/bindings/document.lm2#L58526):**

  ```lm2
  document\json\cjson\CreateFloatArray(input_numbers input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:223](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_73a73a8a11767810).

- [`document\json\CreateIntArray`](../../docs/core_catalog/bindings/document.lm2#L58540)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

  **Call shape [`cJSON_CreateIntArray`](../../docs/core_catalog/bindings/document.lm2#L58540):**

  ```lm2
  document\json\cjson\CreateIntArray(input_numbers input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:220](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L220) · [cJSON.h:222](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L222)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_d868d9881e6c8bea).

- [`document\json\CreateStringArray`](../../docs/core_catalog/bindings/document.lm2#L58502)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

  **Call shape [`cJSON_CreateStringArray`](../../docs/core_catalog/bindings/document.lm2#L58502):**

  ```lm2
  document\json\cjson\CreateStringArray(input_strings input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:225](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L225) · [test.c:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_6a4825ad69241e2d).

- [`document\json\DeleteItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L58704)

  **Call shape [`cJSON_DeleteItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L58704):**

  ```lm2
  document\json\cjson\DeleteItemFromArray(input_array input_which)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:241](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_5516e9f341108c34).

- [`document\json\DetachItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L58694)

  **Call shape [`cJSON_DetachItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L58694):**

  ```lm2
  document\json\cjson\DetachItemFromArray(input_array input_which)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:240](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L240)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_96fd59068a047c58).

- [`document\json\DetachItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L58553)

  Remove/Detach items from Arrays/Objects.

  **Call shape [`cJSON_DetachItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L58553):**

  ```lm2
  document\json\cjson\DetachItemViaPointer(input_parent input_item)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:238](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L238) · [cJSON.h:239](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L239)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_c0efa9342246610d).

- [`document\json\GetArrayItem`](../../docs/core_catalog/bindings/document.lm2#L58395)

  Retrieve item number "index" from array "array". Returns NULL if unsuccessful.

  **Call shape [`cJSON_GetArrayItem`](../../docs/core_catalog/bindings/document.lm2#L58395):**

  ```lm2
  document\json\cjson\GetArrayItem(input_array input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:175](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L175) · [cJSON.h:176](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_7ab11c51415909db).

- [`document\json\GetArraySize`](../../docs/core_catalog/bindings/document.lm2#L58032)

  Returns the number of items in an array (or object).

  **Call shape [`cJSON_GetArraySize`](../../docs/core_catalog/bindings/document.lm2#L58032):**

  ```lm2
  document\json\cjson\GetArraySize(input_array)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:173](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L173) · [cJSON.h:174](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_7996a557560719f4).

- [`document\json\InsertItemInArray`](../../docs/core_catalog/bindings/document.lm2#L58719)

  Update array items.

  **Call shape [`cJSON_InsertItemInArray`](../../docs/core_catalog/bindings/document.lm2#L58719):**

  ```lm2
  document\json\cjson\InsertItemInArray(input_array input_which input_newitem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:247](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L247) · [cJSON.h:248](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L248)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_0f91941d3da3dfc9).

- [`document\json\IsArray`](../../docs/core_catalog/bindings/document.lm2#L58073)

  **Call shape [`cJSON_IsArray`](../../docs/core_catalog/bindings/document.lm2#L58073):**

  ```lm2
  document\json\cjson\IsArray(input_item)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:196](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L196)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_40f72071b318024b).

- [`document\json\ReplaceItemInArray`](../../docs/core_catalog/bindings/document.lm2#L58726)

  **Call shape [`cJSON_ReplaceItemInArray`](../../docs/core_catalog/bindings/document.lm2#L58726):**

  ```lm2
  document\json\cjson\ReplaceItemInArray(input_array input_which input_newitem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:250](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L250)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_e8fcbd1498ab55f2).

- [`document\json\ReplaceItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L58330)

  **Call shape [`cJSON_ReplaceItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L58330):**

  ```lm2
  document\json\cjson\ReplaceItemViaPointer(input_parent input_item input_replacement)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:249](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L249)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_e6ef052750e8a8e5).

- [`document\json\array`](../../docs/core_catalog/bindings/document.lm2#L59766)

  array **

  **Call shape [`json_array`](../../docs/core_catalog/bindings/document.lm2#L59766):**

  ```lm2
  document\json\jansson\array()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [value.c:431](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L431) · [jansson.h:96](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_93fa6a62ecd0e15c).

- [`document\json\array_append`](../../docs/core_catalog/bindings/document.lm2#L59848)

  **Call shape [`json_array_append`](../../docs/core_catalog/bindings/document.lm2#L59848):**

  ```lm2
  document\json\jansson\array_append(input_array input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:303](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L303)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_869cd83e6124370b).

- [`document\json\array_append_new`](../../docs/core_catalog/bindings/document.lm2#L59854)

  **Call shape [`json_array_append_new`](../../docs/core_catalog/bindings/document.lm2#L59854):**

  ```lm2
  document\json\jansson\array_append_new(input_array input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:293](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L293)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_dcde2798940ca59e).

- [`document\json\array_clear`](../../docs/core_catalog/bindings/document.lm2#L59837)

  **Call shape [`json_array_clear`](../../docs/core_catalog/bindings/document.lm2#L59837):**

  ```lm2
  document\json\jansson\array_clear(input_array)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:296](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L296)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_aaee72289201d4b0).

- [`document\json\array_extend`](../../docs/core_catalog/bindings/document.lm2#L59828)

  **Call shape [`json_array_extend`](../../docs/core_catalog/bindings/document.lm2#L59828):**

  ```lm2
  document\json\jansson\array_extend(input_array input_other)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:297](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L297)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_3929a38ea37369b5).

- [`document\json\array_get`](../../docs/core_catalog/bindings/document.lm2#L59391)

  **Call shape [`json_array_get`](../../docs/core_catalog/bindings/document.lm2#L59391):**

  ```lm2
  document\json\jansson\array_get(input_array input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:290](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_0fdd7fd9f7c002e2).

- [`document\json\array_insert`](../../docs/core_catalog/bindings/document.lm2#L59720)

  **Call shape [`json_array_insert`](../../docs/core_catalog/bindings/document.lm2#L59720):**

  ```lm2
  document\json\jansson\array_insert(input_array input_ind input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:307](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L307)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_e746b9dd76031947).

- [`document\json\array_insert_new`](../../docs/core_catalog/bindings/document.lm2#L59740)

  **Call shape [`json_array_insert_new`](../../docs/core_catalog/bindings/document.lm2#L59740):**

  ```lm2
  document\json\jansson\array_insert_new(input_array input_index input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:294](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L294)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_91fadc09aa8bb619).

- [`document\json\array_remove`](../../docs/core_catalog/bindings/document.lm2#L59706)

  **Call shape [`json_array_remove`](../../docs/core_catalog/bindings/document.lm2#L59706):**

  ```lm2
  document\json\jansson\array_remove(input_array input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:295](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L295)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_d40ab37dd578ba11).

- [`document\json\array_set`](../../docs/core_catalog/bindings/document.lm2#L59727)

  **Call shape [`json_array_set`](../../docs/core_catalog/bindings/document.lm2#L59727):**

  ```lm2
  document\json\jansson\array_set(input_array input_ind input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:299](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L299)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_eb6cf46792a72f6e).

- [`document\json\array_set_new`](../../docs/core_catalog/bindings/document.lm2#L59747)

  **Call shape [`json_array_set_new`](../../docs/core_catalog/bindings/document.lm2#L59747):**

  ```lm2
  document\json\jansson\array_set_new(input_array input_index input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:292](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L292)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_013046d98d4bfcf6).

- [`document\json\array_size`](../../docs/core_catalog/bindings/document.lm2#L59066)

  **Call shape [`json_array_size`](../../docs/core_catalog/bindings/document.lm2#L59066):**

  ```lm2
  document\json\jansson\array_size(input_array)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:289](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L289)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_304891d655ed20f0).

<a id="example-capi_7996a557560719f4"></a>
### Call template: `document\json\GetArraySize`

Parse [1,2,3] and count the three child items.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        c.lmx_systems_cjson_readonly_cJSON_8d0cc1e28d: array
        return: int
        run:
            return: document\json\GetArraySize(array)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `array` | A nonnull cJSON array returned by a successful parse of the complete JSON text [1,2,3]. |

Conditions of this example:

- The fixture checks parsing and the array kind before calling the accessor.
- The root owns its array children. Delete the root once with cJSON_Delete after the accessor returns; do not independently delete owned children.

The check expects the native result: `3`.

[LMX example](../../docs/core_catalog/bindings/systems_cjson.help.lm2#L51) · [LMX test](../../docs/core_catalog/bindings/systems_cjson.help.lm2#L64)

Test execution status: `NOT_RUN`.

<a id="purpose-values"></a>
## Values and types

JSON distinguishes numbers, strings, booleans and null. Check the type before reading; string length describes its data rather than the quoted JSON representation.

| Arguments | Meaning and use |
| --- | --- |
| `value`, `item`, `object`, `json` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `string`, `key` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |
| `len`, `sort`, `integer`, `real`, `number`, `boolean`, `valuestring` | A scalar, source text or value array used to create JSON. In NCJ, sort denotes the JSON node kind. |

- [`document\json\NCJaddstring`](../../docs/core_catalog/bindings/document.lm2#L60412)

  Append an atomic value to an array or dict object.

  **Call shape [`NCJaddstring`](../../docs/core_catalog/bindings/document.lm2#L60412):**

  ```lm2
  document\json\netcdf\NCJaddstring(input_json input_sort input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ncjson.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L98) · [ncjson.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e35390824b54e6ef).

- [`document\json\NCJappendstring`](../../docs/core_catalog/bindings/document.lm2#L60426)

  Append string value to an array or dict object.

  **Call shape [`NCJappendstring`](../../docs/core_catalog/bindings/document.lm2#L60426):**

  ```lm2
  document\json\netcdf\NCJappendstring(input_object input_sort input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ncjson.c:1069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L1069) · [ncjson.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7068552461a41a37).

- [`document\json\NCJinsertstring`](../../docs/core_catalog/bindings/document.lm2#L60368)

  Insert key-value pair into a dict object. key and value will be copied

  **Call shape [`NCJinsertstring`](../../docs/core_catalog/bindings/document.lm2#L60368):**

  ```lm2
  document\json\netcdf\NCJinsertstring(input_object input_key input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ncjson.c:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L1014) · [ncjson.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9e6b722a66fac293).

- [`document\json\NCJnewstring`](../../docs/core_catalog/bindings/document.lm2#L60295)

  Create new json object with given string content

  **Call shape [`NCJnewstring`](../../docs/core_catalog/bindings/document.lm2#L60295):**

  ```lm2
  document\json\netcdf\NCJnewstring(input_sort input_value input_jsonp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ncjson.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L83) · [ncjson.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4839f8bbb92435c6).

- [`document\json\NCJnewstringn`](../../docs/core_catalog/bindings/document.lm2#L60325)

  Create new json object with given counted string content

  **Call shape [`NCJnewstringn`](../../docs/core_catalog/bindings/document.lm2#L60325):**

  ```lm2
  document\json\netcdf\NCJnewstringn(input_sort input_len input_value input_jsonp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ncjson.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L86) · [ncjson.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7f3f63a2957bff6d).

- [`document\json\CreateBool`](../../docs/core_catalog/bindings/document.lm2#L57975)

  **Call shape [`cJSON_CreateBool`](../../docs/core_catalog/bindings/document.lm2#L57975):**

  ```lm2
  document\json\cjson\CreateBool(input_boolean)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:204](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L204)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_0ec1f23e77ce61c8).

- [`document\json\CreateFalse`](../../docs/core_catalog/bindings/document.lm2#L58774)

  **Call shape [`cJSON_CreateFalse`](../../docs/core_catalog/bindings/document.lm2#L58774):**

  ```lm2
  document\json\cjson\CreateFalse()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [cJSON.h:203](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_8d882cbd2e36b344).

- [`document\json\CreateNull`](../../docs/core_catalog/bindings/document.lm2#L58780)

  These calls create a cJSON item of the appropriate type.

  **Call shape [`cJSON_CreateNull`](../../docs/core_catalog/bindings/document.lm2#L58780):**

  ```lm2
  document\json\cjson\CreateNull()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [cJSON.h:200](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L200) · [cJSON.h:201](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L201)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_55eb6cb3082f6b16).

- [`document\json\CreateNumber`](../../docs/core_catalog/bindings/document.lm2#L58196)

  **Call shape [`cJSON_CreateNumber`](../../docs/core_catalog/bindings/document.lm2#L58196):**

  ```lm2
  document\json\cjson\CreateNumber(input_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:205](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_72fec9bea70cfa89).

- [`document\json\CreateString`](../../docs/core_catalog/bindings/document.lm2#L58170)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

  **Call shape [`cJSON_CreateString`](../../docs/core_catalog/bindings/document.lm2#L58170):**

  ```lm2
  document\json\cjson\CreateString(input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:206](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L206) · [test.c:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/cjson/test.c#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_0896bc4d15671f96).

- [`document\json\CreateStringReference`](../../docs/core_catalog/bindings/document.lm2#L58176)

  Create a string where valuestring references a string so it will not be freed by cJSON_Delete

  **Call shape [`cJSON_CreateStringReference`](../../docs/core_catalog/bindings/document.lm2#L58176):**

  ```lm2
  document\json\cjson\CreateStringReference(input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:212](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L212) · [cJSON.h:214](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_572f2d4478e81705).

- [`document\json\CreateTrue`](../../docs/core_catalog/bindings/document.lm2#L58790)

  **Call shape [`cJSON_CreateTrue`](../../docs/core_catalog/bindings/document.lm2#L58790):**

  ```lm2
  document\json\cjson\CreateTrue()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [cJSON.h:202](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L202)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_c22f956b8c477581).

- [`document\json\GetNumberValue`](../../docs/core_catalog/bindings/document.lm2#L58128)

  **Call shape [`cJSON_GetNumberValue`](../../docs/core_catalog/bindings/document.lm2#L58128):**

  ```lm2
  document\json\cjson\GetNumberValue(input_item)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:186](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L186)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_298964f847a81abd).

- [`document\json\GetStringValue`](../../docs/core_catalog/bindings/document.lm2#L58138)

  Check item type and return its value

  **Call shape [`cJSON_GetStringValue`](../../docs/core_catalog/bindings/document.lm2#L58138):**

  ```lm2
  document\json\cjson\GetStringValue(input_item)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:184](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L184) · [cJSON.h:185](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_262fa54ff6113e0d).

- [`document\json\IsBool`](../../docs/core_catalog/bindings/document.lm2#L58078)

  **Call shape [`cJSON_IsBool`](../../docs/core_catalog/bindings/document.lm2#L58078):**

  ```lm2
  document\json\cjson\IsBool(input_item)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:192](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_6a0ddea37a20d74e).

- [`document\json\IsFalse`](../../docs/core_catalog/bindings/document.lm2#L58083)

  **Call shape [`cJSON_IsFalse`](../../docs/core_catalog/bindings/document.lm2#L58083):**

  ```lm2
  document\json\cjson\IsFalse(input_item)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:190](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L190)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_c571cb2e33aa3ded).

- [`document\json\IsInvalid`](../../docs/core_catalog/bindings/document.lm2#L58089)

  These functions check the type of an item

  **Call shape [`cJSON_IsInvalid`](../../docs/core_catalog/bindings/document.lm2#L58089):**

  ```lm2
  document\json\cjson\IsInvalid(input_item)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:188](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L188) · [cJSON.h:189](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L189)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_f6edb7b8f71c3b58).

- [`document\json\IsNull`](../../docs/core_catalog/bindings/document.lm2#L58094)

  **Call shape [`cJSON_IsNull`](../../docs/core_catalog/bindings/document.lm2#L58094):**

  ```lm2
  document\json\cjson\IsNull(input_item)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:193](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L193)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_947bbfc53ed53b1c).

- [`document\json\IsNumber`](../../docs/core_catalog/bindings/document.lm2#L58099)

  **Call shape [`cJSON_IsNumber`](../../docs/core_catalog/bindings/document.lm2#L58099):**

  ```lm2
  document\json\cjson\IsNumber(input_item)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:194](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L194)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_b9de74b4c3d2ce70).

- [`document\json\IsRaw`](../../docs/core_catalog/bindings/document.lm2#L58109)

  **Call shape [`cJSON_IsRaw`](../../docs/core_catalog/bindings/document.lm2#L58109):**

  ```lm2
  document\json\cjson\IsRaw(input_item)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:198](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_3c12740fda6d7661).

- [`document\json\IsString`](../../docs/core_catalog/bindings/document.lm2#L58114)

  **Call shape [`cJSON_IsString`](../../docs/core_catalog/bindings/document.lm2#L58114):**

  ```lm2
  document\json\cjson\IsString(input_item)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:195](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_cfea6d78c22a84c5).

- [`document\json\IsTrue`](../../docs/core_catalog/bindings/document.lm2#L58119)

  **Call shape [`cJSON_IsTrue`](../../docs/core_catalog/bindings/document.lm2#L58119):**

  ```lm2
  document\json\cjson\IsTrue(input_item)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:191](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L191)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_451fad2f91a06a8f).

- [`document\json\SetNumberHelper`](../../docs/core_catalog/bindings/document.lm2#L58682)

  helper for the cJSON_SetNumberValue macro

  **Call shape [`cJSON_SetNumberHelper`](../../docs/core_catalog/bindings/document.lm2#L58682):**

  ```lm2
  document\json\cjson\SetNumberHelper(input_object input_number)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:282](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L282) · [cJSON.h:283](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_64fd9ff7160b37f2).

- [`document\json\SetValuestring`](../../docs/core_catalog/bindings/document.lm2#L58618)

  Change the valuestring of a cJSON_String object, only takes effect when type of object is cJSON_String

  **Call shape [`cJSON_SetValuestring`](../../docs/core_catalog/bindings/document.lm2#L58618):**

  ```lm2
  document\json\cjson\SetValuestring(input_object input_valuestring)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:285](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L285) · [cJSON.h:286](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L286)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_e0fcbbfe16a474bd).

- [`document\json\false`](../../docs/core_catalog/bindings/document.lm2#L59771)

  **Call shape [`json_false`](../../docs/core_catalog/bindings/document.lm2#L59771):**

  ```lm2
  document\json\jansson\false()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [jansson.h:104](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_e8a81c1c0eb2c33b).

- [`document\json\integer`](../../docs/core_catalog/bindings/document.lm2#L59022)

  integer **

  **Call shape [`json_integer`](../../docs/core_catalog/bindings/document.lm2#L59022):**

  ```lm2
  document\json\jansson\integer(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [value.c:882](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L882) · [jansson.h:101](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_a7cffc64e44397ab).

- [`document\json\integer_set`](../../docs/core_catalog/bindings/document.lm2#L59482)

  **Call shape [`json_integer_set`](../../docs/core_catalog/bindings/document.lm2#L59482):**

  ```lm2
  document\json\jansson\integer_set(input_integer input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:321](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L321)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_3f0516e89a24bbe6).

- [`document\json\integer_value`](../../docs/core_catalog/bindings/document.lm2#L59075)

  **Call shape [`json_integer_value`](../../docs/core_catalog/bindings/document.lm2#L59075):**

  ```lm2
  document\json\jansson\integer_value(input_integer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:313](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L313)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_a25c15bc972eb10a).

- [`document\json\null`](../../docs/core_catalog/bindings/document.lm2#L59776)

  **Call shape [`json_null`](../../docs/core_catalog/bindings/document.lm2#L59776):**

  ```lm2
  document\json\jansson\null()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [jansson.h:106](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_d45d771b27ee3a11).

- [`document\json\number_value`](../../docs/core_catalog/bindings/document.lm2#L59085)

  number **

  **Call shape [`json_number_value`](../../docs/core_catalog/bindings/document.lm2#L59085):**

  ```lm2
  document\json\jansson\number_value(input_json)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [value.c:963](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L963) · [jansson.h:315](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L315)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_d3554a9c0c990f82).

- [`document\json\real`](../../docs/core_catalog/bindings/document.lm2#L59153)

  real **

  **Call shape [`json_real`](../../docs/core_catalog/bindings/document.lm2#L59153):**

  ```lm2
  document\json\jansson\real(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [value.c:920](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L920) · [jansson.h:102](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_e4e86c2173006d3f).

- [`document\json\real_set`](../../docs/core_catalog/bindings/document.lm2#L59643)

  **Call shape [`json_real_set`](../../docs/core_catalog/bindings/document.lm2#L59643):**

  ```lm2
  document\json\jansson\real_set(input_real input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:322](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L322)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_9c55e11a69a4709e).

- [`document\json\real_value`](../../docs/core_catalog/bindings/document.lm2#L59103)

  **Call shape [`json_real_value`](../../docs/core_catalog/bindings/document.lm2#L59103):**

  ```lm2
  document\json\jansson\real_value(input_real)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:314](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L314)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_ddeb70d6e46238df).

- [`document\json\string`](../../docs/core_catalog/bindings/document.lm2#L59041)

  **Call shape [`json_string`](../../docs/core_catalog/bindings/document.lm2#L59041):**

  ```lm2
  document\json\jansson\string(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:97](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_a7e78d2668b00673).

- [`document\json\string_length`](../../docs/core_catalog/bindings/document.lm2#L59121)

  **Call shape [`json_string_length`](../../docs/core_catalog/bindings/document.lm2#L59121):**

  ```lm2
  document\json\jansson\string_length(input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:312](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L312)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_096d9072c0f40e04).

- [`document\json\string_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59046)

  **Call shape [`json_string_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59046):**

  ```lm2
  document\json\jansson\string_nocheck(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:99](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_8731e3f85109456f).

- [`document\json\string_set`](../../docs/core_catalog/bindings/document.lm2#L59516)

  **Call shape [`json_string_set`](../../docs/core_catalog/bindings/document.lm2#L59516):**

  ```lm2
  document\json\jansson\string_set(input_string input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:317](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L317)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_674aba17385188a5).

- [`document\json\string_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59522)

  **Call shape [`json_string_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59522):**

  ```lm2
  document\json\jansson\string_set_nocheck(input_string input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:319](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L319)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_e93ebcd9c60f22c9).

- [`document\json\string_setn`](../../docs/core_catalog/bindings/document.lm2#L59584)

  **Call shape [`json_string_setn`](../../docs/core_catalog/bindings/document.lm2#L59584):**

  ```lm2
  document\json\jansson\string_setn(input_string input_value input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:318](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L318)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_dfce0d50b6d9b57d).

- [`document\json\string_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59591)

  **Call shape [`json_string_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59591):**

  ```lm2
  document\json\jansson\string_setn_nocheck(input_string input_value input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:320](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L320)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_8d5ae43ddf530b53).

- [`document\json\string_value`](../../docs/core_catalog/bindings/document.lm2#L59112)

  **Call shape [`json_string_value`](../../docs/core_catalog/bindings/document.lm2#L59112):**

  ```lm2
  document\json\jansson\string_value(input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:311](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L311)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_109b988686584608).

- [`document\json\stringn`](../../docs/core_catalog/bindings/document.lm2#L59231)

  **Call shape [`json_stringn`](../../docs/core_catalog/bindings/document.lm2#L59231):**

  ```lm2
  document\json\jansson\stringn(input_value input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:98](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_a64763c3bd53caa7).

- [`document\json\stringn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59237)

  **Call shape [`json_stringn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L59237):**

  ```lm2
  document\json\jansson\stringn_nocheck(input_value input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:100](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_0a007480efc1010f).

- [`document\json\true`](../../docs/core_catalog/bindings/document.lm2#L59788)

  simple values **

  **Call shape [`json_true`](../../docs/core_catalog/bindings/document.lm2#L59788):**

  ```lm2
  document\json\jansson\true()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [value.c:974](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L974) · [jansson.h:103](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_6226aa7f87b4e3c0).

<a id="purpose-serialization"></a>
## JSON serialization and writing

Serialization converts a tree to JSON text. The result can be a new buffer, output written into supplied storage or a sequence of output-callback calls.

| Arguments | Meaning and use |
| --- | --- |
| `json`, `item`, `object`, `value` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `key` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |
| `flags`, `fmt`, `buffer`, `output`, `length`, `prebuffer`, `format`, `callback` | Parse/output mode, diagnostic error and a text buffer or callback. A Jansson callback receives user data; output/textp receives allocated text where specified. |

- [`document\json\NCJdump`](../../docs/core_catalog/bindings/document.lm2#L60250)

  dump NCjson* object to output file

  **Call shape [`NCJdump`](../../docs/core_catalog/bindings/document.lm2#L60250):**

  ```lm2
  document\json\netcdf\NCJdump(input_json input_flags input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ncjson.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L130) · [ncjson.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_73f88ac109857adb).

- [`document\json\NCJoverwrite`](../../docs/core_catalog/bindings/document.lm2#L60397)

  Overwrite key-value pair in a dict object. Act like NCJinsert if key not found

  **Call shape [`NCJoverwrite`](../../docs/core_catalog/bindings/document.lm2#L60397):**

  ```lm2
  document\json\netcdf\NCJoverwrite(input_object input_key input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ncjson.c:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L1104) · [ncjson.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e847800ca78f9c91).

- [`document\json\Print`](../../docs/core_catalog/bindings/document.lm2#L58057)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

  **Call shape [`cJSON_Print`](../../docs/core_catalog/bindings/document.lm2#L58057):**

  ```lm2
  document\json\cjson\Print(input_item)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:161](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L161) · [cJSON.h:162](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_daa1ad85f1c3d335).

- [`document\json\PrintBuffered`](../../docs/core_catalog/bindings/document.lm2#L58411)

  Render a cJSON entity to text using a buffered strategy. prebuffer is a guess at the final size. guessing well reduces reallocation. fmt=0 gives unformatted, =1 gives formatted

  **Call shape [`cJSON_PrintBuffered`](../../docs/core_catalog/bindings/document.lm2#L58411):**

  ```lm2
  document\json\cjson\PrintBuffered(input_item input_prebuffer input_fmt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:165](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L165) · [cJSON.h:166](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_637eec934817bced).

- [`document\json\PrintPreallocated`](../../docs/core_catalog/bindings/document.lm2#L58744)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

  **Call shape [`cJSON_PrintPreallocated`](../../docs/core_catalog/bindings/document.lm2#L58744):**

  ```lm2
  document\json\cjson\PrintPreallocated(input_item input_buffer input_length input_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:168](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L168) · [cJSON.h:169](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_f95daf60173b78e0).

- [`document\json\PrintUnformatted`](../../docs/core_catalog/bindings/document.lm2#L58063)

  Render a cJSON entity to text for transfer/storage without any formatting.

  **Call shape [`cJSON_PrintUnformatted`](../../docs/core_catalog/bindings/document.lm2#L58063):**

  ```lm2
  document\json\cjson\PrintUnformatted(input_item)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:163](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L163) · [cJSON.h:164](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L164)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_7a063f6659c8e1d6).

- [`document\json\dump_callback`](../../docs/core_catalog/bindings/document.lm2#L59296)

  **Call shape [`json_dump_callback`](../../docs/core_catalog/bindings/document.lm2#L59296):**

  ```lm2
  document\json\jansson\dump_callback(input_json input_callback input_data input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:399](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L399)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_af4b923613ae09d9).

- [`document\json\dump_file`](../../docs/core_catalog/bindings/document.lm2#L59322)

  **Call shape [`json_dump_file`](../../docs/core_catalog/bindings/document.lm2#L59322):**

  ```lm2
  document\json\jansson\dump_file(input_json input_path input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:398](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L398)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_ef98f85adcfbd30b).

- [`document\json\dumpb`](../../docs/core_catalog/bindings/document.lm2#L59379)

  **Call shape [`json_dumpb`](../../docs/core_catalog/bindings/document.lm2#L59379):**

  ```lm2
  document\json\jansson\dumpb(input_json input_buffer input_size input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:395](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L395)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_1a40d491e65c96a6).

- [`document\json\dumpf`](../../docs/core_catalog/bindings/document.lm2#L59363)

  **Call shape [`json_dumpf`](../../docs/core_catalog/bindings/document.lm2#L59363):**

  ```lm2
  document\json\jansson\dumpf(input_json input_output input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:396](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L396)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_1fde950fe44ebfe5).

- [`document\json\dumpfd`](../../docs/core_catalog/bindings/document.lm2#L59349)

  **Call shape [`json_dumpfd`](../../docs/core_catalog/bindings/document.lm2#L59349):**

  ```lm2
  document\json\jansson\dumpfd(input_json input_output input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:397](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L397)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_6edc1ef179b468ac).

- [`document\json\dumps`](../../docs/core_catalog/bindings/document.lm2#L59402)

  **Call shape [`json_dumps`](../../docs/core_catalog/bindings/document.lm2#L59402):**

  ```lm2
  document\json\jansson\dumps(input_json input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:394](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L394)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_b9156ccd2ddf1730).

- [`document\json\sprintf`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_f40f7612785b2f6b)

  sprintf

  **Call form `json_sprintf`:** variadic arguments require a finite typed specialization

  Source: [jansson.h:340](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L340) · [jansson.h:342](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L342)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_f40f7612785b2f6b).

- [`document\json\vsprintf`](../../docs/core_catalog/bindings/document.lm2#L59219)

  **Call shape [`json_vsprintf`](../../docs/core_catalog/bindings/document.lm2#L59219):**

  ```lm2
  document\json\jansson\vsprintf(input_fmt input_ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:344](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L344)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_7f75ac2d2c3ad6b4).

- [`document\json\NCJunparse`](../../docs/core_catalog/bindings/document.lm2#L60265)

  Unparser to convert NCjson object to text in buffer

  **Call shape [`NCJunparse`](../../docs/core_catalog/bindings/document.lm2#L60265):**

  ```lm2
  document\json\netcdf\NCJunparse(input_json input_flags input_textp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ncjson.c:1140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L1140) · [ncjson.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_63f397ee83c8f1ab).

<a id="purpose-resources"></a>
## Contexts, memory and comparison

Copying, comparison and cleanup operate on objects of the selected library. Allocator settings determine memory provenance; NCJ, cJSON and Jansson retain their own ownership rules.

### netCDF JSON helper values

| Arguments | Meaning and use |
| --- | --- |
| `object`, `json`, `value` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `key`, `n` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |
| `object`, `key`, `json`, `value`, `dict`, `clonep`, `valuep`, `outsort` | An NCJ value, dictionary key and locations for a node/copy/kind. Copying returns an independent representation through clonep. |

- [`document\json\NCJappend`](../../docs/core_catalog/bindings/document.lm2#L60474)

  Append value to an array or dict object.

  **Call shape [`NCJappend`](../../docs/core_catalog/bindings/document.lm2#L60474):**

  ```lm2
  document\json\netcdf\NCJappend(input_object input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ncjson.c:1052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L1052) · [ncjson.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_661e470e6a3e732d).

- [`document\json\NCJappendint`](../../docs/core_catalog/bindings/document.lm2#L60338)

  Append int value to an array or dict object.

  **Call shape [`NCJappendint`](../../docs/core_catalog/bindings/document.lm2#L60338):**

  ```lm2
  document\json\netcdf\NCJappendint(input_object input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ncjson.c:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L1088) · [ncjson.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_da1d17e1f998d296).

- [`document\json\NCJclone`](../../docs/core_catalog/bindings/document.lm2#L60223)

  Deep clone a json object

  **Call shape [`NCJclone`](../../docs/core_catalog/bindings/document.lm2#L60223):**

  ```lm2
  document\json\netcdf\NCJclone(input_json input_clonep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ncjson.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L125) · [ncjson.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_cbd23dda9812a0d9).

- [`document\json\NCJcvt`](../../docs/core_catalog/bindings/document.lm2#L60210)

  Convert one json sort to value of another type; don't use union so we can know when to reclaim sval

  **Call shape [`NCJcvt`](../../docs/core_catalog/bindings/document.lm2#L60210):**

  ```lm2
  document\json\netcdf\NCJcvt(input_value input_outsort input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ncjson.c:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L729) · [ncjson.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9c5f6c395dde1360).

- [`document\json\NCJdictget`](../../docs/core_catalog/bindings/document.lm2#L60195)

  Get dict key value by name

  **Call shape [`NCJdictget`](../../docs/core_catalog/bindings/document.lm2#L60195):**

  ```lm2
  document\json\netcdf\NCJdictget(input_dict input_key input_valuep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ncjson.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L89) · [ncjson.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4c6c927347fc31d1).

- [`document\json\NCJdictlookup`](../../docs/core_catalog/bindings/document.lm2#L60180)

  Functional version of NCJdictget

  **Call shape [`NCJdictlookup`](../../docs/core_catalog/bindings/document.lm2#L60180):**

  ```lm2
  document\json\netcdf\NCJdictlookup(input_dict input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ncjson.c:647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L647) · [ncjson.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fa8736fb2695f30a).

- [`document\json\NCJdictsort`](../../docs/core_catalog/bindings/document.lm2#L60453)

  Sort a dictionary by key

  **Call shape [`NCJdictsort`](../../docs/core_catalog/bindings/document.lm2#L60453):**

  ```lm2
  document\json\netcdf\NCJdictsort(input_jdict)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ncjson.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L136) · [ncjson.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L137)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_454e151352c9664b).

- [`document\json\NCJinsert`](../../docs/core_catalog/bindings/document.lm2#L60383)

  Insert (string)key-(NCjson*)value pair into a dict object. key will be copied; jvalue will not

  **Call shape [`NCJinsert`](../../docs/core_catalog/bindings/document.lm2#L60383):**

  ```lm2
  document\json\netcdf\NCJinsert(input_object input_key input_jvalue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ncjson.c:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L973) · [ncjson.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c3fae8addd96309b).

- [`document\json\NCJinsertint`](../../docs/core_catalog/bindings/document.lm2#L60353)

  Insert key-value pair into a dict object. key and value will be copied

  **Call shape [`NCJinsertint`](../../docs/core_catalog/bindings/document.lm2#L60353):**

  ```lm2
  document\json\netcdf\NCJinsertint(input_object input_key input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ncjson.c:1031](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L1031) · [ncjson.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_423059d24ca92e9a).

- [`document\json\NCJnew`](../../docs/core_catalog/bindings/document.lm2#L60308)

  Create a new JSON node of a given sort

  **Call shape [`NCJnew`](../../docs/core_catalog/bindings/document.lm2#L60308):**

  ```lm2
  document\json\netcdf\NCJnew(input_sort input_objectp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ncjson.c:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ncjson.c#L566) · [ncjson.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_226285a09c93e559).

- [`document\json\NCJreclaim`](../../docs/core_catalog/bindings/document.lm2#L60462)

  Reclaim a JSON tree

  **Call shape [`NCJreclaim`](../../docs/core_catalog/bindings/document.lm2#L60462):**

  ```lm2
  document\json\netcdf\NCJreclaim(input_json)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ncjson.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L77) · [ncjson.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_09723d711859db97).

- [`document\json\NCJtotext`](../../docs/core_catalog/bindings/document.lm2#L60236)

  convert NCjson* object to output string

  **Call shape [`NCJtotext`](../../docs/core_catalog/bindings/document.lm2#L60236):**

  ```lm2
  document\json\netcdf\NCJtotext(input_json input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ncjson.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L133) · [ncjson.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_efe9d103c1218070).

### Comparison, copying and JSON Patch

| Arguments | Meaning and use |
| --- | --- |
| `object`, `value`, `target`, `item` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `from`, `to`, `patches`, `patch`, `a`, `b`, `value1`, `value2` | Source/destination documents, a JSON Patch or two values to compare. Recurse selects deep copying; case_sensitive controls cJSON key comparison. |

- [`document\json\cJSONUtils_ApplyPatches`](../../docs/core_catalog/bindings/document.lm2#L58310)

  Returns 0 for success.

  **Call shape [`cJSONUtils_ApplyPatches`](../../docs/core_catalog/bindings/document.lm2#L58310):**

  ```lm2
  document\json\cjson\cJSONUtils_ApplyPatches(input_object input_patches)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON_Utils.h:43](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L43) · [cJSON_Utils.h:44](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_6f3e6a0190bcb582).

- [`document\json\cJSONUtils_ApplyPatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58316)

  **Call shape [`cJSONUtils_ApplyPatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58316):**

  ```lm2
  document\json\cjson\cJSONUtils_ApplyPatchesCaseSensitive(input_object input_patches)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON_Utils.h:45](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_0d65ca09e311aefb).

- [`document\json\cJSONUtils_GenerateMergePatch`](../../docs/core_catalog/bindings/document.lm2#L57988)

  NOTE: This modifies objects in 'from' and 'to' by sorting the elements by their key

  **Call shape [`cJSONUtils_GenerateMergePatch`](../../docs/core_catalog/bindings/document.lm2#L57988):**

  ```lm2
  document\json\cjson\cJSONUtils_GenerateMergePatch(input_from input_to)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON_Utils.h:73](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L73) · [cJSON_Utils.h:74](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_fb19933555533426).

- [`document\json\cJSONUtils_GenerateMergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L57994)

  **Call shape [`cJSONUtils_GenerateMergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L57994):**

  ```lm2
  document\json\cjson\cJSONUtils_GenerateMergePatchCaseSensitive(input_from input_to)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON_Utils.h:75](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_fdea25977f4a30bd).

- [`document\json\cJSONUtils_GeneratePatches`](../../docs/core_catalog/bindings/document.lm2#L58001)

  NOTE: This modifies objects in 'from' and 'to' by sorting the elements by their key

  **Call shape [`cJSONUtils_GeneratePatches`](../../docs/core_catalog/bindings/document.lm2#L58001):**

  ```lm2
  document\json\cjson\cJSONUtils_GeneratePatches(input_from input_to)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON_Utils.h:38](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L38) · [cJSON_Utils.h:39](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_da0dc2df211ea13d).

- [`document\json\cJSONUtils_GeneratePatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58007)

  **Call shape [`cJSONUtils_GeneratePatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58007):**

  ```lm2
  document\json\cjson\cJSONUtils_GeneratePatchesCaseSensitive(input_from input_to)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON_Utils.h:40](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_c1342475a3494547).

- [`document\json\cJSONUtils_MergePatch`](../../docs/core_catalog/bindings/document.lm2#L58566)

  target will be modified by patch. return value is new ptr for target.

  **Call shape [`cJSONUtils_MergePatch`](../../docs/core_catalog/bindings/document.lm2#L58566):**

  ```lm2
  document\json\cjson\cJSONUtils_MergePatch(input_target input_patch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON_Utils.h:69](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L69) · [cJSON_Utils.h:70](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_3027d21dc7dec654).

- [`document\json\cJSONUtils_MergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58572)

  **Call shape [`cJSONUtils_MergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58572):**

  ```lm2
  document\json\cjson\cJSONUtils_MergePatchCaseSensitive(input_target input_patch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON_Utils.h:71](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_5e58eb7d4eeafcb5).

- [`document\json\Compare`](../../docs/core_catalog/bindings/document.lm2#L58427)

  Recursively compare two cJSON items for equality. If either a or b is NULL or invalid, they will be considered unequal. case_sensitive determines if object keys are treated case sensitive (1) or case insensitive (0)

  **Call shape [`cJSON_Compare`](../../docs/core_catalog/bindings/document.lm2#L58427):**

  ```lm2
  document\json\cjson\Compare(input_a input_b input_case_sensitive)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:259](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L259) · [cJSON.h:261](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_8f265bd96daedb57).

- [`document\json\Duplicate`](../../docs/core_catalog/bindings/document.lm2#L58370)

  Duplicate a cJSON item

  **Call shape [`cJSON_Duplicate`](../../docs/core_catalog/bindings/document.lm2#L58370):**

  ```lm2
  document\json\cjson\Duplicate(input_item input_recurse)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:254](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L254) · [cJSON.h:255](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L255)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_bc19b8166d03b36f).

- [`document\json\copy`](../../docs/core_catalog/bindings/document.lm2#L59952)

  copying

  **Call shape [`json_copy`](../../docs/core_catalog/bindings/document.lm2#L59952):**

  ```lm2
  document\json\jansson\copy(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [value.c:1056](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L1056) · [jansson.h:351](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L351)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_7f90e103d223f411).

- [`document\json\deep_copy`](../../docs/core_catalog/bindings/document.lm2#L59142)

  **Call shape [`json_deep_copy`](../../docs/core_catalog/bindings/document.lm2#L59142):**

  ```lm2
  document\json\jansson\deep_copy(input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:354](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L354)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_8bffdc5ee66d3cd2).

- [`document\json\equal`](../../docs/core_catalog/bindings/document.lm2#L59133)

  equality

  **Call shape [`json_equal`](../../docs/core_catalog/bindings/document.lm2#L59133):**

  ```lm2
  document\json\jansson\equal(input_value1 input_value2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [value.c:1020](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L1020) · [jansson.h:347](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L347)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_c0c2021a34cf995c).

### Memory, ownership and version information

| Arguments | Meaning and use |
| --- | --- |
| `json`, `object`, `item` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `fmt`, `malloc_fn`, `free_fn`, `error`, `flags`, `realloc_fn`, `pointer`, `hooks` | Compatible allocators and allocated memory, a pack/unpack format or a version triple to compare. |

- [`document\json\cJSONUtils_GetPointer`](../../docs/core_catalog/bindings/document.lm2#L58209)

  Implement RFC6901 (https://tools.ietf.org/html/rfc6901) JSON Pointer spec.

  **Call shape [`cJSONUtils_GetPointer`](../../docs/core_catalog/bindings/document.lm2#L58209):**

  ```lm2
  document\json\cjson\cJSONUtils_GetPointer(input_object input_pointer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON_Utils.h:33](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L33) · [cJSON_Utils.h:34](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_1489abc5688aab5d).

- [`document\json\cJSONUtils_GetPointerCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58215)

  **Call shape [`cJSONUtils_GetPointerCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L58215):**

  ```lm2
  document\json\cjson\cJSONUtils_GetPointerCaseSensitive(input_object input_pointer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON_Utils.h:35](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON_Utils.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_1081368bfd397ef5).

- [`document\json\CreateRaw`](../../docs/core_catalog/bindings/document.lm2#L58161)

  raw json

  **Call shape [`cJSON_CreateRaw`](../../docs/core_catalog/bindings/document.lm2#L58161):**

  ```lm2
  document\json\cjson\CreateRaw(input_raw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:207](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L207) · [cJSON.h:208](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_15c90a02fae96779).

- [`document\json\Delete`](../../docs/core_catalog/bindings/document.lm2#L58829)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

  **Call shape [`cJSON_Delete`](../../docs/core_catalog/bindings/document.lm2#L58829):**

  ```lm2
  document\json\cjson\Delete(input_item)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:170](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L170) · [cJSON.h:171](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_c285911607d0ab37).

- [`document\json\GetErrorPtr`](../../docs/core_catalog/bindings/document.lm2#L58755)

  For analysing failed parses. This returns a pointer to the parse error. You'll probably need to look a few chars back to make sense of it. Defined when cJSON_Parse() returns 0. 0 when cJSON_Parse() succeeds.

  **Call shape [`cJSON_GetErrorPtr`](../../docs/core_catalog/bindings/document.lm2#L58755):**

  ```lm2
  document\json\cjson\GetErrorPtr()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [cJSON.h:181](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L181) · [cJSON.h:182](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_34d6625128c4b72a).

- [`document\json\InitHooks`](../../docs/core_catalog/bindings/document.lm2#L58839)

  Supply malloc, realloc and free functions to cJSON

  **Call shape [`cJSON_InitHooks`](../../docs/core_catalog/bindings/document.lm2#L58839):**

  ```lm2
  document\json\cjson\InitHooks(input_hooks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:149](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L149) · [cJSON.h:150](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_df737a5add77b3f8).

- [`document\json\Minify`](../../docs/core_catalog/bindings/document.lm2#L58851)

  Minify a strings, remove blank characters(such as ' ', '\t', '\r', '\n') from strings. The input pointer json cannot point to a read-only address area, such as a string constant, but should point to a readable and writable address area.

  **Call shape [`cJSON_Minify`](../../docs/core_catalog/bindings/document.lm2#L58851):**

  ```lm2
  document\json\cjson\Minify(input_json)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:263](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L263) · [cJSON.h:266](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L266)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_b9b4174e0abfe58c).

- [`document\json\Version`](../../docs/core_catalog/bindings/document.lm2#L58761)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

  **Call shape [`cJSON_Version`](../../docs/core_catalog/bindings/document.lm2#L58761):**

  ```lm2
  document\json\cjson\Version()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [cJSON.h:146](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L146) · [cJSON.h:147](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_f06f233d0a8ebb48).

- [`document\json\free`](../../docs/core_catalog/bindings/document.lm2#L58799)

  **Call shape [`cJSON_free`](../../docs/core_catalog/bindings/document.lm2#L58799):**

  ```lm2
  document\json\cjson\free(input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:300](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L300)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_82f823ad5301e890).

- [`document\json\malloc`](../../docs/core_catalog/bindings/document.lm2#L58862)

  malloc/free objects using the malloc/free functions that have been set with cJSON_InitHooks

  **Call shape [`cJSON_malloc`](../../docs/core_catalog/bindings/document.lm2#L58862):**

  ```lm2
  document\json\cjson\malloc(input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cJSON.h:298](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L298) · [cJSON.h:299](https://github.com/DaveGamble/cJSON/blob/c859b25da02955fef659d658b8f324b5cde87be3/cJSON.h#L299)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_cjson.md#method-capi_a969b97d074e0f05).

- [`document\json\jansson_version_cmp`](../../docs/core_catalog/bindings/document.lm2#L59167)

  **LMX example:**

  ```lm2
  document\json\jansson\jansson_version_cmp(2 15 1)
  ```

  Source-grounded example from the component help. Expected result: 0. Execution: NOT_RUN.

  **Call shape [`jansson_version_cmp`](../../docs/core_catalog/bindings/document.lm2#L59167):**

  ```lm2
  document\json\jansson\jansson_version_cmp(input_major input_minor input_micro)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:419](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L419)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_49f65f3906c14e7d).

- [`document\json\jansson_version_str`](../../docs/core_catalog/bindings/document.lm2#L59757)

  runtime version checking

  **Call shape [`jansson_version_str`](../../docs/core_catalog/bindings/document.lm2#L59757):**

  ```lm2
  document\json\jansson\jansson_version_str()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [jansson.h:416](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L416) · [jansson.h:418](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L418)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_6219d15ac036be8f).

- [`document\json\jsmn_init`](../../docs/core_catalog/bindings/document.lm2#L60162)

  Create JSON parser over an array of tokens

  **Call shape [`jsmn_init`](../../docs/core_catalog/bindings/document.lm2#L60162):**

  ```lm2
  document\json\jsmn\jsmn_init(input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jsmn.h:89](https://github.com/zserge/jsmn/blob/fdcef3ebf886fa210d14956d3c068a653e76a24e/jsmn.h#L89) · [jsmn.h:92](https://github.com/zserge/jsmn/blob/fdcef3ebf886fa210d14956d3c068a653e76a24e/jsmn.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_jsmn.md#method-capi_9ce7ca0b18ad1db1).

- [`document\json\decref`](../../docs/core_catalog/bindings/document.lm2#L59871)

  **Call shape [`json_decref`](../../docs/core_catalog/bindings/document.lm2#L59871):**

  ```lm2
  document\json\jansson\decref(input_json)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:131](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_708542bb97f5a051).

- [`document\json\decrefp`](../../docs/core_catalog/bindings/document.lm2#L59961)

  **Call shape [`json_decrefp`](../../docs/core_catalog/bindings/document.lm2#L59961):**

  ```lm2
  document\json\jansson\decrefp(input_json)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:137](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L137)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_3d295399b7bf484e).

- [`document\json\delete`](../../docs/core_catalog/bindings/document.lm2#L59877)

  do not call json_delete directly

  **Call shape [`json_delete`](../../docs/core_catalog/bindings/document.lm2#L59877):**

  ```lm2
  document\json\jansson\delete(input_json)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [value.c:991](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/value.c#L991) · [jansson.h:128](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_67f111ced3c6be18).

- [`document\json\error_code`](../../docs/core_catalog/bindings/document.lm2#L59056)

  **Call shape [`json_error_code`](../../docs/core_catalog/bindings/document.lm2#L59056):**

  ```lm2
  document\json\jansson\error_code(input_e)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:181](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L181)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_3e7862ae784863ec).

- [`document\json\get_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L59457)

  **Call shape [`json_get_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L59457):**

  ```lm2
  document\json\jansson\get_alloc_funcs(input_malloc_fn input_free_fn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:409](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L409)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_50943e125e697b05).

- [`document\json\get_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L59470)

  **Call shape [`json_get_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L59470):**

  ```lm2
  document\json\jansson\get_alloc_funcs2(input_malloc_fn input_realloc_fn input_free_fn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:413](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L413)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_26df8d67bd5428e0).

- [`document\json\incref`](../../docs/core_catalog/bindings/document.lm2#L59863)

  **Call shape [`json_incref`](../../docs/core_catalog/bindings/document.lm2#L59863):**

  ```lm2
  document\json\jansson\incref(input_json)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:122](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_f7915f7939ceff4e).

- [`document\json\pack`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_e79c0d07a7e298e0)

  pack, unpack

  **Call form `json_pack`:** variadic arguments require a finite typed specialization

  Source: [jansson.h:324](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L324) · [jansson.h:326](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L326)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_e79c0d07a7e298e0).

- [`document\json\pack_ex`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_71617a4fd8e6cc18)

  **Call form `json_pack_ex`:** variadic arguments require a finite typed specialization

  Source: [jansson.h:327](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L327)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_71617a4fd8e6cc18).

- [`document\json\set_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L59194)

  **Call shape [`json_set_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L59194):**

  ```lm2
  document\json\jansson\set_alloc_funcs(input_malloc_fn input_free_fn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:408](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L408)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_e4c39e7be7f1d60f).

- [`document\json\set_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L59207)

  **Call shape [`json_set_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L59207):**

  ```lm2
  document\json\jansson\set_alloc_funcs2(input_malloc_fn input_realloc_fn input_free_fn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:411](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L411)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_b8d9340d0ff3b406).

- [`document\json\unpack`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_17c5e2a3a6a0f997)

  **Call form `json_unpack`:** variadic arguments require a finite typed specialization

  Source: [jansson.h:335](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L335)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_17c5e2a3a6a0f997).

- [`document\json\unpack_ex`](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_9a3840dc1fb199cd)

  **Call form `json_unpack_ex`:** variadic arguments require a finite typed specialization

  Source: [jansson.h:336](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L336)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_9a3840dc1fb199cd).

- [`document\json\vpack_ex`](../../docs/core_catalog/bindings/document.lm2#L59446)

  **Call shape [`json_vpack_ex`](../../docs/core_catalog/bindings/document.lm2#L59446):**

  ```lm2
  document\json\jansson\vpack_ex(input_error input_flags input_fmt input_ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:329](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L329)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_f55b97655a34bc95).

- [`document\json\vunpack_ex`](../../docs/core_catalog/bindings/document.lm2#L59694)

  **Call shape [`json_vunpack_ex`](../../docs/core_catalog/bindings/document.lm2#L59694):**

  ```lm2
  document\json\jansson\vunpack_ex(input_root input_error input_flags input_fmt input_ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [jansson.h:337](https://github.com/akheron/jansson/blob/dbb5fb3636e155fccfce4cd215de752779bd6971/src/jansson.h#L337)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_jansson.md#method-capi_2f16ad575d7351f6).

<a id="example-capi_49f65f3906c14e7d"></a>
#### Example: `document\json\jansson_version_cmp`

Compare the pinned Jansson version with 2.15.1.

```lm2
Examples:
    usage:
        int: major 2
        int: minor 15
        int: micro 1
        return: int
        run:
            return: document\json\jansson_version_cmp(major minor micro)
```

With these initialized values, the call in CODE is:

```lm2
C99Help_acoustic_jansson\Examples\usage\run()
```

The check expects the native result: `0`.

[LMX example](../../docs/core_catalog/bindings/acoustic_jansson.help.lm2#L47) · [LMX test](../../docs/core_catalog/bindings/acoustic_jansson.help.lm2#L59)

Test execution status: `NOT_RUN`.

The source checks cover these cases:

| Arguments | Result |
| --- | --- |
| `2 15 1` | `0` |
| `2 15 0` | `1` |
