# BSON documents

BSON documents — the libbson library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\bson`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libbson | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) · [Example](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L17975) | Building, traversing and validating BSON, including Decimal128, OID and vector values. |

## Contents

- [Document construction](#purpose-building)
- [Values and conversions](#purpose-values)
- [Field iteration and lookup](#purpose-iteration)
- [Validation and comparison](#purpose-validation)
- [Reading and writing](#purpose-io)
- [Memory and contexts](#purpose-resources)

<a id="purpose-building"></a>
## Document construction

A BSON document contains named, typed fields. Append a complete nested array or document, or build it between matching begin/end calls; an array builder supplies sequential array keys.

### Sequential array building

An array builder appends elements in call order and supplies the numeric keys of a BSON array.

| Arguments | Meaning and use |
| --- | --- |
| `bab`, `builder`, `iter` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `value`, `child`, `iter`, `array`, `scope` | A value, prepared array/document or child document for a begin/end pair. Child is built in the parent’s storage and completed by the matching end operation. |
| `length`, `binary`, `subtype`, `javascript`, `oid`, `regex`, `options`, `regex_length` | The chosen BSON type’s contents: binary data with subtype/length, ObjectId, regex/options or a timestamp with seconds and increment. |

- [`document\bson\bson_array_builder_append_array`](../../docs/core_catalog/bindings/document.lm2#L19471)

  **Call shape [`bson_array_builder_append_array`](../../docs/core_catalog/bindings/document.lm2#L19471):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_array(input_bab input_array)
  ```

  **C implementation:** [bson.c:2599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2599)

  Source: [bson.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-597) · [LMX adapter: document.lm2:19462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19462) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: document.lm2:19462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19462)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ada667ccff964679).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:597 (mongo_c_driver: bson_array_builder_append_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-597) · [LMX adapter: document.lm2:19462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19462)

- [`document\bson\bson_array_builder_append_array_builder_begin`](../../docs/core_catalog/bindings/document.lm2#L19512)

  **Call shape [`bson_array_builder_append_array_builder_begin`](../../docs/core_catalog/bindings/document.lm2#L19512):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_array_builder_begin(input_bab input_child)
  ```

  **C implementation:** [bson.c:2818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2818)

  Source: [bson.h:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1262) · [LMX adapter: document.lm2:19503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19503) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5c25ab3cfc0c7ece).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:1262 (mongo_c_driver: bson_array_builder_append_array_builder_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1262) · [LMX adapter: document.lm2:19503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19503)

- [`document\bson\bson_array_builder_append_array_builder_end`](../../docs/core_catalog/bindings/document.lm2#L21469)

  **Call shape [`bson_array_builder_append_array_builder_end`](../../docs/core_catalog/bindings/document.lm2#L21469):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_array_builder_end(input_bab input_child)
  ```

  **C implementation:** [bson.c:2824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2824)

  Source: [bson.h:1268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1268) · [LMX adapter: document.lm2:21461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21461) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1364a91bc3c4e77f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:1268 (mongo_c_driver: bson_array_builder_append_array_builder_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1268) · [LMX adapter: document.lm2:21461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21461)

- [`document\bson\bson_array_builder_append_array_from_vector`](../../docs/core_catalog/bindings/document.lm2#L19436)

  **Call shape [`bson_array_builder_append_array_from_vector`](../../docs/core_catalog/bindings/document.lm2#L19436):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_array_from_vector(input_bab input_iter)
  ```

  **C implementation:** [bson.c:2606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2606)

  Source: [bson.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-616) · [LMX adapter: document.lm2:19427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19427) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_927350e4683dedc4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:616 (mongo_c_driver: bson_array_builder_append_array_from_vector)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-616) · [LMX adapter: document.lm2:19427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19427)

- [`document\bson\bson_array_builder_append_binary`](../../docs/core_catalog/bindings/document.lm2#L19200)

  **Call shape [`bson_array_builder_append_binary`](../../docs/core_catalog/bindings/document.lm2#L19200):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_binary(input_bab input_subtype input_binary input_length)
  ```

  **C implementation:** [bson.c:2613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2613)

  Source: [bson.h:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-638) · [LMX adapter: document.lm2:19188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19188) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2dd22ac80be014e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:638 (mongo_c_driver: bson_array_builder_append_binary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-638) · [LMX adapter: document.lm2:19188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19188)

- [`document\bson\bson_array_builder_append_binary_uninit`](../../docs/core_catalog/bindings/document.lm2#L19217)

  **Call shape [`bson_array_builder_append_binary_uninit`](../../docs/core_catalog/bindings/document.lm2#L19217):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_binary_uninit(input_bab input_subtype input_binary input_length)
  ```

  **C implementation:** [bson.c:2623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2623)

  Source: [bson.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-662) · [LMX adapter: document.lm2:19205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19205) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_94b88d2df2cdbbbe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:662 (mongo_c_driver: bson_array_builder_append_binary_uninit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-662) · [LMX adapter: document.lm2:19205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19205)

- [`document\bson\bson_array_builder_append_bool`](../../docs/core_catalog/bindings/document.lm2#L19374)

  **Call shape [`bson_array_builder_append_bool`](../../docs/core_catalog/bindings/document.lm2#L19374):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_bool(input_bab input_value)
  ```

  **C implementation:** [bson.c:2633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2633)

  Source: [bson.h:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-683) · [LMX adapter: document.lm2:19366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19366) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b809e34ea9bed012).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:683 (mongo_c_driver: bson_array_builder_append_bool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-683) · [LMX adapter: document.lm2:19366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19366)

- [`document\bson\bson_array_builder_append_code`](../../docs/core_catalog/bindings/document.lm2#L19230)

  **Call shape [`bson_array_builder_append_code`](../../docs/core_catalog/bindings/document.lm2#L19230):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_code(input_bab input_javascript)
  ```

  **C implementation:** [bson.c:2640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2640)

  Source: [bson.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-702) · [LMX adapter: document.lm2:19222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19222) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_744621fcfc374fd4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:702 (mongo_c_driver: bson_array_builder_append_code)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-702) · [LMX adapter: document.lm2:19222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19222)

- [`document\bson\bson_array_builder_append_code_with_scope`](../../docs/core_catalog/bindings/document.lm2#L19315)

  **Call shape [`bson_array_builder_append_code_with_scope`](../../docs/core_catalog/bindings/document.lm2#L19315):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_code_with_scope(input_bab input_javascript input_scope)
  ```

  **C implementation:** [bson.c:2647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2647)

  Source: [bson.h:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-723) · [LMX adapter: document.lm2:19304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19304) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a84c1cd60bef3251).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:723 (mongo_c_driver: bson_array_builder_append_code_with_scope)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-723) · [LMX adapter: document.lm2:19304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19304)

- [`document\bson\bson_array_builder_append_date_time`](../../docs/core_catalog/bindings/document.lm2#L19354)

  **Call shape [`bson_array_builder_append_date_time`](../../docs/core_catalog/bindings/document.lm2#L19354):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_date_time(input_bab input_value)
  ```

  **C implementation:** [bson.c:2790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2790)

  Source: [bson.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1189) · [LMX adapter: document.lm2:19346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19346) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_82da6e1d320c24ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:1189 (mongo_c_driver: bson_array_builder_append_date_time)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1189) · [LMX adapter: document.lm2:19346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19346)

- [`document\bson\bson_array_builder_append_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L19299)

  **Call shape [`bson_array_builder_append_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L19299):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_dbpointer(input_bab input_collection input_oid)
  ```

  **C implementation:** [bson.c:2654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2654)

  Source: [bson.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-743) · [LMX adapter: document.lm2:19289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19289) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1c5d02e3f433b13c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:743 (mongo_c_driver: bson_array_builder_append_dbpointer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-743) · [LMX adapter: document.lm2:19289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19289)

- [`document\bson\bson_array_builder_append_decimal128`](../../docs/core_catalog/bindings/document.lm2#L19422)

  **Call shape [`bson_array_builder_append_decimal128`](../../docs/core_catalog/bindings/document.lm2#L19422):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_decimal128(input_bab input_value)
  ```

  **C implementation:** [bson.c:2703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2703)

  Source: [bson.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-921) · [LMX adapter: document.lm2:19414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19414) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bf2bf15d5520b0d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:921 (mongo_c_driver: bson_array_builder_append_decimal128)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-921) · [LMX adapter: document.lm2:19414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19414)

- [`document\bson\bson_array_builder_append_document`](../../docs/core_catalog/bindings/document.lm2#L19484)

  **Call shape [`bson_array_builder_append_document`](../../docs/core_catalog/bindings/document.lm2#L19484):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_document(input_bab input_value)
  ```

  **C implementation:** [bson.c:2668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2668)

  Source: [bson.h:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-779) · [LMX adapter: document.lm2:19475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19475) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d2f50ece0a4a49e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:779 (mongo_c_driver: bson_array_builder_append_document)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-779) · [LMX adapter: document.lm2:19475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19475)

- [`document\bson\bson_array_builder_append_document_begin`](../../docs/core_catalog/bindings/document.lm2#L19388)

  **Call shape [`bson_array_builder_append_document_begin`](../../docs/core_catalog/bindings/document.lm2#L19388):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_document_begin(input_bab input_child)
  ```

  **C implementation:** [bson.c:2675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2675)

  Source: [bson.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-804) · [LMX adapter: document.lm2:19379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19379) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_02519f4e88645b68).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:804 (mongo_c_driver: bson_array_builder_append_document_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-804) · [LMX adapter: document.lm2:19379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19379)

- [`document\bson\bson_array_builder_append_document_end`](../../docs/core_catalog/bindings/document.lm2#L19396)

  **Call shape [`bson_array_builder_append_document_end`](../../docs/core_catalog/bindings/document.lm2#L19396):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_document_end(input_bab input_child)
  ```

  **C implementation:** [bson.c:2682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2682)

  Source: [bson.h:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-820) · [LMX adapter: document.lm2:19379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19379) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f646393ffb18ced4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:820 (mongo_c_driver: bson_array_builder_append_document_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-820) · [LMX adapter: document.lm2:19379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19379)

- [`document\bson\bson_array_builder_append_double`](../../docs/core_catalog/bindings/document.lm2#L19328)

  **Call shape [`bson_array_builder_append_double`](../../docs/core_catalog/bindings/document.lm2#L19328):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_double(input_bab input_value)
  ```

  **C implementation:** [bson.c:2661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2661)

  Source: [bson.h:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-760) · [LMX adapter: document.lm2:19320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19320) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2bc765e694217ebe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:760 (mongo_c_driver: bson_array_builder_append_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-760) · [LMX adapter: document.lm2:19320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19320)

- [`document\bson\bson_array_builder_append_int32`](../../docs/core_catalog/bindings/document.lm2#L19341)

  **Upstream usage excerpt:**

  ```c
  // bson_array_builder_t example ... begin
  bson_t parent = BSON_INITIALIZER;
  bson_array_builder_t *bab;

  bson_append_array_builder_begin(&parent, "foo", 3, &bab);
  bson_array_builder_append_int32(bab, 9);
  bson_array_builder_append_int32(bab, 8);
  bson_array_builder_append_int32(bab, 7);
  bson_append_array_builder_end(&parent, bab);

  char *str = bson_as_relaxed_extended_json(&parent, NULL);
  printf("%s\n", str); // Prints: { "foo" : [ 9, 8, 7 ] }
  bson_free(str);
  ```

  Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`bson_array_builder_append_int32`](../../docs/core_catalog/bindings/document.lm2#L19341):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_int32(input_bab input_value)
  ```

  **C implementation:** [bson.c:2689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2689)

  Source: [bson.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-885) · [LMX adapter: document.lm2:19333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19333) · [creating.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fcreating.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7313b4768635e3aa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:885 (mongo_c_driver: bson_array_builder_append_int32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-885) · [LMX adapter: document.lm2:19333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19333)

- [`document\bson\bson_array_builder_append_int64`](../../docs/core_catalog/bindings/document.lm2#L19361)

  **Call shape [`bson_array_builder_append_int64`](../../docs/core_catalog/bindings/document.lm2#L19361):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_int64(input_bab input_value)
  ```

  **C implementation:** [bson.c:2696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2696)

  Source: [bson.h:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-903) · [LMX adapter: document.lm2:19346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19346) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9827922c69fd775e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:903 (mongo_c_driver: bson_array_builder_append_int64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-903) · [LMX adapter: document.lm2:19346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19346)

- [`document\bson\bson_array_builder_append_iter`](../../docs/core_catalog/bindings/document.lm2#L19444)

  **Call shape [`bson_array_builder_append_iter`](../../docs/core_catalog/bindings/document.lm2#L19444):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_iter(input_bab input_iter)
  ```

  **C implementation:** [bson.c:2710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2710)

  Source: [bson.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-941) · [LMX adapter: document.lm2:19427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19427) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_15d022f970615990).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:941 (mongo_c_driver: bson_array_builder_append_iter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-941) · [LMX adapter: document.lm2:19427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19427)

- [`document\bson\bson_array_builder_append_maxkey`](../../docs/core_catalog/bindings/document.lm2#L21479)

  **Call shape [`bson_array_builder_append_maxkey`](../../docs/core_catalog/bindings/document.lm2#L21479):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_maxkey(input_bab)
  ```

  **C implementation:** [bson.c:2724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2724)

  Source: [bson.h:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-981) · [LMX adapter: document.lm2:21473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21473) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_75b6f878e5dc252a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:981 (mongo_c_driver: bson_array_builder_append_maxkey)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-981) · [LMX adapter: document.lm2:21473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21473)

- [`document\bson\bson_array_builder_append_minkey`](../../docs/core_catalog/bindings/document.lm2#L21485)

  **Call shape [`bson_array_builder_append_minkey`](../../docs/core_catalog/bindings/document.lm2#L21485):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_minkey(input_bab)
  ```

  **C implementation:** [bson.c:2717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2717)

  Source: [bson.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-961) · [LMX adapter: document.lm2:21473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21473) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_75ddf02020f1d6d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:961 (mongo_c_driver: bson_array_builder_append_minkey)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-961) · [LMX adapter: document.lm2:21473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21473)

- [`document\bson\bson_array_builder_append_now_utc`](../../docs/core_catalog/bindings/document.lm2#L21491)

  **Call shape [`bson_array_builder_append_now_utc`](../../docs/core_catalog/bindings/document.lm2#L21491):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_now_utc(input_bab)
  ```

  **C implementation:** [bson.c:2797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2797)

  Source: [bson.h:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1208) · [LMX adapter: document.lm2:21473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21473) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1813a6c5ed51c3b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:1208 (mongo_c_driver: bson_array_builder_append_now_utc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1208) · [LMX adapter: document.lm2:21473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21473)

- [`document\bson\bson_array_builder_append_null`](../../docs/core_catalog/bindings/document.lm2#L21497)

  **Call shape [`bson_array_builder_append_null`](../../docs/core_catalog/bindings/document.lm2#L21497):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_null(input_bab)
  ```

  <a id="worked-capi_987a0345c0bb7f75"></a>
  **LMX example · `bson_array_builder_append_null`**

  Record the answer from `bson_array_builder_append_null` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := document\bson\mongo_c_driver\bson_array_builder_append_null(bab)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [bson.c:2731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2731)

  Source: [bson.h:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-998) · [LMX adapter: document.lm2:21473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21473) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_987a0345c0bb7f75).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:998 (mongo_c_driver: bson_array_builder_append_null)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-998) · [LMX adapter: document.lm2:21473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21473)

- [`document\bson\bson_array_builder_append_oid`](../../docs/core_catalog/bindings/document.lm2#L19457)

  **Call shape [`bson_array_builder_append_oid`](../../docs/core_catalog/bindings/document.lm2#L19457):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_oid(input_bab input_oid)
  ```

  **C implementation:** [bson.c:2738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2738)

  Source: [bson.h:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1017) · [LMX adapter: document.lm2:19449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19449) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b80c74849c899d21).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:1017 (mongo_c_driver: bson_array_builder_append_oid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1017) · [LMX adapter: document.lm2:19449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19449)

- [`document\bson\bson_array_builder_append_regex`](../../docs/core_catalog/bindings/document.lm2#L19244)

  **Call shape [`bson_array_builder_append_regex`](../../docs/core_catalog/bindings/document.lm2#L19244):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_regex(input_bab input_regex input_options)
  ```

  **C implementation:** [bson.c:2745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2745)

  Source: [bson.h:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1048) · [LMX adapter: document.lm2:19235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19235) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a170a646e14d11bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:1048 (mongo_c_driver: bson_array_builder_append_regex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1048) · [LMX adapter: document.lm2:19235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19235)

- [`document\bson\bson_array_builder_append_regex_w_len`](../../docs/core_catalog/bindings/document.lm2#L19284)

  **Call shape [`bson_array_builder_append_regex_w_len`](../../docs/core_catalog/bindings/document.lm2#L19284):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_regex_w_len(input_bab input_regex input_regex_length input_options)
  ```

  **C implementation:** [bson.c:2752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2752)

  Source: [bson.h:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1080) · [LMX adapter: document.lm2:19272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19272) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6d244af6a444dec0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:1080 (mongo_c_driver: bson_array_builder_append_regex_w_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1080) · [LMX adapter: document.lm2:19272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19272)

- [`document\bson\bson_array_builder_append_symbol`](../../docs/core_catalog/bindings/document.lm2#L19259)

  **Call shape [`bson_array_builder_append_symbol`](../../docs/core_catalog/bindings/document.lm2#L19259):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_symbol(input_bab input_value input_length)
  ```

  **C implementation:** [bson.c:2769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2769)

  Source: [bson.h:1130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1130) · [LMX adapter: document.lm2:19249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19249) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e333da4f0f148b7c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:1130 (mongo_c_driver: bson_array_builder_append_symbol)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1130) · [LMX adapter: document.lm2:19249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19249)

- [`document\bson\bson_array_builder_append_time_t`](../../docs/core_catalog/bindings/document.lm2#L19538)

  **Call shape [`bson_array_builder_append_time_t`](../../docs/core_catalog/bindings/document.lm2#L19538):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_time_t(input_bab input_value)
  ```

  **C implementation:** [bson.c:2776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2776)

  Source: [bson.h:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1151) · [LMX adapter: document.lm2:19530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19530) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_02f36d7e30c2a10a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:1151 (mongo_c_driver: bson_array_builder_append_time_t)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1151) · [LMX adapter: document.lm2:19530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19530)

- [`document\bson\bson_array_builder_append_timestamp`](../../docs/core_catalog/bindings/document.lm2#L19552)

  **Call shape [`bson_array_builder_append_timestamp`](../../docs/core_catalog/bindings/document.lm2#L19552):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_timestamp(input_bab input_timestamp input_increment)
  ```

  **C implementation:** [bson.c:2804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2804)

  Source: [bson.h:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1232) · [LMX adapter: document.lm2:19543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19543) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_27818f210082feaf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:1232 (mongo_c_driver: bson_array_builder_append_timestamp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1232) · [LMX adapter: document.lm2:19543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19543)

- [`document\bson\bson_array_builder_append_timeval`](../../docs/core_catalog/bindings/document.lm2#L19525)

  **Call shape [`bson_array_builder_append_timeval`](../../docs/core_catalog/bindings/document.lm2#L19525):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_timeval(input_bab input_value)
  ```

  **C implementation:** [bson.c:2783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2783)

  Source: [bson.h:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1170) · [LMX adapter: document.lm2:19517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19517) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_57c8cb9d5b173f1e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:1170 (mongo_c_driver: bson_array_builder_append_timeval)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1170) · [LMX adapter: document.lm2:19517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19517)

- [`document\bson\bson_array_builder_append_undefined`](../../docs/core_catalog/bindings/document.lm2#L21503)

  **Call shape [`bson_array_builder_append_undefined`](../../docs/core_catalog/bindings/document.lm2#L21503):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_undefined(input_bab)
  ```

  **C implementation:** [bson.c:2811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2811)

  Source: [bson.h:1251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1251) · [LMX adapter: document.lm2:21473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21473) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_895a48be22855a86).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:1251 (mongo_c_driver: bson_array_builder_append_undefined)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1251) · [LMX adapter: document.lm2:21473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21473)

- [`document\bson\bson_array_builder_append_utf8`](../../docs/core_catalog/bindings/document.lm2#L19267)

  **Call shape [`bson_array_builder_append_utf8`](../../docs/core_catalog/bindings/document.lm2#L19267):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_utf8(input_bab input_value input_length)
  ```

  **C implementation:** [bson.c:2762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2762)

  Source: [bson.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1106) · [LMX adapter: document.lm2:19249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19249) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_17cef4508d5295d1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:1106 (mongo_c_driver: bson_array_builder_append_utf8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1106) · [LMX adapter: document.lm2:19249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19249)

- [`document\bson\bson_array_builder_append_value`](../../docs/core_catalog/bindings/document.lm2#L19498)

  **Call shape [`bson_array_builder_append_value`](../../docs/core_catalog/bindings/document.lm2#L19498):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_value(input_bab input_value)
  ```

  **C implementation:** [bson.c:2592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2592)

  Source: [bson.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-577) · [LMX adapter: document.lm2:19489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19489) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_48ac620a98d1d7dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:577 (mongo_c_driver: bson_array_builder_append_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-577) · [LMX adapter: document.lm2:19489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19489)

- [`document\bson\bson_array_builder_append_vector_elements`](../../docs/core_catalog/bindings/document.lm2#L21344)

  **Call shape [`bson_array_builder_append_vector_elements`](../../docs/core_catalog/bindings/document.lm2#L21344):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_vector_elements(input_builder input_iter)
  ```

  **C implementation:** [bson-vector.c:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=en#line-602)

  Source: [bson-vector.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-193) · [LMX adapter: document.lm2:21335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21335) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_018836c37459d594).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_array_builder_append_vector_float32_elements`](../../docs/core_catalog/bindings/document.lm2#L21304)

  **Call shape [`bson_array_builder_append_vector_float32_elements`](../../docs/core_catalog/bindings/document.lm2#L21304):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_vector_float32_elements(input_builder input_view)
  ```

  **C implementation:** [bson-vector.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=en#line-570)

  Source: [bson-vector.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-185) · [LMX adapter: document.lm2:21296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21296) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4f1d6d129e0f4981).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_array_builder_append_vector_int8_elements`](../../docs/core_catalog/bindings/document.lm2#L21317)

  **Call shape [`bson_array_builder_append_vector_int8_elements`](../../docs/core_catalog/bindings/document.lm2#L21317):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_vector_int8_elements(input_builder input_view)
  ```

  **C implementation:** [bson-vector.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=en#line-553)

  Source: [bson-vector.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-181) · [LMX adapter: document.lm2:21309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21309) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8ce0626cbfc14827).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_array_builder_append_vector_packed_bit_elements`](../../docs/core_catalog/bindings/document.lm2#L21330)

  **Call shape [`bson_array_builder_append_vector_packed_bit_elements`](../../docs/core_catalog/bindings/document.lm2#L21330):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_vector_packed_bit_elements(input_builder input_view)
  ```

  **C implementation:** [bson-vector.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=en#line-585)

  Source: [bson-vector.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-189) · [LMX adapter: document.lm2:21322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21322) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2540)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_02db472fe81aa4f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_array_builder_build`](../../docs/core_catalog/bindings/document.lm2#L19409)

  **Upstream usage excerpt:**

  ```c
  bson_array_builder_t *bab = bson_array_builder_new();

  bson_array_builder_append_int32(bab, 9);
  bson_array_builder_append_int32(bab, 8);
  bson_array_builder_append_int32(bab, 7);
  bson_array_builder_build(bab, &out);

  char *str = bson_array_as_relaxed_extended_json(&out, NULL);
  printf("%s\n", str); // Prints: [ 9, 8, 7 ]
  bson_free(str);

  bson_array_builder_destroy(bab);
  // bson_array_builder_t top-level example ... end
  ```

  Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`bson_array_builder_build`](../../docs/core_catalog/bindings/document.lm2#L19409):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_build(input_bab input_out)
  ```

  **C implementation:** [bson.c:2831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2831)

  Source: [bson.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-566) · [LMX adapter: document.lm2:19400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19400) · [creating.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fcreating.c&lang=en#line-67)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cde2fb8373c7681f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:566 (mongo_c_driver: bson_array_builder_build)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-566) · [LMX adapter: document.lm2:19400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19400)

- [`document\bson\bson_array_builder_destroy`](../../docs/core_catalog/bindings/document.lm2#L21512)

  **Upstream usage excerpt:**

  ```c

        char *str = bson_array_as_relaxed_extended_json(&out, NULL);
        printf("%s\n", str); // Prints: [ 9, 8, 7 ]
        bson_free(str);

        bson_array_builder_destroy(bab);
        // bson_array_builder_t top-level example ... end
     }

     return 0;
  }
  ```

  Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`bson_array_builder_destroy`](../../docs/core_catalog/bindings/document.lm2#L21512):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_destroy(input_bab)
  ```

  **C implementation:** [bson.c:2844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2844)

  Source: [bson.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-569) · [LMX adapter: document.lm2:21507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21507) · [creating.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fcreating.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f1af81c47ed0e607).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:569 (mongo_c_driver: bson_array_builder_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-569) · [LMX adapter: document.lm2:21507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21507)

- [`document\bson\bson_array_builder_new`](../../docs/core_catalog/bindings/document.lm2#L21422)

  bson_array_builder_new may be used to build a top-level BSON array. Example: `[1,2,3]`. To append an array field to a document (Example: `{ "field": [1,2,3] }`), use `bson_append_array_builder_begin`.

  **Upstream usage excerpt:**

  ```c
  }

  {
     // bson_array_builder_t top-level example ... begin
     bson_t out;
     bson_array_builder_t *bab = bson_array_builder_new();

     bson_array_builder_append_int32(bab, 9);
     bson_array_builder_append_int32(bab, 8);
     bson_array_builder_append_int32(bab, 7);
     bson_array_builder_build(bab, &out);

     char *str = bson_array_as_relaxed_extended_json(&out, NULL);
  ```

  Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`bson_array_builder_new`](../../docs/core_catalog/bindings/document.lm2#L21422):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_new()
  ```

  **C implementation:** [bson.c:2546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2546)

  Source: [bson.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-557) · [LMX adapter: document.lm2:21415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21415) · [bson.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-561) · [LMX adapter: document.lm2:21415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21415)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c4b770e8779e3486).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:561 (mongo_c_driver: bson_array_builder_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-561) · [LMX adapter: document.lm2:21415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21415)

### Dense vector values

| Arguments | Meaning and use |
| --- | --- |
| `bson`, `iter` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `key`, `key_length` | Field name and its byte length; key_length accepts −1 for NUL-terminated text. dotkey is a descendant-search path, and first_exclude begins the excluded-key list for copying. |
| `view_out`, `view`, `element_count` | A dense-vector view and an element array. element_count and vector_offset_elements count elements; view_out receives the constructed view. |
| `binary_data`, `binary_data_len` | A vector’s binary/packed representation. Lengths and offsets named bytes/byte count bytes, separately from logical-element counts. |

- [`document\bson\bson_append_array_from_vector`](../../docs/core_catalog/bindings/document.lm2#L20307)

  **Call shape [`bson_append_array_from_vector`](../../docs/core_catalog/bindings/document.lm2#L20307):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_array_from_vector(input_bson input_key input_key_length input_iter)
  ```

  **C implementation:** [bson-vector.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=en#line-678)

  Source: [bson.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-611) · [LMX adapter: document.lm2:20296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20296) · [bson.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-601) · [LMX adapter: document.lm2:20296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20296)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_288d72de02d1e680).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:611 (mongo_c_driver: bson_append_array_from_vector)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-611) · [LMX adapter: document.lm2:20296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20296)

- [`document\bson\bson_append_array_from_vector_float32`](../../docs/core_catalog/bindings/document.lm2#L20027)

  **Call shape [`bson_append_array_from_vector_float32`](../../docs/core_catalog/bindings/document.lm2#L20027):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_array_from_vector_float32(input_bson input_key input_key_length input_view)
  ```

  **C implementation:** [bson-vector.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=en#line-643)

  Source: [bson-vector.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-247) · [LMX adapter: document.lm2:20015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20015) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: document.lm2:20015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20015)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b800bef23686e8c4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_append_array_from_vector_int8`](../../docs/core_catalog/bindings/document.lm2#L20044)

  **Call shape [`bson_append_array_from_vector_int8`](../../docs/core_catalog/bindings/document.lm2#L20044):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_array_from_vector_int8(input_bson input_key input_key_length input_view)
  ```

  **C implementation:** [bson-vector.c:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=en#line-629)

  Source: [bson-vector.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-241) · [LMX adapter: document.lm2:20032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20032) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: document.lm2:20032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20032)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3dc26361beef8dcf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_append_array_from_vector_packed_bit`](../../docs/core_catalog/bindings/document.lm2#L20061)

  **Call shape [`bson_append_array_from_vector_packed_bit`](../../docs/core_catalog/bindings/document.lm2#L20061):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_array_from_vector_packed_bit(input_bson input_key input_key_length input_view)
  ```

  **C implementation:** [bson-vector.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=en#line-660)

  Source: [bson-vector.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-256) · [LMX adapter: document.lm2:20049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20049) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: document.lm2:20049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20049)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0d4f44d286916fcd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_append_vector_float32_from_array`](../../docs/core_catalog/bindings/document.lm2#L20336)

  **Call shape [`bson_append_vector_float32_from_array`](../../docs/core_catalog/bindings/document.lm2#L20336):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_vector_float32_from_array(input_bson input_key input_key_length input_iter input_error)
  ```

  **C implementation:** [bson-vector.c:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=en#line-458)

  Source: [bson-vector.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-226) · [LMX adapter: document.lm2:20320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20320) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: document.lm2:20320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20320)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f9675704973f5bb5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_append_vector_float32_uninit`](../../docs/core_catalog/bindings/document.lm2#L20478)

  **Call shape [`bson_append_vector_float32_uninit`](../../docs/core_catalog/bindings/document.lm2#L20478):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_vector_float32_uninit(input_bson input_key input_key_length input_element_count input_view_out)
  ```

  **C implementation:** [bson-vector.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=en#line-321)

  Source: [bson-vector.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-204) · [LMX adapter: document.lm2:20464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20464) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: document.lm2:20464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20464)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_114a3b2594e916da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_append_vector_int8_from_array`](../../docs/core_catalog/bindings/document.lm2#L20348)

  **Call shape [`bson_append_vector_int8_from_array`](../../docs/core_catalog/bindings/document.lm2#L20348):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_vector_int8_from_array(input_bson input_key input_key_length input_iter input_error)
  ```

  **C implementation:** [bson-vector.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=en#line-406)

  Source: [bson-vector.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-219) · [LMX adapter: document.lm2:20320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20320) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: document.lm2:20320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20320)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1b2f6c5788750083).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_append_vector_int8_uninit`](../../docs/core_catalog/bindings/document.lm2#L20497)

  **Call shape [`bson_append_vector_int8_uninit`](../../docs/core_catalog/bindings/document.lm2#L20497):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_vector_int8_uninit(input_bson input_key input_key_length input_element_count input_view_out)
  ```

  **C implementation:** [bson-vector.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=en#line-296)

  Source: [bson-vector.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-197) · [LMX adapter: document.lm2:20483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20483) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: document.lm2:20483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20483)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2d3c96f5cd9442dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_append_vector_packed_bit_from_array`](../../docs/core_catalog/bindings/document.lm2#L20360)

  **Call shape [`bson_append_vector_packed_bit_from_array`](../../docs/core_catalog/bindings/document.lm2#L20360):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_vector_packed_bit_from_array(input_bson input_key input_key_length input_iter input_error)
  ```

  **C implementation:** [bson-vector.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=en#line-500)

  Source: [bson-vector.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-233) · [LMX adapter: document.lm2:20320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20320) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: document.lm2:20320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20320)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_54e4bbfa7ba0ab29).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_append_vector_packed_bit_uninit`](../../docs/core_catalog/bindings/document.lm2#L20516)

  **Call shape [`bson_append_vector_packed_bit_uninit`](../../docs/core_catalog/bindings/document.lm2#L20516):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_vector_packed_bit_uninit(input_bson input_key input_key_length input_element_count input_view_out)
  ```

  **C implementation:** [bson-vector.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=en#line-346)

  Source: [bson-vector.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-211) · [LMX adapter: document.lm2:20502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20502) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: document.lm2:20502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20502)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_aa68d0d4fb004f31).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_float32_const_view_init`](../../docs/core_catalog/bindings/document.lm2#L20651)

  **Call shape [`bson_vector_float32_const_view_init`](../../docs/core_catalog/bindings/document.lm2#L20651):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_const_view_init(input_view_out input_binary_data input_binary_data_len)
  ```

  **C implementation:** [bson-vector.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=en#line-139)

  Source: [bson-vector.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-146) · [LMX adapter: document.lm2:20641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20641)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fbae0889daf04f65).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_float32_view_init`](../../docs/core_catalog/bindings/document.lm2#L20691)

  **Call shape [`bson_vector_float32_view_init`](../../docs/core_catalog/bindings/document.lm2#L20691):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_view_init(input_view_out input_binary_data input_binary_data_len)
  ```

  **C implementation:** [bson-vector.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=en#line-121)

  Source: [bson-vector.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-142) · [LMX adapter: document.lm2:20682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20682)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a973af5d055014c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_int8_const_view_init`](../../docs/core_catalog/bindings/document.lm2#L20706)

  **Call shape [`bson_vector_int8_const_view_init`](../../docs/core_catalog/bindings/document.lm2#L20706):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_const_view_init(input_view_out input_binary_data input_binary_data_len)
  ```

  <a id="worked-capi_3d8c9848db716794"></a>
  **LMX example · `bson_vector_int8_const_view_init`**

  Record the answer from `bson_vector_int8_const_view_init` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := document\bson\mongo_c_driver\bson_vector_int8_const_view_init(view_out binary_data binary_data_len)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [bson-vector.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=en#line-101)

  Source: [bson-vector.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-137) · [LMX adapter: document.lm2:20696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20696)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3d8c9848db716794).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_int8_view_init`](../../docs/core_catalog/bindings/document.lm2#L20746)

  **Call shape [`bson_vector_int8_view_init`](../../docs/core_catalog/bindings/document.lm2#L20746):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_view_init(input_view_out input_binary_data input_binary_data_len)
  ```

  **C implementation:** [bson-vector.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=en#line-83)

  Source: [bson-vector.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-134) · [LMX adapter: document.lm2:20737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20737)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a86ca992f2b71f1b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_const_view_init`](../../docs/core_catalog/bindings/document.lm2#L20761)

  **Call shape [`bson_vector_packed_bit_const_view_init`](../../docs/core_catalog/bindings/document.lm2#L20761):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_const_view_init(input_view_out input_binary_data input_binary_data_len)
  ```

  **C implementation:** [bson-vector.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=en#line-179)

  Source: [bson-vector.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-156) · [LMX adapter: document.lm2:20751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20751)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6953c3b99a81e101).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_view_init`](../../docs/core_catalog/bindings/document.lm2#L20801)

  **Call shape [`bson_vector_packed_bit_view_init`](../../docs/core_catalog/bindings/document.lm2#L20801):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_view_init(input_view_out input_binary_data input_binary_data_len)
  ```

  **C implementation:** [bson-vector.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=en#line-159)

  Source: [bson-vector.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-151) · [LMX adapter: document.lm2:20792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20792)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2780fc8e44cb9b5f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Nested documents and arrays

| Arguments | Meaning and use |
| --- | --- |
| `bson` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `key`, `key_length` | Field name and its byte length; key_length accepts −1 for NUL-terminated text. dotkey is a descendant-search path, and first_exclude begins the excluded-key list for copying. |
| `child`, `value`, `array` | A value, prepared array/document or child document for a begin/end pair. Child is built in the parent’s storage and completed by the matching end operation. |

- [`document\bson\bson_append_array`](../../docs/core_catalog/bindings/document.lm2#L20392)

  **Call shape [`bson_append_array`](../../docs/core_catalog/bindings/document.lm2#L20392):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_array(input_bson input_key input_key_length input_array)
  ```

  **C implementation:** [bson.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-659)

  Source: [bson.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-592) · [LMX adapter: document.lm2:20381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20381) · [bson.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-583) · [LMX adapter: document.lm2:20381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20381)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c23578a4abd3540b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:592 (mongo_c_driver: bson_append_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-592) · [LMX adapter: document.lm2:20381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20381)

- [`document\bson\bson_append_array_begin`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_86d8096c51438810)

  **Call form `bson_append_array_begin`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bson.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-519)

  Source: [bson.h:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-846) · [LMX description: databases_mongo_c_driver.lmx:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1055) · [bson.h:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-825) · [LMX description: databases_mongo_c_driver.lmx:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1055)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_86d8096c51438810).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:846 (mongo_c_driver: bson_append_array_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-846) · [LMX description: databases_mongo_c_driver.lmx:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1055)

- [`document\bson\bson_append_array_builder_begin`](../../docs/core_catalog/bindings/document.lm2#L20443)

  **Upstream usage excerpt:**

  ```c
  {
     // bson_array_builder_t example ... begin
     bson_t parent = BSON_INITIALIZER;
     bson_array_builder_t *bab;

     bson_append_array_builder_begin(&parent, "foo", 3, &bab);
     bson_array_builder_append_int32(bab, 9);
     bson_array_builder_append_int32(bab, 8);
     bson_array_builder_append_int32(bab, 7);
     bson_append_array_builder_end(&parent, bab);

     char *str = bson_as_relaxed_extended_json(&parent, NULL);
     printf("%s\n", str); // Prints: { "foo" : [ 9, 8, 7 ] }
  ```

  Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`bson_append_array_builder_begin`](../../docs/core_catalog/bindings/document.lm2#L20443):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_array_builder_begin(input_bson input_key input_key_length input_child)
  ```

  **C implementation:** [bson.c:2854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2854)

  Source: [bson.h:1257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1257) · [LMX adapter: document.lm2:20430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20430) · [creating.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fcreating.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_de0321af91c5d9ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:1257 (mongo_c_driver: bson_append_array_builder_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1257) · [LMX adapter: document.lm2:20430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20430)

- [`document\bson\bson_append_array_builder_end`](../../docs/core_catalog/bindings/document.lm2#L20609)

  **Upstream usage excerpt:**

  ```c

  bson_append_array_builder_begin(&parent, "foo", 3, &bab);
  bson_array_builder_append_int32(bab, 9);
  bson_array_builder_append_int32(bab, 8);
  bson_array_builder_append_int32(bab, 7);
  bson_append_array_builder_end(&parent, bab);

  char *str = bson_as_relaxed_extended_json(&parent, NULL);
  printf("%s\n", str); // Prints: { "foo" : [ 9, 8, 7 ] }
  bson_free(str);

  bson_destroy(&parent);
  // bson_array_builder_t example ... end
  ```

  Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`bson_append_array_builder_end`](../../docs/core_catalog/bindings/document.lm2#L20609):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_array_builder_end(input_bson input_child)
  ```

  **C implementation:** [bson.c:2869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2869)

  Source: [bson.h:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1265) · [LMX adapter: document.lm2:20600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20600) · [creating.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fcreating.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fad70e7a6561a1c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:1265 (mongo_c_driver: bson_append_array_builder_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1265) · [LMX adapter: document.lm2:20600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20600)

- [`document\bson\bson_append_array_end`](../../docs/core_catalog/bindings/document.lm2#L21629)

  **Call shape [`bson_append_array_end`](../../docs/core_catalog/bindings/document.lm2#L21629):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_array_end(input_bson input_child)
  ```

  <a id="worked-capi_cee4358a3d95c185"></a>
  **LMX example · `bson_append_array_end`**

  Record the answer from `bson_append_array_end` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := document\bson\mongo_c_driver\bson_append_array_end(bson child)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [bson.c:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-561)

  Source: [bson.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-866) · [LMX adapter: document.lm2:21623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21623) · [bson.h:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-857) · [LMX adapter: document.lm2:21623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21623)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cee4358a3d95c185).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:866 (mongo_c_driver: bson_append_array_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-866) · [LMX adapter: document.lm2:21623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21623)

- [`document\bson\bson_append_array_unsafe_begin`](../../docs/core_catalog/bindings/document.lm2#L20267)

  **Call shape [`bson_append_array_unsafe_begin`](../../docs/core_catalog/bindings/document.lm2#L20267):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_array_unsafe_begin(input_bson input_key input_key_length input_child)
  ```

  **C implementation:** [bson.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-528)

  Source: [bson.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-851) · [LMX adapter: document.lm2:20254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20254) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: document.lm2:20254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20254)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_625e160f57c04665).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:851 (mongo_c_driver: bson_append_array_unsafe_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-851) · [LMX adapter: document.lm2:20254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20254)

- [`document\bson\bson_append_document`](../../docs/core_catalog/bindings/document.lm2#L20407)

  **Call shape [`bson_append_document`](../../docs/core_catalog/bindings/document.lm2#L20407):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_document(input_bson input_key input_key_length input_value)
  ```

  **C implementation:** [bson.c:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-1119)

  Source: [bson.h:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-774) · [LMX adapter: document.lm2:20396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20396) · [bson.h:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-764) · [LMX adapter: document.lm2:20396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20396)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_aa3cdd1915db9347).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:774 (mongo_c_driver: bson_append_document)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-774) · [LMX adapter: document.lm2:20396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20396)

- [`document\bson\bson_append_document_begin`](../../docs/core_catalog/bindings/document.lm2#L20275)

  **Upstream usage excerpt:**

  ```c
  {
     // bson_append_document_begin example ... begin
     bson_t parent = BSON_INITIALIZER;
     bson_t child;

     bson_append_document_begin(&parent, "foo", 3, &child);
     bson_append_int32(&child, "baz", 3, 1);
     bson_append_document_end(&parent, &child);

     char *str = bson_as_relaxed_extended_json(&parent, NULL);
     printf("%s\n", str); // Prints: { "foo" : { "baz" : 1 } }
     bson_free(str);

  ```

  Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`bson_append_document_begin`](../../docs/core_catalog/bindings/document.lm2#L20275):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_document_begin(input_bson input_key input_key_length input_child)
  ```

  **C implementation:** [bson.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-596)

  Source: [bson.h:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-799) · [LMX adapter: document.lm2:20254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20254) · [creating.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fcreating.c&lang=en#line-28)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d6e24f4e86509837).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:799 (mongo_c_driver: bson_append_document_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-799) · [LMX adapter: document.lm2:20254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20254)

- [`document\bson\bson_append_document_end`](../../docs/core_catalog/bindings/document.lm2#L21635)

  **Upstream usage excerpt:**

  ```c
  bson_t parent = BSON_INITIALIZER;
  bson_t child;

  bson_append_document_begin(&parent, "foo", 3, &child);
  bson_append_int32(&child, "baz", 3, 1);
  bson_append_document_end(&parent, &child);

  char *str = bson_as_relaxed_extended_json(&parent, NULL);
  printf("%s\n", str); // Prints: { "foo" : { "baz" : 1 } }
  bson_free(str);

  bson_destroy(&parent);
  // bson_append_document_begin example ... end
  ```

  Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`bson_append_document_end`](../../docs/core_catalog/bindings/document.lm2#L21635):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_document_end(input_bson input_child)
  ```

  **C implementation:** [bson.c:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-629)

  Source: [bson.h:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-817) · [LMX adapter: document.lm2:21623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21623) · [creating.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fcreating.c&lang=en#line-30)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_47cb74e6dc38adfb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:817 (mongo_c_driver: bson_append_document_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-817) · [LMX adapter: document.lm2:21623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21623)

### Scalar fields

| Arguments | Meaning and use |
| --- | --- |
| `bson`, `iter` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `key`, `key_length` | Field name and its byte length; key_length accepts −1 for NUL-terminated text. dotkey is a descendant-search path, and first_exclude begins the excluded-key list for copying. |
| `value`, `scope`, `iter` | A value, prepared array/document or child document for a begin/end pair. Child is built in the parent’s storage and completed by the matching end operation. |
| `length`, `binary`, `subtype`, `javascript`, `oid`, `regex`, `options`, `regex_length` | The chosen BSON type’s contents: binary data with subtype/length, ObjectId, regex/options or a timestamp with seconds and increment. |

- [`document\bson\bson_append_binary`](../../docs/core_catalog/bindings/document.lm2#L19989)

  **Call shape [`bson_append_binary`](../../docs/core_catalog/bindings/document.lm2#L19989):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_binary(input_bson input_key input_key_length input_subtype input_binary input_length)
  ```

  **C implementation:** [bson.c:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-804)

  Source: [bson.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-632) · [LMX adapter: document.lm2:19974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19974) · [bson.c:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-791)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3ad0c947acc27329).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:632 (mongo_c_driver: bson_append_binary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-632) · [LMX adapter: document.lm2:19974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19974)

- [`document\bson\bson_append_binary_uninit`](../../docs/core_catalog/bindings/document.lm2#L20010)

  **Call shape [`bson_append_binary_uninit`](../../docs/core_catalog/bindings/document.lm2#L20010):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_binary_uninit(input_bson input_key input_key_length input_subtype input_binary input_length)
  ```

  **C implementation:** [bson.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-844)

  Source: [bson.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-655) · [LMX adapter: document.lm2:19994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19994) · [bson.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-831)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_330949e13a7a6b60).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:655 (mongo_c_driver: bson_append_binary_uninit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-655) · [LMX adapter: document.lm2:19994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19994)

- [`document\bson\bson_append_bool`](../../docs/core_catalog/bindings/document.lm2#L20249)

  **Call shape [`bson_append_bool`](../../docs/core_catalog/bindings/document.lm2#L20249):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_bool(input_bson input_key input_key_length input_value)
  ```

  **C implementation:** [bson.c:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-879)

  Source: [bson.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-678) · [LMX adapter: document.lm2:20238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20238) · [bson.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-669) · [LMX adapter: document.lm2:20238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20238)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8da70cb5a688286d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:678 (mongo_c_driver: bson_append_bool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-678) · [LMX adapter: document.lm2:20238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20238)

- [`document\bson\bson_append_code`](../../docs/core_catalog/bindings/document.lm2#L20077)

  **Call shape [`bson_append_code`](../../docs/core_catalog/bindings/document.lm2#L20077):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_code(input_bson input_key input_key_length input_javascript)
  ```

  **C implementation:** [bson.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-931)

  Source: [bson.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-697) · [LMX adapter: document.lm2:20066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20066) · [bson.h:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-687) · [LMX adapter: document.lm2:20066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20066)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f7c39bdd1c4a3bcd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:697 (mongo_c_driver: bson_append_code)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-697) · [LMX adapter: document.lm2:20066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20066)

- [`document\bson\bson_append_code_with_scope`](../../docs/core_catalog/bindings/document.lm2#L20177)

  **Call shape [`bson_append_code_with_scope`](../../docs/core_catalog/bindings/document.lm2#L20177):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_code_with_scope(input_bson input_key input_key_length input_javascript input_scope)
  ```

  **C implementation:** [bson.c:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-984)

  Source: [bson.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-717) · [LMX adapter: document.lm2:20164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20164) · [bson.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-706) · [LMX adapter: document.lm2:20164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20164)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f634c5b11530df6e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:717 (mongo_c_driver: bson_append_code_with_scope)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-717) · [LMX adapter: document.lm2:20164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20164)

- [`document\bson\bson_append_date_time`](../../docs/core_catalog/bindings/document.lm2#L20225)

  **Call shape [`bson_append_date_time`](../../docs/core_catalog/bindings/document.lm2#L20225):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_date_time(input_bson input_key input_key_length input_value)
  ```

  **C implementation:** [bson.c:1695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-1695)

  Source: [bson.h:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1184) · [LMX adapter: document.lm2:20214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20214) · [bson.h:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1174) · [LMX adapter: document.lm2:20214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20214)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c58e7c8009ab340e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:1184 (mongo_c_driver: bson_append_date_time)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1184) · [LMX adapter: document.lm2:20214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20214)

- [`document\bson\bson_append_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L20159)

  **Call shape [`bson_append_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L20159):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_dbpointer(input_bson input_key input_key_length input_collection input_oid)
  ```

  **C implementation:** [bson.c:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-1057)

  Source: [bson.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-738) · [LMX adapter: document.lm2:20146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20146) · [bson.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-727) · [LMX adapter: document.lm2:20146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20146)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_300a3ab9d1679118).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:738 (mongo_c_driver: bson_append_dbpointer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-738) · [LMX adapter: document.lm2:20146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20146)

- [`document\bson\bson_append_decimal128`](../../docs/core_catalog/bindings/document.lm2#L20291)

  **Call shape [`bson_append_decimal128`](../../docs/core_catalog/bindings/document.lm2#L20291):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_decimal128(input_bson input_key input_key_length input_value)
  ```

  **C implementation:** [bson.c:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-1225)

  Source: [bson.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-916) · [LMX adapter: document.lm2:20280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20280) · [bson.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-907) · [LMX adapter: document.lm2:20280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20280)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_df6791738468562c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:916 (mongo_c_driver: bson_append_decimal128)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-916) · [LMX adapter: document.lm2:20280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20280)

- [`document\bson\bson_append_double`](../../docs/core_catalog/bindings/document.lm2#L20193)

  **Call shape [`bson_append_double`](../../docs/core_catalog/bindings/document.lm2#L20193):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_double(input_bson input_key input_key_length input_value)
  ```

  **C implementation:** [bson.c:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-1147)

  Source: [bson.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-755) · [LMX adapter: document.lm2:20182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20182) · [bson.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-747) · [LMX adapter: document.lm2:20182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20182)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8edbaaff940637db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:755 (mongo_c_driver: bson_append_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-755) · [LMX adapter: document.lm2:20182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20182)

- [`document\bson\bson_append_int32`](../../docs/core_catalog/bindings/document.lm2#L20209)

  **Upstream usage excerpt:**

  ```c
  // bson_append_document_begin example ... begin
  bson_t parent = BSON_INITIALIZER;
  bson_t child;

  bson_append_document_begin(&parent, "foo", 3, &child);
  bson_append_int32(&child, "baz", 3, 1);
  bson_append_document_end(&parent, &child);

  char *str = bson_as_relaxed_extended_json(&parent, NULL);
  printf("%s\n", str); // Prints: { "foo" : { "baz" : 1 } }
  bson_free(str);

  bson_destroy(&parent);
  ```

  Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`bson_append_int32`](../../docs/core_catalog/bindings/document.lm2#L20209):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_int32(input_bson input_key input_key_length input_value)
  ```

  **C implementation:** [bson.c:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-1173)

  Source: [bson.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-880) · [LMX adapter: document.lm2:20198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20198) · [creating.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fcreating.c&lang=en#line-29)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b7d22fef2ff1eebb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:880 (mongo_c_driver: bson_append_int32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-880) · [LMX adapter: document.lm2:20198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20198)

  <a id="scenario-more_data_bson_document"></a>
  **Build a BSON document locally**

  BSON stores document fields together with their binary types. Create a local document containing sensor name north and integer rate 42; these operations do not require a MongoDB server.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"

  BsonDocument:
      return: int
      run:
          @document\bson\mongo_c_driver\bson_t: sensorDocument := document\bson\bson_new()
          document\bson\mongo_c_driver\bson_iter_t: field
          uint32_t: length
          Standard\assert(sensorDocument != 0)
          Standard\assert(document\bson\bson_append_utf8(sensorDocument, "name", -1, "north", -1))
          Standard\assert(document\bson\bson_append_int32(sensorDocument, "rate", -1, 42))
          Standard\assert(document\bson\bson_iter_init_find(@field, sensorDocument, "rate") && document\bson\bson_iter_int32(@field) = 42)
          Standard\assert(document\bson\bson_iter_init_find(@field, sensorDocument, "name"))
          const: @char: name := document\bson\bson_iter_utf8(@field, @length)
          Standard\assert(length = 5 && Standard\strcmp(name, "north") = 0)
          document\bson\bson_destroy(sensorDocument)
          Standard\puts("BSON sensor north: rate 42")
          return: 0
  ```

  The iterator finds fields by name and returns the expected values. Its string belongs to the document and is read before bson_destroy.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_bson_document.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_bson_document.lm3&lang=en&ref=main#line-1)

- [`document\bson\bson_append_int64`](../../docs/core_catalog/bindings/document.lm2#L20233)

  **Call shape [`bson_append_int64`](../../docs/core_catalog/bindings/document.lm2#L20233):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_int64(input_bson input_key input_key_length input_value)
  ```

  **C implementation:** [bson.c:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-1199)

  Source: [bson.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-898) · [LMX adapter: document.lm2:20214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20214) · [bson.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-889) · [LMX adapter: document.lm2:20214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20214)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_27de59c4bff59954).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:898 (mongo_c_driver: bson_append_int64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-898) · [LMX adapter: document.lm2:20214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20214)

- [`document\bson\bson_append_iter`](../../docs/core_catalog/bindings/document.lm2#L20315)

  **Call shape [`bson_append_iter`](../../docs/core_catalog/bindings/document.lm2#L20315):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_iter(input_bson input_key input_key_length input_iter)
  ```

  **C implementation:** [bson.c:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-1254)

  Source: [bson.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-936) · [LMX adapter: document.lm2:20296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20296) · [bson.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-925) · [LMX adapter: document.lm2:20296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20296)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a954e29acf323b17).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:936 (mongo_c_driver: bson_append_iter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-936) · [LMX adapter: document.lm2:20296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20296)

- [`document\bson\bson_append_maxkey`](../../docs/core_catalog/bindings/document.lm2#L19941)

  **Call shape [`bson_append_maxkey`](../../docs/core_catalog/bindings/document.lm2#L19941):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_maxkey(input_bson input_key input_key_length)
  ```

  **C implementation:** [bson.c:1406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-1406)

  Source: [bson.h:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-976) · [LMX adapter: document.lm2:19932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19932) · [bson.h:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-965) · [LMX adapter: document.lm2:19932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19932)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c67e5c8b5e90430d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:976 (mongo_c_driver: bson_append_maxkey)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-976) · [LMX adapter: document.lm2:19932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19932)

- [`document\bson\bson_append_minkey`](../../docs/core_catalog/bindings/document.lm2#L19948)

  **Call shape [`bson_append_minkey`](../../docs/core_catalog/bindings/document.lm2#L19948):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_minkey(input_bson input_key input_key_length)
  ```

  **C implementation:** [bson.c:1429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-1429)

  Source: [bson.h:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-956) · [LMX adapter: document.lm2:19932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19932) · [bson.h:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-945) · [LMX adapter: document.lm2:19932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19932)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bc2917a06b1044d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:956 (mongo_c_driver: bson_append_minkey)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-956) · [LMX adapter: document.lm2:19932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19932)

- [`document\bson\bson_append_now_utc`](../../docs/core_catalog/bindings/document.lm2#L19955)

  **Call shape [`bson_append_now_utc`](../../docs/core_catalog/bindings/document.lm2#L19955):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_now_utc(input_bson input_key input_key_length)
  ```

  **C implementation:** [bson.c:1684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-1684)

  Source: [bson.h:1203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1203) · [LMX adapter: document.lm2:19932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19932) · [bson.h:1193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1193) · [LMX adapter: document.lm2:19932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19932)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5bcd1805661d4baf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:1203 (mongo_c_driver: bson_append_now_utc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1203) · [LMX adapter: document.lm2:19932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19932)

- [`document\bson\bson_append_null`](../../docs/core_catalog/bindings/document.lm2#L19962)

  **Call shape [`bson_append_null`](../../docs/core_catalog/bindings/document.lm2#L19962):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_null(input_bson input_key input_key_length)
  ```

  <a id="worked-capi_63bbe01d450d0ecc"></a>
  **LMX example · `bson_append_null`**

  Record the answer from `bson_append_null` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := document\bson\mongo_c_driver\bson_append_null(bson key key_length)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [bson.c:1452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-1452)

  Source: [bson.h:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-993) · [LMX adapter: document.lm2:19932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19932) · [bson.h:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-985) · [LMX adapter: document.lm2:19932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19932)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_63bbe01d450d0ecc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:993 (mongo_c_driver: bson_append_null)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-993) · [LMX adapter: document.lm2:19932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19932)

- [`document\bson\bson_append_oid`](../../docs/core_catalog/bindings/document.lm2#L20376)

  **Call shape [`bson_append_oid`](../../docs/core_catalog/bindings/document.lm2#L20376):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_oid(input_bson input_key input_key_length input_oid)
  ```

  **C implementation:** [bson.c:1475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-1475)

  Source: [bson.h:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1012) · [LMX adapter: document.lm2:20365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20365) · [bson.h:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1002) · [LMX adapter: document.lm2:20365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20365)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_61e61fba4f988619).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:1012 (mongo_c_driver: bson_append_oid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1012) · [LMX adapter: document.lm2:20365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20365)

- [`document\bson\bson_append_regex`](../../docs/core_catalog/bindings/document.lm2#L20094)

  **Call shape [`bson_append_regex`](../../docs/core_catalog/bindings/document.lm2#L20094):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_regex(input_bson input_key input_key_length input_regex input_options)
  ```

  **C implementation:** [bson.c:1500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-1500)

  Source: [bson.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1043) · [LMX adapter: document.lm2:20082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20082) · [bson.h:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1021) · [LMX adapter: document.lm2:20082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20082)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_105d417e6d8b9917).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:1043 (mongo_c_driver: bson_append_regex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1043) · [LMX adapter: document.lm2:20082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20082)

- [`document\bson\bson_append_regex_w_len`](../../docs/core_catalog/bindings/document.lm2#L20141)

  **Call shape [`bson_append_regex_w_len`](../../docs/core_catalog/bindings/document.lm2#L20141):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_regex_w_len(input_bson input_key input_key_length input_regex input_regex_length input_options)
  ```

  **C implementation:** [bson.c:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-1507)

  Source: [bson.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1076) · [LMX adapter: document.lm2:20126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20126) · [bson.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1052) · [LMX adapter: document.lm2:20126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20126)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_89d7d417518eb74e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:1076 (mongo_c_driver: bson_append_regex_w_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1076) · [LMX adapter: document.lm2:20126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20126)

- [`document\bson\bson_append_symbol`](../../docs/core_catalog/bindings/document.lm2#L20112)

  **Call shape [`bson_append_symbol`](../../docs/core_catalog/bindings/document.lm2#L20112):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_symbol(input_bson input_key input_key_length input_value input_length)
  ```

  **C implementation:** [bson.c:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-1598)

  Source: [bson.h:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1125) · [LMX adapter: document.lm2:20099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20099) · [bson.h:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1112) · [LMX adapter: document.lm2:20099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20099)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6b7cf28c01b0c486).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:1125 (mongo_c_driver: bson_append_symbol)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1125) · [LMX adapter: document.lm2:20099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20099)

- [`document\bson\bson_append_time_t`](../../docs/core_catalog/bindings/document.lm2#L20532)

  **Call shape [`bson_append_time_t`](../../docs/core_catalog/bindings/document.lm2#L20532):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_time_t(input_bson input_key input_key_length input_value)
  ```

  **C implementation:** [bson.c:1642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-1642)

  Source: [bson.h:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1146) · [LMX adapter: document.lm2:20521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20521) · [bson.h:1136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1136) · [LMX adapter: document.lm2:20521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20521)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1101fa6c2b752813).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:1146 (mongo_c_driver: bson_append_time_t)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1146) · [LMX adapter: document.lm2:20521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20521)

- [`document\bson\bson_append_timestamp`](../../docs/core_catalog/bindings/document.lm2#L20549)

  **Call shape [`bson_append_timestamp`](../../docs/core_catalog/bindings/document.lm2#L20549):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_timestamp(input_bson input_key input_key_length input_timestamp input_increment)
  ```

  **C implementation:** [bson.c:1658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-1658)

  Source: [bson.h:1227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1227) · [LMX adapter: document.lm2:20537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20537) · [bson.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1212) · [LMX adapter: document.lm2:20537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20537)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b7350d493cb882df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:1227 (mongo_c_driver: bson_append_timestamp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1227) · [LMX adapter: document.lm2:20537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20537)

- [`document\bson\bson_append_timeval`](../../docs/core_catalog/bindings/document.lm2#L20459)

  **Call shape [`bson_append_timeval`](../../docs/core_catalog/bindings/document.lm2#L20459):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_timeval(input_bson input_key input_key_length input_value)
  ```

  **C implementation:** [bson.c:1721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-1721)

  Source: [bson.h:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1165) · [LMX adapter: document.lm2:20448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20448) · [bson.h:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1155) · [LMX adapter: document.lm2:20448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20448)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f6491ebf4d5df973).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:1165 (mongo_c_driver: bson_append_timeval)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1165) · [LMX adapter: document.lm2:20448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20448)

- [`document\bson\bson_append_undefined`](../../docs/core_catalog/bindings/document.lm2#L19969)

  **Call shape [`bson_append_undefined`](../../docs/core_catalog/bindings/document.lm2#L19969):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_undefined(input_bson input_key input_key_length)
  ```

  **C implementation:** [bson.c:1735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-1735)

  Source: [bson.h:1246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1246) · [LMX adapter: document.lm2:19932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19932) · [bson.h:1236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1236) · [LMX adapter: document.lm2:19932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19932)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1396984c546e9f83).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:1246 (mongo_c_driver: bson_append_undefined)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1246) · [LMX adapter: document.lm2:19932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19932)

- [`document\bson\bson_append_utf8`](../../docs/core_catalog/bindings/document.lm2#L20121)

  **Call shape [`bson_append_utf8`](../../docs/core_catalog/bindings/document.lm2#L20121):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_utf8(input_bson input_key input_key_length input_value input_length)
  ```

  **C implementation:** [bson.c:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-1554)

  Source: [bson.h:1101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1101) · [LMX adapter: document.lm2:20099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20099) · [bson.h:1087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1087) · [LMX adapter: document.lm2:20099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20099)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3c3e48fd6b2411ba).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:1101 (mongo_c_driver: bson_append_utf8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1101) · [LMX adapter: document.lm2:20099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20099)

- [`document\bson\bson_append_value`](../../docs/core_catalog/bindings/document.lm2#L20425)

  **Call shape [`bson_append_value`](../../docs/core_catalog/bindings/document.lm2#L20425):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_value(input_bson input_key input_key_length input_value)
  ```

  **C implementation:** [bson.c:1758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-1758)

  Source: [bson.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-572) · [LMX adapter: document.lm2:20412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20412) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: document.lm2:20412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20412)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1621ff04bb3e4191).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:572 (mongo_c_driver: bson_append_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-572) · [LMX adapter: document.lm2:20412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20412)

### Creating and copying documents

| Arguments | Meaning and use |
| --- | --- |
| `bson`, `iter`, `b`, `context` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `key`, `keylen`, `first_exclude` | Field name and its byte length; key_length accepts −1 for NUL-terminated text. dotkey is a descendant-search path, and first_exclude begins the excluded-key list for copying. |
| `data`, `src`, `dst`, `length`, `buf`, `str`, `len`, `size` | Source document/bytes, copy destination, length or requested capacity. Steal operations transfer buffer ownership; a view over external memory does not take ownership of it. |
| `error`, `allow_multiple`, `fd`, `close_on_destroy`, `realloc_func`, `realloc_func_ctx`, `flags`, `mode` | Read/JSON-output mode, length limit, diagnostics and memory callbacks. close_on_destroy controls whether destroying the reader closes its file descriptor. |

- [`document\bson\bson_concat`](../../docs/core_catalog/bindings/document.lm2#L20623)

  **Call shape [`bson_concat`](../../docs/core_catalog/bindings/document.lm2#L20623):**

  ```lm2
  document\bson\mongo_c_driver\bson_concat(input_dst input_src)
  ```

  **C implementation:** [bson.c:2521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2521)

  Source: [bson.h:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1254) · [LMX adapter: document.lm2:20614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20614) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: document.lm2:20614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20614)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e1e41ec2f3b71a76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:1254 (mongo_c_driver: bson_concat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-1254) · [LMX adapter: document.lm2:20614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20614)

- [`document\bson\bson_context_new`](../../docs/core_catalog/bindings/document.lm2#L18020)

  **Call shape [`bson_context_new`](../../docs/core_catalog/bindings/document.lm2#L18020):**

  ```lm2
  document\bson\mongo_c_driver\bson_context_new(input_flags)
  ```

  **C implementation:** [bson-context.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-context.c&lang=en#line-312)

  Source: [bson-context.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-context.h&lang=en#line-44) · [LMX adapter: document.lm2:18014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18014) · [bson-context.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-context.h&lang=en#line-34) · [LMX adapter: document.lm2:18014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18014)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_15b47c35928adc47).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_copy`](../../docs/core_catalog/bindings/document.lm2#L22019)

  **Call shape [`bson_copy`](../../docs/core_catalog/bindings/document.lm2#L22019):**

  ```lm2
  document\bson\mongo_c_driver\bson_copy(input_bson)
  ```

  **C implementation:** [bson.c:2067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2067)

  Source: [bson.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-277) · [LMX adapter: document.lm2:22014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22014) · [bson.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-269) · [LMX adapter: document.lm2:22014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22014)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6d6edaad2cc5578a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:277 (mongo_c_driver: bson_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-277) · [LMX adapter: document.lm2:22014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22014)

- [`document\bson\bson_copy_to`](../../docs/core_catalog/bindings/document.lm2#L21168)

  **Call shape [`bson_copy_to`](../../docs/core_catalog/bindings/document.lm2#L21168):**

  ```lm2
  document\bson\mongo_c_driver\bson_copy_to(input_src input_dst)
  ```

  **C implementation:** [bson.c:2079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2079)

  Source: [bson.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-288) · [LMX adapter: document.lm2:21162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21162) · [bson.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-283) · [LMX adapter: document.lm2:21162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21162)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_02d546972639ecc3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:288 (mongo_c_driver: bson_copy_to)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-288) · [LMX adapter: document.lm2:21162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21162)

- [`document\bson\bson_copy_to_excluding_noinit`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_41cb49475db49c0b)

  **Call form `bson_copy_to_excluding_noinit`:** variadic arguments require a finite typed specialization

  **C implementation:** [bson.c:2159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2159)

  Source: [bson.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-299) · [LMX description: databases_mongo_c_driver.lmx:1160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1160) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX description: databases_mongo_c_driver.lmx:1160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1160)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_41cb49475db49c0b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:299 (mongo_c_driver: bson_copy_to_excluding_noinit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-299) · [LMX description: databases_mongo_c_driver.lmx:1160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1160)

- [`document\bson\bson_copy_to_excluding_noinit_va`](../../docs/core_catalog/bindings/document.lm2#L21185)

  **Call shape [`bson_copy_to_excluding_noinit_va`](../../docs/core_catalog/bindings/document.lm2#L21185):**

  ```lm2
  document\bson\mongo_c_driver\bson_copy_to_excluding_noinit_va(input_src input_dst input_first_exclude input_args)
  ```

  **C implementation:** [bson.c:2137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2137)

  Source: [bson.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-302) · [LMX adapter: document.lm2:21173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21173) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: document.lm2:21173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21173)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1b474b647316e458).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:302 (mongo_c_driver: bson_copy_to_excluding_noinit_va)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-302) · [LMX adapter: document.lm2:21173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21173)

- [`document\bson\bson_init`](../../docs/core_catalog/bindings/document.lm2#L21614)

  **Upstream usage excerpt:**

  ```c
     return EXIT_FAILURE;
  }

  mongoc_client_set_error_api(client, 2);

  bson_init(&query);
  collection = mongoc_client_get_collection(client, "test", collection_name);
  cursor = mongoc_collection_find_with_opts(collection,
                                            &query,
                                            NULL,  /* additional options */
                                            NULL); /* read prefs, NULL for default */

  while (mongoc_cursor_next(cursor, &doc)) {
  ```

  Use an isolated MongoDB instance with no TLS or SCRAM requirement. Supply its address on the command line. Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`bson_init`](../../docs/core_catalog/bindings/document.lm2#L21614):**

  ```lm2
  document\bson\mongo_c_driver\bson_init(input_b)
  ```

  **C implementation:** [bson.c:1857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-1857)

  Source: [bson.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-205) · [LMX adapter: document.lm2:21610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21610) · [example-client.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=en#line-50)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ae4425d06b4845ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:205 (mongo_c_driver: bson_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-205) · [LMX adapter: document.lm2:21610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21610)

- [`document\bson\bson_init_from_json`](../../docs/core_catalog/bindings/document.lm2#L20567)

  **Call shape [`bson_init_from_json`](../../docs/core_catalog/bindings/document.lm2#L20567):**

  ```lm2
  document\bson\mongo_c_driver\bson_init_from_json(input_bson input_data input_len input_error)
  ```

  **C implementation:** [bson-json.c:2304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=en#line-2304)

  Source: [bson.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-172) · [LMX adapter: document.lm2:20554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20554) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: document.lm2:20554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20554)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2c7158b64156023a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:172 (mongo_c_driver: bson_init_from_json)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-172) · [LMX adapter: document.lm2:20554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20554)

- [`document\bson\bson_init_static`](../../docs/core_catalog/bindings/document.lm2#L20581)

  **Call shape [`bson_init_static`](../../docs/core_catalog/bindings/document.lm2#L20581):**

  ```lm2
  document\bson\mongo_c_driver\bson_init_static(input_b input_data input_length)
  ```

  **C implementation:** [bson.c:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-1893)

  Source: [bson.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-188) · [LMX adapter: document.lm2:20572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20572) · [bson.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-177) · [LMX adapter: document.lm2:20572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20572)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_589e61fe26ab993e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:188 (mongo_c_driver: bson_init_static)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-188) · [LMX adapter: document.lm2:20572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20572)

- [`document\bson\bson_iter_init`](../../docs/core_catalog/bindings/document.lm2#L19741)

  **Call shape [`bson_iter_init`](../../docs/core_catalog/bindings/document.lm2#L19741):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_init(input_iter input_bson)
  ```

  **C implementation:** [bson-iter.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-47)

  Source: [bson-iter.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-199) · [LMX adapter: document.lm2:19732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19732) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: document.lm2:19732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19732)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_23b0d6b6bba5c325).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_init_find`](../../docs/core_catalog/bindings/document.lm2#L19756)

  **Call shape [`bson_iter_init_find`](../../docs/core_catalog/bindings/document.lm2#L19756):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_init_find(input_iter input_bson input_key)
  ```

  **C implementation:** [bson-iter.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-206)

  Source: [bson-iter.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-206) · [LMX adapter: document.lm2:19746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19746) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: document.lm2:19746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19746)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_dfabb47221468d98).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_init_find_case`](../../docs/core_catalog/bindings/document.lm2#L19764)

  **Call shape [`bson_iter_init_find_case`](../../docs/core_catalog/bindings/document.lm2#L19764):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_init_find_case(input_iter input_bson input_key)
  ```

  **C implementation:** [bson-iter.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-266)

  Source: [bson-iter.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-214) · [LMX adapter: document.lm2:19746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19746) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: document.lm2:19746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19746)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a3393611f1c77b20).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_init_find_w_len`](../../docs/core_catalog/bindings/document.lm2#L19781)

  **Call shape [`bson_iter_init_find_w_len`](../../docs/core_catalog/bindings/document.lm2#L19781):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_init_find_w_len(input_iter input_bson input_key input_keylen)
  ```

  **C implementation:** [bson-iter.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-236)

  Source: [bson-iter.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-210) · [LMX adapter: document.lm2:19769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19769) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: document.lm2:19769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19769)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e6b6c17efdea6aa4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_init_from_data`](../../docs/core_catalog/bindings/document.lm2#L19629)

  **Call shape [`bson_iter_init_from_data`](../../docs/core_catalog/bindings/document.lm2#L19629):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_init_from_data(input_iter input_data input_length)
  ```

  **C implementation:** [bson-iter.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-92)

  Source: [bson-iter.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-202) · [LMX adapter: document.lm2:19619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19619) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:19619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19619)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e2ba4bb5af7ba8ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_init_from_data_at_offset`](../../docs/core_catalog/bindings/document.lm2#L19647)

  **Call shape [`bson_iter_init_from_data_at_offset`](../../docs/core_catalog/bindings/document.lm2#L19647):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_init_from_data_at_offset(input_iter input_data input_length input_offset input_keylen)
  ```

  **C implementation:** [bson-iter.c:2590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-2590)

  Source: [bson-iter.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-217) · [LMX adapter: document.lm2:19634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19634) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:19634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19634)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f70a5d2e3f2c8168).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_json_data_reader_new`](../../docs/core_catalog/bindings/document.lm2#L19111)

  **Call shape [`bson_json_data_reader_new`](../../docs/core_catalog/bindings/document.lm2#L19111):**

  ```lm2
  document\bson\mongo_c_driver\bson_json_data_reader_new(input_allow_multiple input_size)
  ```

  **C implementation:** [bson-json.c:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=en#line-2247)

  Source: [bson-json.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.h&lang=en#line-83) · [LMX adapter: document.lm2:19103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19103)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9c9d0d4a3d5d23f4).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_json_opts_new`](../../docs/core_catalog/bindings/document.lm2#L18687)

  **Call shape [`bson_json_opts_new`](../../docs/core_catalog/bindings/document.lm2#L18687):**

  ```lm2
  document\bson\mongo_c_driver\bson_json_opts_new(input_mode input_max_len)
  ```

  **C implementation:** [bson-json.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=en#line-404)

  Source: [bson-json.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.h&lang=en#line-61) · [LMX adapter: document.lm2:18680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18680)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_81c7113963f9adf9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_json_reader_new`](../../docs/core_catalog/bindings/document.lm2#L19129)

  **Call shape [`bson_json_reader_new`](../../docs/core_catalog/bindings/document.lm2#L19129):**

  ```lm2
  document\bson\mongo_c_driver\bson_json_reader_new(input_data input_cb input_dcb input_allow_multiple input_buf_size)
  ```

  **C implementation:** [bson-json.c:2133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=en#line-2133)

  Source: [bson-json.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.h&lang=en#line-72) · [LMX adapter: document.lm2:19116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19116) · [bson-json.c:2136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=en#line-2136)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a3b19f2dcdbc3344).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_json_reader_new_from_fd`](../../docs/core_catalog/bindings/document.lm2#L19073)

  **Call shape [`bson_json_reader_new_from_fd`](../../docs/core_catalog/bindings/document.lm2#L19073):**

  ```lm2
  document\bson\mongo_c_driver\bson_json_reader_new_from_fd(input_fd input_close_on_destroy)
  ```

  **C implementation:** [bson-json.c:2382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=en#line-2382)

  Source: [bson-json.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.h&lang=en#line-75) · [LMX adapter: document.lm2:19066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19066)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1b688ec52799faf5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_json_reader_new_from_file`](../../docs/core_catalog/bindings/document.lm2#L18934)

  **Call shape [`bson_json_reader_new_from_file`](../../docs/core_catalog/bindings/document.lm2#L18934):**

  ```lm2
  document\bson\mongo_c_driver\bson_json_reader_new_from_file(input_filename input_error)
  ```

  **C implementation:** [bson-json.c:2399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=en#line-2399)

  Source: [bson-json.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.h&lang=en#line-77) · [LMX adapter: document.lm2:18926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18926) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: document.lm2:18926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18926)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6fea08e9ed8f0a7a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_new`](../../docs/core_catalog/bindings/document.lm2#L21440)

  bson_new:

  **Result:** A newly allocated bson_t that should be freed with bson_destroy().

  **Call shape [`bson_new`](../../docs/core_catalog/bindings/document.lm2#L21440):**

  ```lm2
  document\bson\mongo_c_driver\bson_new()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Allocates a new bson_t structure. Call the various bson_append_*()
  functions to add fields to the bson. You can iterate the bson_t at any
  time using a bson_iter_t and bson_iter_init().

  </details>

  **C implementation:** [bson.c:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-1931)

  Source: [bson.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-155) · [LMX adapter: document.lm2:21433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21433) · [bson.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-164) · [LMX adapter: document.lm2:21433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21433)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_16f0a1130b980983).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:164 (mongo_c_driver: bson_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-164) · [LMX adapter: document.lm2:21433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21433)

- [`document\bson\bson_new_from_buffer`](../../docs/core_catalog/bindings/document.lm2#L21273)

  **Call shape [`bson_new_from_buffer`](../../docs/core_catalog/bindings/document.lm2#L21273):**

  ```lm2
  document\bson\mongo_c_driver\bson_new_from_buffer(input_buf input_buf_len input_realloc_func input_realloc_func_ctx)
  ```

  **C implementation:** [bson.c:2016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2016)

  Source: [bson.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-251) · [LMX adapter: document.lm2:21262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21262) · [bson.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-239) · [LMX adapter: document.lm2:21262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21262)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d3d4812aa711dd62).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:251 (mongo_c_driver: bson_new_from_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-251) · [LMX adapter: document.lm2:21262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21262)

- [`document\bson\bson_new_from_data`](../../docs/core_catalog/bindings/document.lm2#L19061)

  **Call shape [`bson_new_from_data`](../../docs/core_catalog/bindings/document.lm2#L19061):**

  ```lm2
  document\bson\mongo_c_driver\bson_new_from_data(input_data input_length)
  ```

  **C implementation:** [bson.c:1991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-1991)

  Source: [bson.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-234) · [LMX adapter: document.lm2:19054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19054) · [bson.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-223) · [LMX adapter: document.lm2:19054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19054)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f3e1e2a499113a02).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:234 (mongo_c_driver: bson_new_from_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-234) · [LMX adapter: document.lm2:19054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19054)

- [`document\bson\bson_new_from_json`](../../docs/core_catalog/bindings/document.lm2#L19038)

  **Call shape [`bson_new_from_json`](../../docs/core_catalog/bindings/document.lm2#L19038):**

  ```lm2
  document\bson\mongo_c_driver\bson_new_from_json(input_data input_len input_error)
  ```

  **C implementation:** [bson-json.c:2270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=en#line-2270)

  Source: [bson.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-168) · [LMX adapter: document.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19028) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: document.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19028)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c49ec1d0553b01ab).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:168 (mongo_c_driver: bson_new_from_json)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-168) · [LMX adapter: document.lm2:19028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19028)

- [`document\bson\bson_oid_copy`](../../docs/core_catalog/bindings/document.lm2#L21092)

  **Call shape [`bson_oid_copy`](../../docs/core_catalog/bindings/document.lm2#L21092):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_copy(input_src input_dst)
  ```

  **C implementation:** [bson-oid.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.c&lang=en#line-213)

  Source: [bson-oid.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-38) · [LMX adapter: document.lm2:21086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21086)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6ec278566a2052c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_copy_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21101)

  bson_oid_copy_unsafe:

  **Call shape [`bson_oid_copy_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21101):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_copy_unsafe(input_src input_dst)
  ```

  **Implementation in header:** [bson-oid.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-135) · [LMX adapter: document.lm2:21086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21086)

  Source: [bson-oid.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-124) · [LMX adapter: document.lm2:21086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21086) · [bson-oid.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-135) · [LMX adapter: document.lm2:21086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21086)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6407199d4da10429).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_init`](../../docs/core_catalog/bindings/document.lm2#L19893)

  **Call shape [`bson_oid_init`](../../docs/core_catalog/bindings/document.lm2#L19893):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_init(input_oid input_context)
  ```

  **C implementation:** [bson-oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.c&lang=en#line-82)

  Source: [bson-oid.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-48) · [LMX adapter: document.lm2:19887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19887)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c3298f1f82d38e15).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_init_from_data`](../../docs/core_catalog/bindings/document.lm2#L19882)

  **Call shape [`bson_oid_init_from_data`](../../docs/core_catalog/bindings/document.lm2#L19882):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_init_from_data(input_oid input_data)
  ```

  **C implementation:** [bson-oid.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.c&lang=en#line-103)

  Source: [bson-oid.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-50) · [LMX adapter: document.lm2:19876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19876)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c65b565aad2600a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_init_from_string`](../../docs/core_catalog/bindings/document.lm2#L19861)

  **Call shape [`bson_oid_init_from_string`](../../docs/core_catalog/bindings/document.lm2#L19861):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_init_from_string(input_oid input_str)
  ```

  **C implementation:** [bson-oid.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.c&lang=en#line-114)

  Source: [bson-oid.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-52) · [LMX adapter: document.lm2:19855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19855)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_66c67186ced119db).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_init_from_string_unsafe`](../../docs/core_catalog/bindings/document.lm2#L19871)

  bson_oid_init_from_string_unsafe:

  **Call shape [`bson_oid_init_from_string_unsafe`](../../docs/core_catalog/bindings/document.lm2#L19871):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_init_from_string_unsafe(input_oid input_str)
  ```

  **Implementation in header:** [bson-oid.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-211) · [LMX adapter: document.lm2:19855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19855)

  Source: [bson-oid.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-199) · [LMX adapter: document.lm2:19855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19855) · [bson-oid.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-211) · [LMX adapter: document.lm2:19855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19855)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3ec5b41843bf1303).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_reader_new_from_data`](../../docs/core_catalog/bindings/document.lm2#L19050)

  **Call shape [`bson_reader_new_from_data`](../../docs/core_catalog/bindings/document.lm2#L19050):**

  ```lm2
  document\bson\mongo_c_driver\bson_reader_new_from_data(input_data input_length)
  ```

  **C implementation:** [bson-reader.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=en#line-521)

  Source: [bson-reader.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.h&lang=en#line-97) · [LMX adapter: document.lm2:19043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19043) · [bson-reader.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=en#line-507)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c379ca0372ff8292).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_reader_new_from_fd`](../../docs/core_catalog/bindings/document.lm2#L19084)

  **Call shape [`bson_reader_new_from_fd`](../../docs/core_catalog/bindings/document.lm2#L19084):**

  ```lm2
  document\bson\mongo_c_driver\bson_reader_new_from_fd(input_fd input_close_on_destroy)
  ```

  **C implementation:** [bson-reader.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=en#line-292)

  Source: [bson-reader.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.h&lang=en#line-93) · [LMX adapter: document.lm2:19077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19077) · [bson-reader.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=en#line-279)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ea83eae1a7083409).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_reader_new_from_file`](../../docs/core_catalog/bindings/document.lm2#L18946)

  **Call shape [`bson_reader_new_from_file`](../../docs/core_catalog/bindings/document.lm2#L18946):**

  ```lm2
  document\bson\mongo_c_driver\bson_reader_new_from_file(input_path input_error)
  ```

  **C implementation:** [bson-reader.c:768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=en#line-768)

  Source: [bson-reader.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.h&lang=en#line-95) · [LMX adapter: document.lm2:18938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18938) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX adapter: document.lm2:18938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18938)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_61e6cd9a1a795d41).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_reader_new_from_handle`](../../docs/core_catalog/bindings/document.lm2#L19147)

  --------------------------------------------------------------------------

  **Result:** A newly allocated bson_reader_t if successful, otherwise NULL.
  Free the successful result with bson_reader_destroy().

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`bson_reader_new_from_handle`](../../docs/core_catalog/bindings/document.lm2#L19147):**

  ```lm2
  document\bson\mongo_c_driver\bson_reader_new_from_handle(input_handle input_rf input_df)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bson_reader_new_from_handle --

  Allocates and initializes a new bson_reader_t using the opaque
  handle provided.

  Parameters:

  </details>

  **C implementation:** [bson-reader.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=en#line-163)

  Source: [bson-reader.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=en#line-139) · [bson-reader.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.h&lang=en#line-91) · [LMX adapter: document.lm2:19134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19134)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9a5ed374b45c27d0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_reinit`](../../docs/core_catalog/bindings/document.lm2#L21619)

  **Call shape [`bson_reinit`](../../docs/core_catalog/bindings/document.lm2#L21619):**

  ```lm2
  document\bson\mongo_c_driver\bson_reinit(input_b)
  ```

  **C implementation:** [bson.c:1874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-1874)

  Source: [bson.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-218) · [LMX adapter: document.lm2:21610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21610) · [bson.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-210) · [LMX adapter: document.lm2:21610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21610)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_dac63a2d3e95552e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:218 (mongo_c_driver: bson_reinit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-218) · [LMX adapter: document.lm2:21610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21610)

- [`document\bson\bson_sized_new`](../../docs/core_catalog/bindings/document.lm2#L22122)

  **Call shape [`bson_sized_new`](../../docs/core_catalog/bindings/document.lm2#L22122):**

  ```lm2
  document\bson\mongo_c_driver\bson_sized_new(input_size)
  ```

  <a id="worked-capi_3e2380ee66efd6c6"></a>
  **LMX example · `bson_sized_new`**

  Save the address returned by `bson_sized_new` and check it before accessing the data.

  ```lm2
  @document\bson\mongo_c_driver\bson_t: address := document\bson\mongo_c_driver\bson_sized_new(size)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [bson.c:1952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-1952)

  Source: [bson.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-264) · [LMX adapter: document.lm2:22117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22117) · [bson.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-256) · [LMX adapter: document.lm2:22117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22117)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3e2380ee66efd6c6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:264 (mongo_c_driver: bson_sized_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-264) · [LMX adapter: document.lm2:22117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22117)

- [`document\bson\bson_value_copy`](../../docs/core_catalog/bindings/document.lm2#L21257)

  **Call shape [`bson_value_copy`](../../docs/core_catalog/bindings/document.lm2#L21257):**

  ```lm2
  document\bson\mongo_c_driver\bson_value_copy(input_src input_dst)
  ```

  **C implementation:** [bson-value.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-value.c&lang=en#line-29)

  Source: [bson-value.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-value.h&lang=en#line-32) · [LMX adapter: document.lm2:21249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21249) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-263) · [LMX adapter: document.lm2:21249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21249)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7ff4cbfd50dee2fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_writer_new`](../../docs/core_catalog/bindings/document.lm2#L21291)

  **Call shape [`bson_writer_new`](../../docs/core_catalog/bindings/document.lm2#L21291):**

  ```lm2
  document\bson\mongo_c_driver\bson_writer_new(input_buf input_buflen input_offset input_realloc_func input_realloc_func_ctx)
  ```

  **C implementation:** [bson-writer.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.c&lang=en#line-62)

  Source: [bson-writer.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.h&lang=en#line-43) · [LMX adapter: document.lm2:21278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21278) · [bson-writer.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bc74c9a6aa814cf5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

<a id="purpose-values"></a>
## Values and conversions

OID, Decimal128, strings and vectors have distinct representations. Extended JSON converts BSON to text with a selected level of type preservation.

### JSON representation and document reading

| Arguments | Meaning and use |
| --- | --- |
| `bson`, `reader` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `length`, `data`, `len` | Source document/bytes, copy destination, length or requested capacity. Steal operations transfer buffer ownership; a view over external memory does not take ownership of it. |
| `opts`, `error` | Read/JSON-output mode, length limit, diagnostics and memory callbacks. close_on_destroy controls whether destroying the reader closes its file descriptor. |

- [`document\bson\bson_array_as_canonical_extended_json`](../../docs/core_catalog/bindings/document.lm2#L21198)

  **Call shape [`bson_array_as_canonical_extended_json`](../../docs/core_catalog/bindings/document.lm2#L21198):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_as_canonical_extended_json(input_bson input_length)
  ```

  **C implementation:** [bson.c:2477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2477)

  Source: [bson.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-551) · [LMX adapter: document.lm2:21190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21190) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: document.lm2:21190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21190)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_385f84f4905aff9d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:551 (mongo_c_driver: bson_array_as_canonical_extended_json)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-551) · [LMX adapter: document.lm2:21190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21190)

- [`document\bson\bson_array_as_legacy_extended_json`](../../docs/core_catalog/bindings/document.lm2#L21205)

  **Call shape [`bson_array_as_legacy_extended_json`](../../docs/core_catalog/bindings/document.lm2#L21205):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_as_legacy_extended_json(input_bson input_length)
  ```

  **C implementation:** [bson.c:2461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2461)

  Source: [bson.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-541) · [LMX adapter: document.lm2:21190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21190) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: document.lm2:21190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21190)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3af1ad69afeff830).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:541 (mongo_c_driver: bson_array_as_legacy_extended_json)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-541) · [LMX adapter: document.lm2:21190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21190)

- [`document\bson\bson_array_as_relaxed_extended_json`](../../docs/core_catalog/bindings/document.lm2#L21212)

  **Upstream usage excerpt:**

  ```c
     bson_array_builder_append_int32(bab, 9);
     bson_array_builder_append_int32(bab, 8);
     bson_array_builder_append_int32(bab, 7);
     bson_array_builder_build(bab, &out);

     char *str = bson_array_as_relaxed_extended_json(&out, NULL);
     printf("%s\n", str); // Prints: [ 9, 8, 7 ]
     bson_free(str);

     bson_array_builder_destroy(bab);
     // bson_array_builder_t top-level example ... end
  }

  ```

  Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`bson_array_as_relaxed_extended_json`](../../docs/core_catalog/bindings/document.lm2#L21212):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_as_relaxed_extended_json(input_bson input_length)
  ```

  **C implementation:** [bson.c:2469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2469)

  Source: [bson.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-546) · [LMX adapter: document.lm2:21190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21190) · [creating.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fcreating.c&lang=en#line-69)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_46846cb1066ea3a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:546 (mongo_c_driver: bson_array_as_relaxed_extended_json)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-546) · [LMX adapter: document.lm2:21190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21190)

- [`document\bson\bson_as_canonical_extended_json`](../../docs/core_catalog/bindings/document.lm2#L21218)

  **Upstream usage excerpt:**

  ```c
  {
     bson_t *b;
     char *j;

     b = BCON_NEW("hello", BCON_UTF8("bson!"));
     j = bson_as_canonical_extended_json(b, NULL);
     printf("%s\n", j);

     bson_free(j);
     bson_destroy(b);

     return 0;
  }
  ```

  Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`bson_as_canonical_extended_json`](../../docs/core_catalog/bindings/document.lm2#L21218):**

  ```lm2
  document\bson\mongo_c_driver\bson_as_canonical_extended_json(input_bson input_length)
  ```

  **C implementation:** [bson.c:2437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2437)

  Source: [bson.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-496) · [LMX adapter: document.lm2:21190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21190) · [hello_bson.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fhello_bson.c&lang=en#line-28)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_25d289b90608df01).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:496 (mongo_c_driver: bson_as_canonical_extended_json)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-496) · [LMX adapter: document.lm2:21190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21190)

- [`document\bson\bson_as_json_with_opts`](../../docs/core_catalog/bindings/document.lm2#L21244)

  **Call shape [`bson_as_json_with_opts`](../../docs/core_catalog/bindings/document.lm2#L21244):**

  ```lm2
  document\bson\mongo_c_driver\bson_as_json_with_opts(input_bson input_length input_opts)
  ```

  **C implementation:** [bson.c:2400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2400)

  Source: [bson.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-474) · [LMX adapter: document.lm2:21235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21235) · [bson.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-456) · [LMX adapter: document.lm2:21235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21235)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a7a3d7dfe32787d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:474 (mongo_c_driver: bson_as_json_with_opts)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-474) · [LMX adapter: document.lm2:21235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21235)

- [`document\bson\bson_as_legacy_extended_json`](../../docs/core_catalog/bindings/document.lm2#L21224)

  **Call shape [`bson_as_legacy_extended_json`](../../docs/core_catalog/bindings/document.lm2#L21224):**

  ```lm2
  document\bson\mongo_c_driver\bson_as_legacy_extended_json(input_bson input_length)
  ```

  **C implementation:** [bson.c:2445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2445)

  Source: [bson.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-514) · [LMX adapter: document.lm2:21190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21190) · [bson.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-501) · [LMX adapter: document.lm2:21190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21190)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fcd89a35c82a6e88).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:514 (mongo_c_driver: bson_as_legacy_extended_json)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-514) · [LMX adapter: document.lm2:21190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21190)

- [`document\bson\bson_as_relaxed_extended_json`](../../docs/core_catalog/bindings/document.lm2#L21230)

  **Upstream usage excerpt:**

  ```c

     bson_append_document_begin(&parent, "foo", 3, &child);
     bson_append_int32(&child, "baz", 3, 1);
     bson_append_document_end(&parent, &child);

     char *str = bson_as_relaxed_extended_json(&parent, NULL);
     printf("%s\n", str); // Prints: { "foo" : { "baz" : 1 } }
     bson_free(str);

     bson_destroy(&parent);
     // bson_append_document_begin example ... end
  }

  ```

  Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`bson_as_relaxed_extended_json`](../../docs/core_catalog/bindings/document.lm2#L21230):**

  ```lm2
  document\bson\mongo_c_driver\bson_as_relaxed_extended_json(input_bson input_length)
  ```

  **C implementation:** [bson.c:2453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2453)

  Source: [bson.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-536) · [LMX adapter: document.lm2:21190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21190) · [creating.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fcreating.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_052eae64cf706020).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:536 (mongo_c_driver: bson_as_relaxed_extended_json)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-536) · [LMX adapter: document.lm2:21190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21190)

- [`document\bson\bson_json_data_reader_ingest`](../../docs/core_catalog/bindings/document.lm2#L19834)

  **Call shape [`bson_json_data_reader_ingest`](../../docs/core_catalog/bindings/document.lm2#L19834):**

  ```lm2
  document\bson\mongo_c_driver\bson_json_data_reader_ingest(input_reader input_data input_len)
  ```

  **C implementation:** [bson-json.c:2257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=en#line-2257)

  Source: [bson-json.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.h&lang=en#line-85) · [LMX adapter: document.lm2:19826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19826)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5b51aa55706d94dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_json_opts_destroy`](../../docs/core_catalog/bindings/document.lm2#L21572)

  **Call shape [`bson_json_opts_destroy`](../../docs/core_catalog/bindings/document.lm2#L21572):**

  ```lm2
  document\bson\mongo_c_driver\bson_json_opts_destroy(input_opts)
  ```

  **C implementation:** [bson-json.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=en#line-419)

  Source: [bson-json.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.h&lang=en#line-63) · [LMX adapter: document.lm2:21568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21568) · [bson-json.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=en#line-419)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c8b46c5b442327f1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_json_opts_set_outermost_array`](../../docs/core_catalog/bindings/document.lm2#L19821)

  **Call shape [`bson_json_opts_set_outermost_array`](../../docs/core_catalog/bindings/document.lm2#L19821):**

  ```lm2
  document\bson\mongo_c_driver\bson_json_opts_set_outermost_array(input_opts input_is_outermost_array)
  ```

  **C implementation:** [bson-json.c:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=en#line-2213)

  Source: [bson-json.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.h&lang=en#line-65) · [LMX adapter: document.lm2:19814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19814)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_dc09ce35fbac9dbb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_json_reader_destroy`](../../docs/core_catalog/bindings/document.lm2#L21581)

  **Call shape [`bson_json_reader_destroy`](../../docs/core_catalog/bindings/document.lm2#L21581):**

  ```lm2
  document\bson\mongo_c_driver\bson_json_reader_destroy(input_reader)
  ```

  **C implementation:** [bson-json.c:2166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=en#line-2166)

  Source: [bson-json.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.h&lang=en#line-79) · [LMX adapter: document.lm2:21577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21577)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e4f65e99cf1349f4).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_json_reader_read`](../../docs/core_catalog/bindings/document.lm2#L19850)

  **Call shape [`bson_json_reader_read`](../../docs/core_catalog/bindings/document.lm2#L19850):**

  ```lm2
  document\bson\mongo_c_driver\bson_json_reader_read(input_reader input_bson input_error)
  ```

  **C implementation:** [bson-json.c:2040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=en#line-2040)

  Source: [bson-json.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.h&lang=en#line-81) · [LMX adapter: document.lm2:19839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19839) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: document.lm2:19839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19839)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_dd83901bd53965b8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_reader_set_destroy_func`](../../docs/core_catalog/bindings/document.lm2#L19904)

  **Call shape [`bson_reader_set_destroy_func`](../../docs/core_catalog/bindings/document.lm2#L19904):**

  ```lm2
  document\bson\mongo_c_driver\bson_reader_set_destroy_func(input_reader input_func)
  ```

  **C implementation:** [bson-reader.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=en#line-366)

  Source: [bson-reader.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.h&lang=en#line-103) · [LMX adapter: document.lm2:19898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19898)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cdc1f46e3553adad).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_reader_set_read_func`](../../docs/core_catalog/bindings/document.lm2#L19915)

  **Call shape [`bson_reader_set_read_func`](../../docs/core_catalog/bindings/document.lm2#L19915):**

  ```lm2
  document\bson\mongo_c_driver\bson_reader_set_read_func(input_reader input_func)
  ```

  **C implementation:** [bson-reader.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=en#line-335)

  Source: [bson-reader.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.h&lang=en#line-101) · [LMX adapter: document.lm2:19909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19909) · [bson-reader.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=en#line-309)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0d5471d36c1c330a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_utf8_escape_for_json`](../../docs/core_catalog/bindings/document.lm2#L18908)

  **Call shape [`bson_utf8_escape_for_json`](../../docs/core_catalog/bindings/document.lm2#L18908):**

  ```lm2
  document\bson\mongo_c_driver\bson_utf8_escape_for_json(input_utf8 input_utf8_len)
  ```

  <a id="worked-capi_938bc0703f6911dc"></a>
  **LMX example · `bson_utf8_escape_for_json`**

  Save the address returned by `bson_utf8_escape_for_json` and check it before accessing the data.

  ```lm2
  @char: address := document\bson\mongo_c_driver\bson_utf8_escape_for_json(utf8 utf8_len)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [bson-utf8.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.c&lang=en#line-217)

  Source: [bson-utf8.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.h&lang=en#line-34) · [LMX adapter: document.lm2:18901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18901) · [bson-utf8.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.c&lang=en#line-204)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_938bc0703f6911dc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### ObjectId and Decimal128

| Arguments | Meaning and use |
| --- | --- |
| `oid`, `oid1`, `oid2`, `dec`, `str`, `string`, `len`, `length` | An ObjectId/Decimal128 and its text representation. ObjectId uses 24 hexadecimal characters; comparison functions take two OIDs. |

- [`document\bson\bson_decimal128_from_string`](../../docs/core_catalog/bindings/document.lm2#L18921)

  **Call shape [`bson_decimal128_from_string`](../../docs/core_catalog/bindings/document.lm2#L18921):**

  ```lm2
  document\bson\mongo_c_driver\bson_decimal128_from_string(input_string input_dec)
  ```

  **C implementation:** [bson-decimal128.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-decimal128.c&lang=en#line-448)

  Source: [bson-decimal128.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-decimal128.h&lang=en#line-54) · [LMX adapter: document.lm2:18913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18913) · [bson-types.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-129) · [LMX adapter: document.lm2:18913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18913)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d102000482ecbead).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_decimal128_from_string_w_len`](../../docs/core_catalog/bindings/document.lm2#L18896)

  **Call shape [`bson_decimal128_from_string_w_len`](../../docs/core_catalog/bindings/document.lm2#L18896):**

  ```lm2
  document\bson\mongo_c_driver\bson_decimal128_from_string_w_len(input_string input_len input_dec)
  ```

  **C implementation:** [bson-decimal128.c:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-decimal128.c&lang=en#line-481)

  Source: [bson-decimal128.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-decimal128.h&lang=en#line-57) · [LMX adapter: document.lm2:18886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18886) · [bson-types.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-129) · [LMX adapter: document.lm2:18886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18886)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4687f7f88da3e190).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_decimal128_to_string`](../../docs/core_catalog/bindings/document.lm2#L20854)

  **Call shape [`bson_decimal128_to_string`](../../docs/core_catalog/bindings/document.lm2#L20854):**

  ```lm2
  document\bson\mongo_c_driver\bson_decimal128_to_string(input_dec input_str)
  ```

  **C implementation:** [bson-decimal128.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-decimal128.c&lang=en#line-131)

  Source: [bson-decimal128.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-decimal128.h&lang=en#line-49) · [LMX adapter: document.lm2:20847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20847) · [bson-types.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-129) · [LMX adapter: document.lm2:20847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20847)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_97be4b1508bb3303).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_compare`](../../docs/core_catalog/bindings/document.lm2#L21914)

  **Call shape [`bson_oid_compare`](../../docs/core_catalog/bindings/document.lm2#L21914):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_compare(input_oid1 input_oid2)
  ```

  **C implementation:** [bson-oid.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.c&lang=en#line-191)

  Source: [bson-oid.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-36) · [LMX adapter: document.lm2:21908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21908)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_544d783a73a094e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_compare_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21925)

  bson_oid_compare_unsafe:

  **Result:** An integer < 0 if @oid1 is less than @oid2. Zero if they are equal.
  An integer > 0 if @oid1 is greater than @oid2.

  **Call shape [`bson_oid_compare_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21925):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_compare_unsafe(input_oid1 input_oid2)
  ```

  **Implementation in header:** [bson-oid.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-71) · [LMX adapter: document.lm2:21908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21908)

  Source: [bson-oid.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-57) · [LMX adapter: document.lm2:21908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21908) · [bson-oid.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-71) · [LMX adapter: document.lm2:21908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21908)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_58ac9aa634226614).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_equal`](../../docs/core_catalog/bindings/document.lm2#L21935)

  **Call shape [`bson_oid_equal`](../../docs/core_catalog/bindings/document.lm2#L21935):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_equal(input_oid1 input_oid2)
  ```

  **C implementation:** [bson-oid.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.c&lang=en#line-202)

  Source: [bson-oid.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-40) · [LMX adapter: document.lm2:21929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21929)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0bb5775a7421fcdb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_equal_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21945)

  bson_oid_equal_unsafe:

  **Result:** true if @oid1 and @oid2 are equal; otherwise false.

  **Call shape [`bson_oid_equal_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21945):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_equal_unsafe(input_oid1 input_oid2)
  ```

  <a id="worked-capi_4c00eede778f1dfd"></a>
  **LMX example · `bson_oid_equal_unsafe`**

  Record the answer from `bson_oid_equal_unsafe` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := document\bson\mongo_c_driver\bson_oid_equal_unsafe(oid1 oid2)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [bson-oid.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-90) · [LMX adapter: document.lm2:21929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21929)

  Source: [bson-oid.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-77) · [LMX adapter: document.lm2:21929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21929) · [bson-oid.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-90) · [LMX adapter: document.lm2:21929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21929)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4c00eede778f1dfd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_get_time_t`](../../docs/core_catalog/bindings/document.lm2#L21954)

  **Call shape [`bson_oid_get_time_t`](../../docs/core_catalog/bindings/document.lm2#L21954):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_get_time_t(input_oid)
  ```

  **C implementation:** [bson-oid.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.c&lang=en#line-125)

  Source: [bson-oid.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-44) · [LMX adapter: document.lm2:21949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21949)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0da7e12e0aa2050d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_get_time_t_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21961)

  bson_oid_get_time_t_unsafe:

  **Result:** A time_t containing the UNIX timestamp of generation.

  **Call shape [`bson_oid_get_time_t_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21961):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_get_time_t_unsafe(input_oid)
  ```

  **Implementation in header:** [bson-oid.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-232) · [LMX adapter: document.lm2:21949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21949)

  Source: [bson-oid.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-223) · [LMX adapter: document.lm2:21949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21949) · [bson-oid.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-232) · [LMX adapter: document.lm2:21949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21949)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_590bfc24e9dbc2b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_hash`](../../docs/core_catalog/bindings/document.lm2#L21970)

  **Call shape [`bson_oid_hash`](../../docs/core_catalog/bindings/document.lm2#L21970):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_hash(input_oid)
  ```

  **C implementation:** [bson-oid.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.c&lang=en#line-182)

  Source: [bson-oid.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-46) · [LMX adapter: document.lm2:21965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21965)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ea4c4998906e5d06).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_hash_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21980)

  bson_oid_hash_unsafe:

  **Result:** A uint32_t containing a hash code.

  **Call shape [`bson_oid_hash_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21980):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_hash_unsafe(input_oid)
  ```

  **Implementation in header:** [bson-oid.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-109) · [LMX adapter: document.lm2:21965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21965)

  Source: [bson-oid.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-95) · [LMX adapter: document.lm2:21965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21965) · [bson-oid.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-109) · [LMX adapter: document.lm2:21965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21965)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5cb7fd1d724f8eeb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_is_valid`](../../docs/core_catalog/bindings/document.lm2#L18986)

  **Call shape [`bson_oid_is_valid`](../../docs/core_catalog/bindings/document.lm2#L18986):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_is_valid(input_str input_length)
  ```

  **C implementation:** [bson-oid.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.c&lang=en#line-224)

  Source: [bson-oid.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-42) · [LMX adapter: document.lm2:18979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18979)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3d648f6f66147eba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_parse_hex_char`](../../docs/core_catalog/bindings/document.lm2#L18543)

  bson_oid_parse_hex_char:

  **Result:** An integer between 0 and 15.

  **Call shape [`bson_oid_parse_hex_char`](../../docs/core_catalog/bindings/document.lm2#L18543):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_parse_hex_char(input_hex)
  ```

  **Implementation in header:** [bson-oid.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-152) · [LMX adapter: document.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18534)

  Source: [bson-oid.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-141) · [LMX adapter: document.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18534) · [bson-oid.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-152) · [LMX adapter: document.lm2:18534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18534)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b507257395e7b727).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_to_string`](../../docs/core_catalog/bindings/document.lm2#L21081)

  **Call shape [`bson_oid_to_string`](../../docs/core_catalog/bindings/document.lm2#L21081):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_to_string(input_oid input_str)
  ```

  **C implementation:** [bson-oid.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.c&lang=en#line-134)

  Source: [bson-oid.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=en#line-54) · [LMX adapter: document.lm2:21075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21075)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5484ce8e8cf58652).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### UTF-8

| Arguments | Meaning and use |
| --- | --- |
| `utf8`, `utf8_len`, `len`, `unichar`, `allow_null` | UTF-8 with its byte length, or one Unicode code point. allow_null permits a NUL byte inside the validated range. |

- [`document\bson\bson_utf8_from_unichar`](../../docs/core_catalog/bindings/document.lm2#L18700)

  **Call shape [`bson_utf8_from_unichar`](../../docs/core_catalog/bindings/document.lm2#L18700):**

  ```lm2
  document\bson\mongo_c_driver\bson_utf8_from_unichar(input_unichar input_utf8 input_len)
  ```

  **C implementation:** [bson-utf8.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.c&lang=en#line-358)

  Source: [bson-utf8.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.h&lang=en#line-40) · [LMX adapter: document.lm2:18692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18692)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_41d16f89f6f004dd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_utf8_get_char`](../../docs/core_catalog/bindings/document.lm2#L18593)

  **Call shape [`bson_utf8_get_char`](../../docs/core_catalog/bindings/document.lm2#L18593):**

  ```lm2
  document\bson\mongo_c_driver\bson_utf8_get_char(input_utf8)
  ```

  **C implementation:** [bson-utf8.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.c&lang=en#line-280)

  Source: [bson-utf8.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.h&lang=en#line-36) · [LMX adapter: document.lm2:18588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18588) · [bson-utf8.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.c&lang=en#line-268)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_53681e44c21d31fa).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_utf8_next_char`](../../docs/core_catalog/bindings/document.lm2#L18584)

  **Call shape [`bson_utf8_next_char`](../../docs/core_catalog/bindings/document.lm2#L18584):**

  ```lm2
  document\bson\mongo_c_driver\bson_utf8_next_char(input_utf8)
  ```

  **C implementation:** [bson-utf8.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.c&lang=en#line-321)

  Source: [bson-utf8.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.h&lang=en#line-38) · [LMX adapter: document.lm2:18579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18579) · [bson-utf8.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.c&lang=en#line-309)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_73a2bbd8935ee33b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_utf8_validate`](../../docs/core_catalog/bindings/document.lm2#L19011)

  **Call shape [`bson_utf8_validate`](../../docs/core_catalog/bindings/document.lm2#L19011):**

  ```lm2
  document\bson\mongo_c_driver\bson_utf8_validate(input_utf8 input_utf8_len input_allow_null)
  ```

  <a id="worked-capi_8d00c5b16d2bf8be"></a>
  **LMX example · `bson_utf8_validate`**

  Record the answer from `bson_utf8_validate` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := document\bson\mongo_c_driver\bson_utf8_validate(utf8 utf8_len allow_null)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [bson-utf8.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.c&lang=en#line-66)

  Source: [bson-utf8.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.h&lang=en#line-32) · [LMX adapter: document.lm2:19002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19002) · [bson-utf8.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.c&lang=en#line-54)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8d00c5b16d2bf8be).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Views, memory and version information

| Arguments | Meaning and use |
| --- | --- |
| `bson` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `view`, `v`, `value`, `key`, `vtable`, `error`, `domain`, `code` | A BSON value/view, lookup key or allocator table. Domain/code and format build a diagnostic error. |

- [`document\bson\bson_context_get_default`](../../docs/core_catalog/bindings/document.lm2#L21430)

  **Call shape [`bson_context_get_default`](../../docs/core_catalog/bindings/document.lm2#L21430):**

  ```lm2
  document\bson\mongo_c_driver\bson_context_get_default()
  ```

  **C implementation:** [bson-context.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-context.c&lang=en#line-337)

  Source: [bson-context.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-context.h&lang=en#line-58) · [LMX adapter: document.lm2:21425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21425)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9536a00f9d8450ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_get_data`](../../docs/core_catalog/bindings/document.lm2#L22010)

  **Call shape [`bson_get_data`](../../docs/core_catalog/bindings/document.lm2#L22010):**

  ```lm2
  document\bson\mongo_c_driver\bson_get_data(input_bson)
  ```

  **C implementation:** [bson.c:2320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2320)

  Source: [bson.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-353) · [LMX adapter: document.lm2:22005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22005) · [bson.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-346) · [LMX adapter: document.lm2:22005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22005)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_81c1dccd6b0d0fd2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:353 (mongo_c_driver: bson_get_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-353) · [LMX adapter: document.lm2:22005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22005)

- [`document\bson\bson_get_major_version`](../../docs/core_catalog/bindings/document.lm2#L21389)

  bson_get_major_version:

  **Call shape [`bson_get_major_version`](../../docs/core_catalog/bindings/document.lm2#L21389):**

  ```lm2
  document\bson\mongo_c_driver\bson_get_major_version()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Helper function to return the runtime major version of the library.

  </details>

  **C implementation:** [bson-version-functions.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.c&lang=en#line-27)

  Source: [bson-version-functions.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.c&lang=en#line-21) · [bson-version-functions.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.h&lang=en#line-29) · [LMX adapter: document.lm2:21383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21383)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_198a741c0cd2d423).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_get_micro_version`](../../docs/core_catalog/bindings/document.lm2#L21395)

  bson_get_micro_version:

  **Call shape [`bson_get_micro_version`](../../docs/core_catalog/bindings/document.lm2#L21395):**

  ```lm2
  document\bson\mongo_c_driver\bson_get_micro_version()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Helper function to return the runtime micro version of the library.

  </details>

  **C implementation:** [bson-version-functions.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.c&lang=en#line-49)

  Source: [bson-version-functions.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.c&lang=en#line-43) · [bson-version-functions.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.h&lang=en#line-33) · [LMX adapter: document.lm2:21383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21383)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_644d8d6ec642bb68).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_get_minor_version`](../../docs/core_catalog/bindings/document.lm2#L21401)

  bson_get_minor_version:

  **Call shape [`bson_get_minor_version`](../../docs/core_catalog/bindings/document.lm2#L21401):**

  ```lm2
  document\bson\mongo_c_driver\bson_get_minor_version()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Helper function to return the runtime minor version of the library.

  </details>

  **C implementation:** [bson-version-functions.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.c&lang=en#line-38)

  Source: [bson-version-functions.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.c&lang=en#line-32) · [bson-version-functions.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.h&lang=en#line-31) · [LMX adapter: document.lm2:21383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21383)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3477be4ff319dfda).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_get_monotonic_time`](../../docs/core_catalog/bindings/document.lm2#L21412)

  --------------------------------------------------------------------------

  **Result:** The monotonic clock in microseconds.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`bson_get_monotonic_time`](../../docs/core_catalog/bindings/document.lm2#L21412):**

  ```lm2
  document\bson\mongo_c_driver\bson_get_monotonic_time()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bson_get_monotonic_time --

  Returns the monotonic system time, if available. A best effort is
  made to use the monotonic clock. However, some systems may not
  support such a feature.

  </details>

  **C implementation:** [bson-clock.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-clock.c&lang=en#line-114)

  Source: [bson-clock.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-clock.c&lang=en#line-95) · [bson-clock.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-clock.h&lang=en#line-33) · [LMX adapter: document.lm2:21404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21404)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4a769ac09f1854f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_get_version`](../../docs/core_catalog/bindings/document.lm2#L21380)

  bson_get_version:

  **Call shape [`bson_get_version`](../../docs/core_catalog/bindings/document.lm2#L21380):**

  ```lm2
  document\bson\mongo_c_driver\bson_get_version()
  ```

  <a id="worked-capi_7ee1338abd8c6261"></a>
  **LMX example · `bson_get_version`**

  Save the address returned by `bson_get_version` and check it before accessing the data.

  ```lm2
  const: @char: address := document\bson\mongo_c_driver\bson_get_version()
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  Helper function to return the runtime string version of the library.

  </details>

  **C implementation:** [bson-version-functions.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.c&lang=en#line-60)

  Source: [bson-version-functions.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.c&lang=en#line-54) · [bson-version-functions.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.h&lang=en#line-35) · [LMX adapter: document.lm2:21364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21364)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7ee1338abd8c6261).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_has_field`](../../docs/core_catalog/bindings/document.lm2#L21157)

  **Call shape [`bson_has_field`](../../docs/core_catalog/bindings/document.lm2#L21157):**

  ```lm2
  document\bson\mongo_c_driver\bson_has_field(input_bson input_key)
  ```

  **C implementation:** [bson.c:2347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2347)

  Source: [bson.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-378) · [LMX adapter: document.lm2:21150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21150) · [bson.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-368) · [LMX adapter: document.lm2:21150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21150)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5f44bfe8a2946141).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:378 (mongo_c_driver: bson_has_field)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-378) · [LMX adapter: document.lm2:21150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21150)

- [`document\bson\bson_is_power_of_two`](../../docs/core_catalog/bindings/document.lm2#L22168)

  **Call shape [`bson_is_power_of_two`](../../docs/core_catalog/bindings/document.lm2#L22168):**

  ```lm2
  document\bson\mongo_c_driver\bson_is_power_of_two(input_v)
  ```

  **Implementation in header:** [bson-types.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-466) · [LMX adapter: document.lm2:22163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22163)

  Source: [bson-types.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-466) · [LMX adapter: document.lm2:22163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22163)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_88e7b6a8dd1bdc55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_mem_set_vtable`](../../docs/core_catalog/bindings/document.lm2#L21903)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape [`bson_mem_set_vtable`](../../docs/core_catalog/bindings/document.lm2#L21903):**

  ```lm2
  document\bson\mongo_c_driver\bson_mem_set_vtable(input_vtable)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bson_mem_set_vtable --

  This function will change our allocation vtable.

  It is imperative that this is called at the beginning of the
  process before any memory has been allocated by the default
  allocator.

  </details>

  **C implementation:** [memory.c:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=en#line-482)

  Source: [memory.c:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=en#line-461) · [memory.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=en#line-39) · [LMX adapter: document.lm2:21897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21897)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cb4e6427fa92f7b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_next_power_of_two`](../../docs/core_catalog/bindings/document.lm2#L22134)

  bson_next_power_of_two:

  **Result:** The next power of 2 from @v.

  **Call shape [`bson_next_power_of_two`](../../docs/core_catalog/bindings/document.lm2#L22134):**

  ```lm2
  document\bson\mongo_c_driver\bson_next_power_of_two(input_v)
  ```

  **Implementation in header:** [bson-types.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-448) · [LMX adapter: document.lm2:22126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22126)

  Source: [bson-types.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-436) · [LMX adapter: document.lm2:22126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22126) · [bson-types.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-448) · [LMX adapter: document.lm2:22126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22126)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_540eb701685154e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_set_error`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a2e8e6ae5474efe1)

  **Call form `bson_set_error`:** variadic arguments require a finite typed specialization

  **C implementation:** [error.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.c&lang=en#line-67)

  Source: [error.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-45) · [LMX description: databases_mongo_c_driver.lmx:1309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1309) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-29) · [LMX description: databases_mongo_c_driver.lmx:1309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1309)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a2e8e6ae5474efe1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_value_destroy`](../../docs/core_catalog/bindings/document.lm2#L21665)

  **Call shape [`bson_value_destroy`](../../docs/core_catalog/bindings/document.lm2#L21665):**

  ```lm2
  document\bson\mongo_c_driver\bson_value_destroy(input_value)
  ```

  **C implementation:** [bson-value.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-value.c&lang=en#line-152)

  Source: [bson-value.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-value.h&lang=en#line-34) · [LMX adapter: document.lm2:21660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21660) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-263) · [LMX adapter: document.lm2:21660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21660)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a3f2ffe826b515df).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_binary_view_impl_as_const`](../../docs/core_catalog/bindings/document.lm2#L18308)

  Implementation detail. Obtain a const reference from a non-const reference without re-validating.

  **Call shape [`bson_vector_binary_view_impl_as_const`](../../docs/core_catalog/bindings/document.lm2#L18308):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_binary_view_impl_as_const(input_view)
  ```

  **Implementation in header:** [bson-vector.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-67) · [LMX adapter: document.lm2:18301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18301)

  Source: [bson-vector.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-65) · [LMX adapter: document.lm2:18301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18301) · [bson-vector.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-67) · [LMX adapter: document.lm2:18301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18301)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_62db4ed9dd33d10d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_float32_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L18352)

  **Call shape [`bson_vector_float32_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L18352):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_view_as_const(input_view)
  ```

  **Implementation in header:** [bson-vector.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-117) · [LMX adapter: document.lm2:18347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18347)

  Source: [bson-vector.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-117) · [LMX adapter: document.lm2:18347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18347)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ca81305b1753ef36).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_int8_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L18414)

  **Call shape [`bson_vector_int8_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L18414):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_view_as_const(input_view)
  ```

  **Implementation in header:** [bson-vector.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-109) · [LMX adapter: document.lm2:18409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18409)

  Source: [bson-vector.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-109) · [LMX adapter: document.lm2:18409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18409)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_91d503d7c4fb4325).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L18486)

  **Call shape [`bson_vector_packed_bit_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L18486):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_view_as_const(input_view)
  ```

  **Implementation in header:** [bson-vector.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-125) · [LMX adapter: document.lm2:18481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18481)

  Source: [bson-vector.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-125) · [LMX adapter: document.lm2:18481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18481)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5e208409477d38d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

<a id="example-capi_198a741c0cd2d423"></a>
#### LMX example · `bson_get_major_version`

Check whether the library for binary BSON documents belongs to the 2.x series.

```lm2
BsonSeriesTwo:
    return: int
    run:
        int: major := document\bson\mongo_c_driver\bson_get_major_version()
        return: major = 2
```

Version 2.5.9 has major number 2. Patch releases in this series pass the same check.

[`bson_get_major_version`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_198a741c0cd2d423) · [Reference inputs](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2#L45) · [Call check](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2#L58)

**Practical examples**

- [Build a BSON document locally](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#scenario-more_data_bson_document)

<a id="purpose-iteration"></a>
## Field iteration and lookup

An iterator points to one document field. Initialize it and move to a field before checking its type and reading its value; recursive traversal enters a nested document or array.

### Advancing, finding and visiting fields

| Arguments | Meaning and use |
| --- | --- |
| `iter` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `key`, `keylen`, `dotkey` | Field name and its byte length; key_length accepts −1 for NUL-terminated text. dotkey is a descendant-search path, and first_exclude begins the excluded-key list for copying. |
| `descendant`, `child`, `visitor`, `data` | Descendant/child receives an iterator for a found/nested field. Visitor supplies type-specific callbacks, with data passed as user context. |

- [`document\bson\bson_iter_find`](../../docs/core_catalog/bindings/document.lm2#L19579)

  **Call shape [`bson_iter_find`](../../docs/core_catalog/bindings/document.lm2#L19579):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_find(input_iter input_key)
  ```

  **C implementation:** [bson-iter.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-338)

  Source: [bson-iter.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-281) · [LMX adapter: document.lm2:19572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19572) · [bson-iter.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-338)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_60720ea7833f6ad3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_find_case`](../../docs/core_catalog/bindings/document.lm2#L19585)

  **Call shape [`bson_iter_find_case`](../../docs/core_catalog/bindings/document.lm2#L19585):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_find_case(input_iter input_key)
  ```

  **C implementation:** [bson-iter.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-367)

  Source: [bson-iter.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-289) · [LMX adapter: document.lm2:19572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19572) · [bson-iter.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-367)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5ed59baac22c2e70).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_find_descendant`](../../docs/core_catalog/bindings/document.lm2#L19614)

  **Call shape [`bson_iter_find_descendant`](../../docs/core_catalog/bindings/document.lm2#L19614):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_find_descendant(input_iter input_dotkey input_descendant)
  ```

  **C implementation:** [bson-iter.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-402)

  Source: [bson-iter.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-293) · [LMX adapter: document.lm2:19604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19604) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:19604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19604)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_42b1efdee2c467bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_find_w_len`](../../docs/core_catalog/bindings/document.lm2#L19599)

  **Call shape [`bson_iter_find_w_len`](../../docs/core_catalog/bindings/document.lm2#L19599):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_find_w_len(input_iter input_key input_keylen)
  ```

  **C implementation:** [bson-iter.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-297)

  Source: [bson-iter.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-285) · [LMX adapter: document.lm2:19590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19590) · [bson-iter.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-297)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b9ecd3bd881d1b44).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_key`](../../docs/core_catalog/bindings/document.lm2#L21740)

  **Call shape [`bson_iter_key`](../../docs/core_catalog/bindings/document.lm2#L21740):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_key(input_iter)
  ```

  **C implementation:** [bson-iter.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-455)

  Source: [bson-iter.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-350) · [LMX adapter: document.lm2:21734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21734) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:21734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21734)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9fbe7e321df42efe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_key_len`](../../docs/core_catalog/bindings/document.lm2#L21884)

  **Call shape [`bson_iter_key_len`](../../docs/core_catalog/bindings/document.lm2#L21884):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_key_len(input_iter)
  ```

  **C implementation:** [bson-iter.c:2576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-2576)

  Source: [bson-iter.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-353) · [LMX adapter: document.lm2:21878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21878) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:21878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21878)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cb79603ed85b9dfc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_key_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21747)

  bson_iter_key_unsafe:

  **Result:** A string that should not be modified or freed.

  **Call shape [`bson_iter_key_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21747):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_key_unsafe(input_iter)
  ```

  **Implementation in header:** [bson-iter.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-365) · [LMX adapter: document.lm2:21734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21734)

  Source: [bson-iter.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-356) · [LMX adapter: document.lm2:21734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21734) · [bson-iter.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-365) · [LMX adapter: document.lm2:21734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21734)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_90b8873a8bcdf0fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_next`](../../docs/core_catalog/bindings/document.lm2#L21543)

  **Call shape [`bson_iter_next`](../../docs/core_catalog/bindings/document.lm2#L21543):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_next(input_iter)
  ```

  <a id="worked-capi_dceece65b10dd4fa"></a>
  **LMX example · `bson_iter_next`**

  Record the answer from `bson_iter_next` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := document\bson\mongo_c_driver\bson_iter_next(iter)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [bson-iter.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-843)

  Source: [bson-iter.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-297) · [LMX adapter: document.lm2:21537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21537) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:21537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21537)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_dceece65b10dd4fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_offset`](../../docs/core_catalog/bindings/document.lm2#L21563)

  **Call shape [`bson_iter_offset`](../../docs/core_catalog/bindings/document.lm2#L21563):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_offset(input_iter)
  ```

  **C implementation:** [bson-iter.c:2622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-2622)

  Source: [bson-iter.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-548) · [LMX adapter: document.lm2:21557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21557) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:21557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21557)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_883de86d45c3f591).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_overwrite_binary`](../../docs/core_catalog/bindings/document.lm2#L19567)

  **Call shape [`bson_iter_overwrite_binary`](../../docs/core_catalog/bindings/document.lm2#L19567):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_overwrite_binary(input_iter input_subtype input_binary_len input_binary)
  ```

  **C implementation:** [bson-iter.c:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-964)

  Source: [bson-iter.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-128) · [LMX adapter: document.lm2:19557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19557) · [bson-iter.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-949)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_378ef0171070989e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_overwrite_bool`](../../docs/core_catalog/bindings/document.lm2#L19702)

  **Call shape [`bson_iter_overwrite_bool`](../../docs/core_catalog/bindings/document.lm2#L19702):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_overwrite_bool(input_iter input_value)
  ```

  **C implementation:** [bson-iter.c:2306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-2306)

  Source: [bson-iter.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-529) · [LMX adapter: document.lm2:19695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19695) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:19695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19695)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f804b16bda2b027d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_overwrite_date_time`](../../docs/core_catalog/bindings/document.lm2#L19683)

  **Call shape [`bson_iter_overwrite_date_time`](../../docs/core_catalog/bindings/document.lm2#L19683):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_overwrite_date_time(input_iter input_value)
  ```

  **C implementation:** [bson-iter.c:2341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-2341)

  Source: [bson-iter.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-541) · [LMX adapter: document.lm2:19676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19676) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:19676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19676)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f2945e39f08023af).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_overwrite_decimal128`](../../docs/core_catalog/bindings/document.lm2#L19715)

  **Call shape [`bson_iter_overwrite_decimal128`](../../docs/core_catalog/bindings/document.lm2#L19715):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_overwrite_decimal128(input_iter input_value)
  ```

  **C implementation:** [bson-iter.c:2455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-2455)

  Source: [bson-iter.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-525) · [LMX adapter: document.lm2:19707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19707) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:19707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19707)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b75b4273557bfd99).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_overwrite_double`](../../docs/core_catalog/bindings/document.lm2#L19659)

  **Call shape [`bson_iter_overwrite_double`](../../docs/core_catalog/bindings/document.lm2#L19659):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_overwrite_double(input_iter input_value)
  ```

  **C implementation:** [bson-iter.c:2427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-2427)

  Source: [bson-iter.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-521) · [LMX adapter: document.lm2:19652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19652) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:19652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19652)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_eac57ea174cf5de9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_overwrite_int32`](../../docs/core_catalog/bindings/document.lm2#L19671)

  **Call shape [`bson_iter_overwrite_int32`](../../docs/core_catalog/bindings/document.lm2#L19671):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_overwrite_int32(input_iter input_value)
  ```

  **C implementation:** [bson-iter.c:2369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-2369)

  Source: [bson-iter.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-513) · [LMX adapter: document.lm2:19664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19664) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:19664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19664)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1e21253425891569).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_overwrite_int64`](../../docs/core_catalog/bindings/document.lm2#L19690)

  **Call shape [`bson_iter_overwrite_int64`](../../docs/core_catalog/bindings/document.lm2#L19690):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_overwrite_int64(input_iter input_value)
  ```

  **C implementation:** [bson-iter.c:2398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-2398)

  Source: [bson-iter.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-517) · [LMX adapter: document.lm2:19676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19676) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:19676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19676)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_05cb96b26fa648b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_overwrite_oid`](../../docs/core_catalog/bindings/document.lm2#L19727)

  **Call shape [`bson_iter_overwrite_oid`](../../docs/core_catalog/bindings/document.lm2#L19727):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_overwrite_oid(input_iter input_value)
  ```

  **C implementation:** [bson-iter.c:2318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-2318)

  Source: [bson-iter.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-533) · [LMX adapter: document.lm2:19720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19720) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:19720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19720)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_87aed7d9cf859057).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_overwrite_timestamp`](../../docs/core_catalog/bindings/document.lm2#L19809)

  **Call shape [`bson_iter_overwrite_timestamp`](../../docs/core_catalog/bindings/document.lm2#L19809):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_overwrite_timestamp(input_iter input_timestamp input_increment)
  ```

  **C implementation:** [bson-iter.c:2329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-2329)

  Source: [bson-iter.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-537) · [LMX adapter: document.lm2:19801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19801) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:19801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19801)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_50ff7e52c29b311e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_recurse`](../../docs/core_catalog/bindings/document.lm2#L20909)

  **Call shape [`bson_iter_recurse`](../../docs/core_catalog/bindings/document.lm2#L20909):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_recurse(input_iter input_child)
  ```

  **C implementation:** [bson-iter.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-155)

  Source: [bson-iter.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-509) · [LMX adapter: document.lm2:20900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20900) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:20900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20900)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_754c3b01dc0afd9d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_type`](../../docs/core_catalog/bindings/document.lm2#L21723)

  **Call shape [`bson_iter_type`](../../docs/core_catalog/bindings/document.lm2#L21723):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_type(input_iter)
  ```

  **C implementation:** [bson-iter.c:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-481)

  Source: [bson-iter.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-488) · [LMX adapter: document.lm2:21717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21717) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:21717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21717)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1e409c8e9d83e5e7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_type_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21730)

  bson_iter_type_unsafe:

  **Result:** A bson_type_t.

  **Call shape [`bson_iter_type_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21730):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_type_unsafe(input_iter)
  ```

  **Implementation in header:** [bson-iter.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-500) · [LMX adapter: document.lm2:21717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21717)

  Source: [bson-iter.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-491) · [LMX adapter: document.lm2:21717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21717) · [bson-iter.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-500) · [LMX adapter: document.lm2:21717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21717)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_81d3cf6e81973718).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_visit_all`](../../docs/core_catalog/bindings/document.lm2#L19796)

  **Call shape [`bson_iter_visit_all`](../../docs/core_catalog/bindings/document.lm2#L19796):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_visit_all(input_iter input_visitor input_data)
  ```

  **C implementation:** [bson-iter.c:2016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-2016)

  Source: [bson-iter.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-545) · [LMX adapter: document.lm2:19786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19786) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:19786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19786)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a57051ccec106266).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Reading a typed value

| Arguments | Meaning and use |
| --- | --- |
| `iter`, `writer`, `bson` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `length`, `array_len`, `array`, `document_len`, `document`, `binary_len`, `binary`, `subtype` | Locations for the read value and its length. Array, document, binary and scope ranges refer to BSON data and share the document’s lifetime. |
| `view_out`, `dec`, `tv`, `collection_len`, `collection`, `timestamp`, `increment`, `iter_a` | A vector view, Decimal128, time or components of a special value; iter_a/iter_b selects two binary values for equality testing. |

- [`document\bson\bson_iter_array`](../../docs/core_catalog/bindings/document.lm2#L21031)

  **Call shape [`bson_iter_array`](../../docs/core_catalog/bindings/document.lm2#L21031):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_array(input_iter input_array_len input_array)
  ```

  **C implementation:** [bson-iter.c:1968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1968)

  Source: [bson-iter.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-121) · [LMX adapter: document.lm2:21023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21023) · [bson-iter.c:1929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1929)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7fc1997b6e04254d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_as_bool`](../../docs/core_catalog/bindings/document.lm2#L21827)

  **Call shape [`bson_iter_as_bool`](../../docs/core_catalog/bindings/document.lm2#L21827):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_as_bool(input_iter)
  ```

  **C implementation:** [bson-iter.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1123)

  Source: [bson-iter.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-476) · [LMX adapter: document.lm2:21821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21821) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:21821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21821)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5f2c994278443913).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_as_double`](../../docs/core_catalog/bindings/document.lm2#L21757)

  **Call shape [`bson_iter_as_double`](../../docs/core_catalog/bindings/document.lm2#L21757):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_as_double(input_iter)
  ```

  **C implementation:** [bson-iter.c:1197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1197)

  Source: [bson-iter.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-176) · [LMX adapter: document.lm2:21751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21751) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:21751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21751)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3012111229181444).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_as_int64`](../../docs/core_catalog/bindings/document.lm2#L21798)

  **Call shape [`bson_iter_as_int64`](../../docs/core_catalog/bindings/document.lm2#L21798):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_as_int64(input_iter)
  ```

  **C implementation:** [bson-iter.c:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1296)

  Source: [bson-iter.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-253) · [LMX adapter: document.lm2:21792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21792) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:21792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21792)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4bd51adc930a1dd8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_binary`](../../docs/core_catalog/bindings/document.lm2#L20924)

  **Call shape [`bson_iter_binary`](../../docs/core_catalog/bindings/document.lm2#L20924):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_binary(input_iter input_subtype input_binary_len input_binary)
  ```

  **C implementation:** [bson-iter.c:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-886)

  Source: [bson-iter.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-125) · [LMX adapter: document.lm2:20914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20914) · [bson-iter.c:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-874)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_231af2806ceba699).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_binary_equal`](../../docs/core_catalog/bindings/document.lm2#L21704)

  **Call shape [`bson_iter_binary_equal`](../../docs/core_catalog/bindings/document.lm2#L21704):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_binary_equal(input_iter_a input_iter_b)
  ```

  **C implementation:** [bson-iter.c:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1055)

  Source: [bson-iter.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-134) · [LMX adapter: document.lm2:21698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21698) · [bson-iter.c:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1041)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cfc8f8a00dd45d1f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_binary_subtype`](../../docs/core_catalog/bindings/document.lm2#L21713)

  **Call shape [`bson_iter_binary_subtype`](../../docs/core_catalog/bindings/document.lm2#L21713):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_binary_subtype(input_iter)
  ```

  **C implementation:** [bson-iter.c:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1025)

  Source: [bson-iter.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-131) · [LMX adapter: document.lm2:21708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21708) · [bson-iter.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1011)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_db5c235298410eb4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_bool`](../../docs/core_catalog/bindings/document.lm2#L21833)

  **Call shape [`bson_iter_bool`](../../docs/core_catalog/bindings/document.lm2#L21833):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_bool(input_iter)
  ```

  **C implementation:** [bson-iter.c:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1090)

  Source: [bson-iter.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-452) · [LMX adapter: document.lm2:21821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21821) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:21821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21821)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7ed3b77373d21200).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_bool_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21840)

  bson_iter_bool_unsafe:

  **Result:** true or false.

  **Call shape [`bson_iter_bool_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21840):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_bool_unsafe(input_iter)
  ```

  <a id="worked-capi_bea4310726c3eb09"></a>
  **LMX example · `bson_iter_bool_unsafe`**

  Record the answer from `bson_iter_bool_unsafe` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := document\bson\mongo_c_driver\bson_iter_bool_unsafe(iter)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [bson-iter.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-464) · [LMX adapter: document.lm2:21821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21821)

  Source: [bson-iter.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-455) · [LMX adapter: document.lm2:21821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21821) · [bson-iter.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-464) · [LMX adapter: document.lm2:21821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21821)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bea4310726c3eb09).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_code`](../../docs/core_catalog/bindings/document.lm2#L20970)

  **Call shape [`bson_iter_code`](../../docs/core_catalog/bindings/document.lm2#L20970):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_code(input_iter input_length)
  ```

  **C implementation:** [bson-iter.c:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1525)

  Source: [bson-iter.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-138) · [LMX adapter: document.lm2:20963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20963) · [bson-iter.c:1511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1511)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ea092c5ff93272a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_code_unsafe`](../../docs/core_catalog/bindings/document.lm2#L20979)

  bson_iter_code_unsafe:

  **Result:** A string that should not be modified or freed.

  **Call shape [`bson_iter_code_unsafe`](../../docs/core_catalog/bindings/document.lm2#L20979):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_code_unsafe(input_iter input_length)
  ```

  **Implementation in header:** [bson-iter.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-151) · [LMX adapter: document.lm2:20963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20963)

  Source: [bson-iter.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-141) · [LMX adapter: document.lm2:20963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20963) · [bson-iter.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-151) · [LMX adapter: document.lm2:20963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20963)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_66ddf140c5fb4ac8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_codewscope`](../../docs/core_catalog/bindings/document.lm2#L21070)

  **Call shape [`bson_iter_codewscope`](../../docs/core_catalog/bindings/document.lm2#L21070):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_codewscope(input_iter input_length input_scope_len input_scope)
  ```

  **C implementation:** [bson-iter.c:1574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1574)

  Source: [bson-iter.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-161) · [LMX adapter: document.lm2:21060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21060) · [bson-iter.c:1556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1556)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_161596caa78aa80d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_date_time`](../../docs/core_catalog/bindings/document.lm2#L21804)

  **Call shape [`bson_iter_date_time`](../../docs/core_catalog/bindings/document.lm2#L21804):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_date_time(input_iter)
  ```

  **C implementation:** [bson-iter.c:1738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1738)

  Source: [bson-iter.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-399) · [LMX adapter: document.lm2:21792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21792) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:21792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21792)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_083d8c0e3bb92064).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L21018)

  **Call shape [`bson_iter_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L21018):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_dbpointer(input_iter input_collection_len input_collection input_oid)
  ```

  **C implementation:** [bson-iter.c:1641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1641)

  Source: [bson-iter.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-165) · [LMX adapter: document.lm2:21008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21008) · [bson-iter.c:1624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1624)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7e172cf3a97caab2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_decimal128`](../../docs/core_catalog/bindings/document.lm2#L20881)

  **Call shape [`bson_iter_decimal128`](../../docs/core_catalog/bindings/document.lm2#L20881):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_decimal128(input_iter input_dec)
  ```

  **C implementation:** [bson-iter.c:1334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1334)

  Source: [bson-iter.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-322) · [LMX adapter: document.lm2:20872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20872) · [bson-types.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-129) · [LMX adapter: document.lm2:20872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20872)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9864a79c00423727).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_decimal128_unsafe`](../../docs/core_catalog/bindings/document.lm2#L20895)

  bson_iter_decimal128_unsafe:

  **Result:** A #bson_decimal128_t.

  **Call shape [`bson_iter_decimal128_unsafe`](../../docs/core_catalog/bindings/document.lm2#L20895):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_decimal128_unsafe(input_iter input_dec)
  ```

  **Implementation in header:** [bson-iter.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-334) · [LMX adapter: document.lm2:20885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20885)

  Source: [bson-iter.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-325) · [LMX adapter: document.lm2:20885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20885) · [bson-iter.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-334) · [LMX adapter: document.lm2:20885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20885)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6fc1c17a31589647).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_document`](../../docs/core_catalog/bindings/document.lm2#L21043)

  **Call shape [`bson_iter_document`](../../docs/core_catalog/bindings/document.lm2#L21043):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_document(input_iter input_document_len input_document)
  ```

  **C implementation:** [bson-iter.c:1907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1907)

  Source: [bson-iter.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-169) · [LMX adapter: document.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21035) · [bson-iter.c:1867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1867)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4a139b12bf88197b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_double`](../../docs/core_catalog/bindings/document.lm2#L21763)

  **Call shape [`bson_iter_double`](../../docs/core_catalog/bindings/document.lm2#L21763):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_double(input_iter)
  ```

  **C implementation:** [bson-iter.c:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1164)

  Source: [bson-iter.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-173) · [LMX adapter: document.lm2:21751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21751) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:21751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21751)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8c31f236d85eee8b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_double_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21771)

  bson_iter_double_unsafe:

  **Result:** A double.

  **Call shape [`bson_iter_double_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21771):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_double_unsafe(input_iter)
  ```

  **Implementation in header:** [bson-iter.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-187) · [LMX adapter: document.lm2:21751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21751)

  Source: [bson-iter.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-178) · [LMX adapter: document.lm2:21751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21751) · [bson-iter.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-187) · [LMX adapter: document.lm2:21751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21751)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_220c2b386a0d3a03).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_dup_utf8`](../../docs/core_catalog/bindings/document.lm2#L21003)

  **Call shape [`bson_iter_dup_utf8`](../../docs/core_catalog/bindings/document.lm2#L21003):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_dup_utf8(input_iter input_length)
  ```

  **C implementation:** [bson-iter.c:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1479)

  Source: [bson-iter.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-395) · [LMX adapter: document.lm2:20995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20995) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:20995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20995)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2e0e6b897c42b812).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_int32`](../../docs/core_catalog/bindings/document.lm2#L21781)

  **Call shape [`bson_iter_int32`](../../docs/core_catalog/bindings/document.lm2#L21781):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_int32(input_iter)
  ```

  **C implementation:** [bson-iter.c:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1233)

  Source: [bson-iter.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-221) · [LMX adapter: document.lm2:21775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21775) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:21775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21775)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9e261f56da985841).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_int32_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21788)

  bson_iter_int32_unsafe:

  **Result:** A 32-bit signed integer.

  **Call shape [`bson_iter_int32_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21788):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_int32_unsafe(input_iter)
  ```

  **Implementation in header:** [bson-iter.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-233) · [LMX adapter: document.lm2:21775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21775)

  Source: [bson-iter.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-224) · [LMX adapter: document.lm2:21775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21775) · [bson-iter.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-233) · [LMX adapter: document.lm2:21775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21775)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_03bcc75a88ce6f6c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_int64`](../../docs/core_catalog/bindings/document.lm2#L21810)

  **Call shape [`bson_iter_int64`](../../docs/core_catalog/bindings/document.lm2#L21810):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_int64(input_iter)
  ```

  **C implementation:** [bson-iter.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1262)

  Source: [bson-iter.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-249) · [LMX adapter: document.lm2:21792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21792) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:21792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21792)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6139a0c23082e5f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_int64_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21817)

  bson_iter_int64_unsafe:

  **Result:** A 64-bit signed integer.

  **Call shape [`bson_iter_int64_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21817):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_int64_unsafe(input_iter)
  ```

  **Implementation in header:** [bson-iter.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-265) · [LMX adapter: document.lm2:21792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21792)

  Source: [bson-iter.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-256) · [LMX adapter: document.lm2:21792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21792) · [bson-iter.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-265) · [LMX adapter: document.lm2:21792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21792)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6646ea38eedead56).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_oid`](../../docs/core_catalog/bindings/document.lm2#L21850)

  **Call shape [`bson_iter_oid`](../../docs/core_catalog/bindings/document.lm2#L21850):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_oid(input_iter)
  ```

  **C implementation:** [bson-iter.c:1366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1366)

  Source: [bson-iter.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-301) · [LMX adapter: document.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21844) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21844)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_90bc50d20e7565f2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_oid_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21857)

  bson_iter_oid_unsafe:

  **Result:** A #bson_oid_t that should not be modified or freed.

  **Call shape [`bson_iter_oid_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21857):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_oid_unsafe(input_iter)
  ```

  **Implementation in header:** [bson-iter.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-313) · [LMX adapter: document.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21844)

  Source: [bson-iter.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-304) · [LMX adapter: document.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21844) · [bson-iter.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-313) · [LMX adapter: document.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21844)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8f5c53f88a373ac2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_regex`](../../docs/core_catalog/bindings/document.lm2#L20867)

  **Call shape [`bson_iter_regex`](../../docs/core_catalog/bindings/document.lm2#L20867):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_regex(input_iter input_options)
  ```

  **C implementation:** [bson-iter.c:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1396)

  Source: [bson-iter.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-480) · [LMX adapter: document.lm2:20859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20859) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:20859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20859)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_63b4cc432c5c727b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_symbol`](../../docs/core_catalog/bindings/document.lm2#L20985)

  **Call shape [`bson_iter_symbol`](../../docs/core_catalog/bindings/document.lm2#L20985):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_symbol(input_iter input_length)
  ```

  **C implementation:** [bson-iter.c:1699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1699)

  Source: [bson-iter.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-484) · [LMX adapter: document.lm2:20963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20963) · [bson-iter.c:1684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1684)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5c122c1d25eb062c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_time_t`](../../docs/core_catalog/bindings/document.lm2#L21867)

  **Call shape [`bson_iter_time_t`](../../docs/core_catalog/bindings/document.lm2#L21867):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_time_t(input_iter)
  ```

  **C implementation:** [bson-iter.c:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1768)

  Source: [bson-iter.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-403) · [LMX adapter: document.lm2:21861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21861) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:21861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21861)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_013820a5ce7b99ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_time_t_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21874)

  bson_iter_time_t_unsafe:

  **Result:** A time_t containing the number of seconds since UNIX epoch
  in UTC.

  **Call shape [`bson_iter_time_t_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21874):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_time_t_unsafe(input_iter)
  ```

  **Implementation in header:** [bson-iter.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-416) · [LMX adapter: document.lm2:21861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21861)

  Source: [bson-iter.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-406) · [LMX adapter: document.lm2:21861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21861) · [bson-iter.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-416) · [LMX adapter: document.lm2:21861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21861)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_49fa56c8628c589e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_timestamp`](../../docs/core_catalog/bindings/document.lm2#L21055)

  **Call shape [`bson_iter_timestamp`](../../docs/core_catalog/bindings/document.lm2#L21055):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_timestamp(input_iter input_timestamp input_increment)
  ```

  **C implementation:** [bson-iter.c:1803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1803)

  Source: [bson-iter.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-448) · [LMX adapter: document.lm2:21048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21048) · [bson-iter.c:1790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1790)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a11dbe54a4e44afd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_timeval`](../../docs/core_catalog/bindings/document.lm2#L20951)

  **Call shape [`bson_iter_timeval`](../../docs/core_catalog/bindings/document.lm2#L20951):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_timeval(input_iter input_tv)
  ```

  **C implementation:** [bson-iter.c:1849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1849)

  Source: [bson-iter.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-423) · [LMX adapter: document.lm2:20944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20944) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:20944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20944)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f7b4100bed66fa49).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_timeval_unsafe`](../../docs/core_catalog/bindings/document.lm2#L20958)

  bson_iter_timeval_unsafe:

  **Call shape [`bson_iter_timeval_unsafe`](../../docs/core_catalog/bindings/document.lm2#L20958):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_timeval_unsafe(input_iter input_tv)
  ```

  **Implementation in header:** [bson-iter.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-434) · [LMX adapter: document.lm2:20944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20944)

  Source: [bson-iter.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-426) · [LMX adapter: document.lm2:20944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20944) · [bson-iter.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-434) · [LMX adapter: document.lm2:20944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20944)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fe8f9fca4fe74911).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_utf8`](../../docs/core_catalog/bindings/document.lm2#L20991)

  **Call shape [`bson_iter_utf8`](../../docs/core_catalog/bindings/document.lm2#L20991):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_utf8(input_iter input_length)
  ```

  **C implementation:** [bson-iter.c:1439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1439)

  Source: [bson-iter.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-374) · [LMX adapter: document.lm2:20963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20963) · [bson-iter.c:1426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-1426)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_73c32af600cde95b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_utf8_len_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21892)

  bson_iter_utf8_len_unsafe:

  **Call shape [`bson_iter_utf8_len_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21892):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_utf8_len_unsafe(input_iter)
  ```

  **Implementation in header:** [bson-iter.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-104) · [LMX adapter: document.lm2:21878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21878)

  Source: [bson-iter.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-95) · [LMX adapter: document.lm2:21878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21878) · [bson-iter.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-104) · [LMX adapter: document.lm2:21878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21878)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_dce0fdbd6471e48e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_utf8_unsafe`](../../docs/core_catalog/bindings/document.lm2#L20939)

  bson_iter_utf8_unsafe:

  **Result:** A string that should not be modified or freed.

  **Call shape [`bson_iter_utf8_unsafe`](../../docs/core_catalog/bindings/document.lm2#L20939):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_utf8_unsafe(input_iter input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Similar to bson_iter_utf8() but performs no integrity checking.

  </details>

  **Implementation in header:** [bson-iter.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-385) · [LMX adapter: document.lm2:20929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20929)

  Source: [bson-iter.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-377) · [LMX adapter: document.lm2:20929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20929) · [bson-iter.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-385) · [LMX adapter: document.lm2:20929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20929)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f9b17180c191a23b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_value`](../../docs/core_catalog/bindings/document.lm2#L21553)

  **Call shape [`bson_iter_value`](../../docs/core_catalog/bindings/document.lm2#L21553):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_value(input_iter)
  ```

  **C implementation:** [bson-iter.c:2489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=en#line-2489)

  Source: [bson-iter.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=en#line-92) · [LMX adapter: document.lm2:21547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21547) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:21547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21547)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_663bcdd3e8ffb134).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_float32_const_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20664)

  **Call shape [`bson_vector_float32_const_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20664):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_const_view_from_iter(input_view_out input_iter)
  ```

  **C implementation:** [bson-vector.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=en#line-246)

  Source: [bson-vector.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-171) · [LMX adapter: document.lm2:20656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20656) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:20656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20656)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d282e9e237746148).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_float32_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20677)

  **Call shape [`bson_vector_float32_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20677):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_view_from_iter(input_view_out input_iter)
  ```

  **C implementation:** [bson-vector.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=en#line-231)

  Source: [bson-vector.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-168) · [LMX adapter: document.lm2:20669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20669) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:20669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20669)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d782c8895d9b5983).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_int8_const_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20719)

  **Call shape [`bson_vector_int8_const_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20719):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_const_view_from_iter(input_view_out input_iter)
  ```

  **C implementation:** [bson-vector.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=en#line-215)

  Source: [bson-vector.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-165) · [LMX adapter: document.lm2:20711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20711) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:20711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20711)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2ae7dfaef2a8eb28).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_int8_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20732)

  **Call shape [`bson_vector_int8_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20732):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_view_from_iter(input_view_out input_iter)
  ```

  **C implementation:** [bson-vector.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=en#line-200)

  Source: [bson-vector.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-162) · [LMX adapter: document.lm2:20724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20724) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:20724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20724)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fb33562af4103ed7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_const_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20774)

  **Call shape [`bson_vector_packed_bit_const_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20774):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_const_view_from_iter(input_view_out input_iter)
  ```

  **C implementation:** [bson-vector.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=en#line-278)

  Source: [bson-vector.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-177) · [LMX adapter: document.lm2:20766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20766) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:20766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20766)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8bb7360351cc38c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20787)

  **Call shape [`bson_vector_packed_bit_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20787):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_view_from_iter(input_view_out input_iter)
  ```

  **C implementation:** [bson-vector.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=en#line-263)

  Source: [bson-vector.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-174) · [LMX adapter: document.lm2:20779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20779) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=en#line-322) · [LMX adapter: document.lm2:20779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20779)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3be2163b2ec7801d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_writer_begin`](../../docs/core_catalog/bindings/document.lm2#L20813)

  **Call shape [`bson_writer_begin`](../../docs/core_catalog/bindings/document.lm2#L20813):**

  ```lm2
  document\bson\mongo_c_driver\bson_writer_begin(input_writer input_bson)
  ```

  **C implementation:** [bson-writer.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.c&lang=en#line-160)

  Source: [bson-writer.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.h&lang=en#line-49) · [LMX adapter: document.lm2:20806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20806) · [bson-writer.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.c&lang=en#line-148)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f61df43bfd84a702).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_writer_destroy`](../../docs/core_catalog/bindings/document.lm2#L21683)

  **Call shape [`bson_writer_destroy`](../../docs/core_catalog/bindings/document.lm2#L21683):**

  ```lm2
  document\bson\mongo_c_driver\bson_writer_destroy(input_writer)
  ```

  **C implementation:** [bson-writer.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.c&lang=en#line-101)

  Source: [bson-writer.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.h&lang=en#line-45) · [LMX adapter: document.lm2:21679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21679) · [bson-writer.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.c&lang=en#line-101)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_96b092e589d3e14a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_writer_end`](../../docs/core_catalog/bindings/document.lm2#L21688)

  **Call shape [`bson_writer_end`](../../docs/core_catalog/bindings/document.lm2#L21688):**

  ```lm2
  document\bson\mongo_c_driver\bson_writer_end(input_writer)
  ```

  **C implementation:** [bson-writer.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.c&lang=en#line-231)

  Source: [bson-writer.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.h&lang=en#line-51) · [LMX adapter: document.lm2:21679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21679)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d8530b64ad19b28d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_writer_get_length`](../../docs/core_catalog/bindings/document.lm2#L21675)

  **Call shape [`bson_writer_get_length`](../../docs/core_catalog/bindings/document.lm2#L21675):**

  ```lm2
  document\bson\mongo_c_driver\bson_writer_get_length(input_writer)
  ```

  **C implementation:** [bson-writer.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.c&lang=en#line-130)

  Source: [bson-writer.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.h&lang=en#line-47) · [LMX adapter: document.lm2:21670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21670)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bfbc5722981dc64d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_writer_rollback`](../../docs/core_catalog/bindings/document.lm2#L21693)

  **Call shape [`bson_writer_rollback`](../../docs/core_catalog/bindings/document.lm2#L21693):**

  ```lm2
  document\bson\mongo_c_driver\bson_writer_rollback(input_writer)
  ```

  **C implementation:** [bson-writer.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.c&lang=en#line-262)

  Source: [bson-writer.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.h&lang=en#line-53) · [LMX adapter: document.lm2:21679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21679)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9f966290e99f37de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

<a id="purpose-validation"></a>
## Validation and comparison

BSON validation detects format violations and can report an error position. Document comparison and key counting are separate operations, not substitutes for validation.

| Arguments | Meaning and use |
| --- | --- |
| `bson` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `flags`, `offset`, `error`, `other`, `required_major`, `required_minor`, `required_micro` | BSON-validation flags and error/byte-offset storage. Other is the second document for comparison; required_* supplies the version triple to check. |

- [`document\bson\bson_check_version`](../../docs/core_catalog/bindings/document.lm2#L18663)

  bson_check_version:

  **Call shape [`bson_check_version`](../../docs/core_catalog/bindings/document.lm2#L18663):**

  ```lm2
  document\bson\mongo_c_driver\bson_check_version(input_required_major input_required_minor input_required_micro)
  ```

  <a id="worked-capi_4af9a5c5b9c069a3"></a>
  **LMX example · `bson_check_version`**

  The program requires libbson 1.20.0 or later.

  ```lm2
  int:
      major := 1
      minor := 20
      patch := 0
  native_bool: compatible := document\bson\mongo_c_driver\bson_check_version(major minor patch)
  ```

  Check the version once before processing documents.

  <details>
  <summary>Details from the library documentation</summary>

  True if libmongoc's version is greater than or equal to the required
  version.

  </details>

  **C implementation:** [bson-version-functions.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.c&lang=en#line-72)

  Source: [bson-version-functions.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.c&lang=en#line-65) · [bson-version-functions.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.h&lang=en#line-37) · [LMX adapter: document.lm2:18655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18655)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4af9a5c5b9c069a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_compare`](../../docs/core_catalog/bindings/document.lm2#L21991)

  **Call shape [`bson_compare`](../../docs/core_catalog/bindings/document.lm2#L21991):**

  ```lm2
  document\bson\mongo_c_driver\bson_compare(input_bson input_other)
  ```

  **C implementation:** [bson.c:2364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2364)

  Source: [bson.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-392) · [LMX adapter: document.lm2:21985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21985) · [bson.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-383) · [LMX adapter: document.lm2:21985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21985)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d9543cd59bfd5bb8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:392 (mongo_c_driver: bson_compare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-392) · [LMX adapter: document.lm2:21985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21985)

- [`document\bson\bson_count_keys`](../../docs/core_catalog/bindings/document.lm2#L22028)

  **Call shape [`bson_count_keys`](../../docs/core_catalog/bindings/document.lm2#L22028):**

  ```lm2
  document\bson\mongo_c_driver\bson_count_keys(input_bson)
  ```

  **C implementation:** [bson.c:2329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2329)

  Source: [bson.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-363) · [LMX adapter: document.lm2:22023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22023) · [bson.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-358) · [LMX adapter: document.lm2:22023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22023)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_38a53c6d47b65faa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:363 (mongo_c_driver: bson_count_keys)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-363) · [LMX adapter: document.lm2:22023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22023)

- [`document\bson\bson_equal`](../../docs/core_catalog/bindings/document.lm2#L22001)

  **Call shape [`bson_equal`](../../docs/core_catalog/bindings/document.lm2#L22001):**

  ```lm2
  document\bson\mongo_c_driver\bson_equal(input_bson input_other)
  ```

  **C implementation:** [bson.c:2393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2393)

  Source: [bson.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-404) · [LMX adapter: document.lm2:21995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21995) · [bson.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-396) · [LMX adapter: document.lm2:21995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21995)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a5c0b524c7263fa1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:404 (mongo_c_driver: bson_equal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-404) · [LMX adapter: document.lm2:21995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21995)

- [`document\bson\bson_validate`](../../docs/core_catalog/bindings/document.lm2#L21129)

  **Call shape [`bson_validate`](../../docs/core_catalog/bindings/document.lm2#L21129):**

  ```lm2
  document\bson\mongo_c_driver\bson_validate(input_bson input_flags input_offset)
  ```

  **C implementation:** [bson.c:2485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2485)

  Source: [bson.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-418) · [LMX adapter: document.lm2:21120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21120) · [bson.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-409) · [LMX adapter: document.lm2:21120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21120)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f7eba4bbe6a5ce0c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:418 (mongo_c_driver: bson_validate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-418) · [LMX adapter: document.lm2:21120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21120)

- [`document\bson\bson_validate_with_error`](../../docs/core_catalog/bindings/document.lm2#L21115)

  **Call shape [`bson_validate_with_error`](../../docs/core_catalog/bindings/document.lm2#L21115):**

  ```lm2
  document\bson\mongo_c_driver\bson_validate_with_error(input_bson input_flags input_error)
  ```

  **C implementation:** [bson.c:2492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2492)

  Source: [bson.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-432) · [LMX adapter: document.lm2:21106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21106) · [bson.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-423) · [LMX adapter: document.lm2:21106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21106)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a91a6e7c6643e407).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:432 (mongo_c_driver: bson_validate_with_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-432) · [LMX adapter: document.lm2:21106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21106)

- [`document\bson\bson_validate_with_error_and_offset`](../../docs/core_catalog/bindings/document.lm2#L21145)

  **Call shape [`bson_validate_with_error_and_offset`](../../docs/core_catalog/bindings/document.lm2#L21145):**

  ```lm2
  document\bson\mongo_c_driver\bson_validate_with_error_and_offset(input_bson input_flags input_offset input_error)
  ```

  **C implementation:** [bson.c:2498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2498)

  Source: [bson.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-448) · [LMX adapter: document.lm2:21134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21134) · [bson.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-437) · [LMX adapter: document.lm2:21134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21134)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_893399d2ad94433b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:448 (mongo_c_driver: bson_validate_with_error_and_offset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-448) · [LMX adapter: document.lm2:21134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21134)

<a id="purpose-io"></a>
## Reading and writing

A reader consumes BSON documents sequentially from its source. Vector views separately read and write packed-array elements within the range represented by the view.

| Arguments | Meaning and use |
| --- | --- |
| `reader` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `view`, `element_count`, `vector_offset_elements`, `values_out`, `values` | A dense-vector view and an element array. element_count and vector_offset_elements count elements; view_out receives the constructed view. |
| `byte_count`, `vector_offset_bytes`, `packed_values_out`, `packed_values` | A vector’s binary/packed representation. Lengths and offsets named bytes/byte count bytes, separately from logical-element counts. |
| `reader`, `reached_eof` | Reader retains the position in a BSON sequence; reached_eof receives the end-of-input flag. |

- [`document\bson\bson_reader_destroy`](../../docs/core_catalog/bindings/document.lm2#L21599)

  **Call shape [`bson_reader_destroy`](../../docs/core_catalog/bindings/document.lm2#L21599):**

  ```lm2
  document\bson\mongo_c_driver\bson_reader_destroy(input_reader)
  ```

  **C implementation:** [bson-reader.c:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=en#line-631)

  Source: [bson-reader.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.h&lang=en#line-99) · [LMX adapter: document.lm2:21595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21595)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_530fa5aaf2af062d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_reader_read`](../../docs/core_catalog/bindings/document.lm2#L19927)

  **Call shape [`bson_reader_read`](../../docs/core_catalog/bindings/document.lm2#L19927):**

  ```lm2
  document\bson\mongo_c_driver\bson_reader_read(input_reader input_reached_eof)
  ```

  **C implementation:** [bson-reader.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=en#line-691)

  Source: [bson-reader.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.h&lang=en#line-105) · [LMX adapter: document.lm2:19920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19920)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a93f3f0b240c1035).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_reader_reset`](../../docs/core_catalog/bindings/document.lm2#L21605)

  --------------------------------------------------------------------------

  **Call shape [`bson_reader_reset`](../../docs/core_catalog/bindings/document.lm2#L21605):**

  ```lm2
  document\bson\mongo_c_driver\bson_reader_reset(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bson_reader_reset --

  Restore the reader to its initial state. Valid only for readers
  created with bson_reader_new_from_data.

  --------------------------------------------------------------------------

  </details>

  **C implementation:** [bson-reader.c:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=en#line-807)

  Source: [bson-reader.c:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=en#line-795) · [bson-reader.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.h&lang=en#line-109) · [LMX adapter: document.lm2:21595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21595)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cd991c412aca93ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_reader_tell`](../../docs/core_catalog/bindings/document.lm2#L21591)

  **Call shape [`bson_reader_tell`](../../docs/core_catalog/bindings/document.lm2#L21591):**

  ```lm2
  document\bson\mongo_c_driver\bson_reader_tell(input_reader)
  ```

  **C implementation:** [bson-reader.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=en#line-730)

  Source: [bson-reader.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.h&lang=en#line-107) · [LMX adapter: document.lm2:21586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21586)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ff0e9829707e4d03).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_float32_const_view_read`](../../docs/core_catalog/bindings/document.lm2#L18715)

  **Call shape [`bson_vector_float32_const_view_read`](../../docs/core_catalog/bindings/document.lm2#L18715):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_const_view_read(input_view input_values_out input_element_count input_vector_offset_elements)
  ```

  **Implementation in header:** [bson-vector.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-427) · [LMX adapter: document.lm2:18705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18705)

  Source: [bson-vector.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-427) · [LMX adapter: document.lm2:18705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18705)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_49738668c52ab27a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_float32_view_read`](../../docs/core_catalog/bindings/document.lm2#L18745)

  **Call shape [`bson_vector_float32_view_read`](../../docs/core_catalog/bindings/document.lm2#L18745):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_view_read(input_view input_values_out input_element_count input_vector_offset_elements)
  ```

  **Implementation in header:** [bson-vector.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-454) · [LMX adapter: document.lm2:18735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18735)

  Source: [bson-vector.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-454) · [LMX adapter: document.lm2:18735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18735)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_071a738bf19846f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_float32_view_write`](../../docs/core_catalog/bindings/document.lm2#L18730)

  **Call shape [`bson_vector_float32_view_write`](../../docs/core_catalog/bindings/document.lm2#L18730):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_view_write(input_view input_values input_element_count input_vector_offset_elements)
  ```

  **Implementation in header:** [bson-vector.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-464) · [LMX adapter: document.lm2:18720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18720)

  Source: [bson-vector.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-464) · [LMX adapter: document.lm2:18720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18720)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e5b2c30042a57bf6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_int8_const_view_read`](../../docs/core_catalog/bindings/document.lm2#L18760)

  **Call shape [`bson_vector_int8_const_view_read`](../../docs/core_catalog/bindings/document.lm2#L18760):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_const_view_read(input_view input_values_out input_element_count input_vector_offset_elements)
  ```

  **Implementation in header:** [bson-vector.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-380) · [LMX adapter: document.lm2:18750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18750)

  Source: [bson-vector.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-380) · [LMX adapter: document.lm2:18750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18750)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8b7f90294351613e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_int8_view_read`](../../docs/core_catalog/bindings/document.lm2#L18791)

  **Call shape [`bson_vector_int8_view_read`](../../docs/core_catalog/bindings/document.lm2#L18791):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_view_read(input_view input_values_out input_element_count input_vector_offset_elements)
  ```

  <a id="worked-capi_90d39ee2f8f07c6e"></a>
  **LMX example · `bson_vector_int8_view_read`**

  Record the answer from `bson_vector_int8_view_read` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := document\bson\mongo_c_driver\bson_vector_int8_view_read(view values_out element_count vector_offset_elements)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [bson-vector.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-397) · [LMX adapter: document.lm2:18780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18780)

  Source: [bson-vector.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-397) · [LMX adapter: document.lm2:18780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18780)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_90d39ee2f8f07c6e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_int8_view_write`](../../docs/core_catalog/bindings/document.lm2#L18775)

  **Call shape [`bson_vector_int8_view_write`](../../docs/core_catalog/bindings/document.lm2#L18775):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_view_write(input_view input_values input_element_count input_vector_offset_elements)
  ```

  **Implementation in header:** [bson-vector.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-407) · [LMX adapter: document.lm2:18765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18765)

  Source: [bson-vector.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-407) · [LMX adapter: document.lm2:18765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18765)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ff764d4190bd224a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_const_view_read_packed`](../../docs/core_catalog/bindings/document.lm2#L18821)

  **Call shape [`bson_vector_packed_bit_const_view_read_packed`](../../docs/core_catalog/bindings/document.lm2#L18821):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_const_view_read_packed(input_view input_packed_values_out input_byte_count input_vector_offset_bytes)
  ```

  **Implementation in header:** [bson-vector.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-491) · [LMX adapter: document.lm2:18811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18811)

  Source: [bson-vector.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-491) · [LMX adapter: document.lm2:18811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18811)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d9dbf36bd8f5f825).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_view_read_packed`](../../docs/core_catalog/bindings/document.lm2#L18881)

  **Call shape [`bson_vector_packed_bit_view_read_packed`](../../docs/core_catalog/bindings/document.lm2#L18881):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_view_read_packed(input_view input_packed_values_out input_byte_count input_vector_offset_bytes)
  ```

  **Implementation in header:** [bson-vector.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-508) · [LMX adapter: document.lm2:18871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18871)

  Source: [bson-vector.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-508) · [LMX adapter: document.lm2:18871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18871)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0a72c7dc0e57ee90).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_view_write_packed`](../../docs/core_catalog/bindings/document.lm2#L18866)

  **Call shape [`bson_vector_packed_bit_view_write_packed`](../../docs/core_catalog/bindings/document.lm2#L18866):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_view_write_packed(input_view input_packed_values input_byte_count input_vector_offset_bytes)
  ```

  **Implementation in header:** [bson-vector.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-518) · [LMX adapter: document.lm2:18856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18856)

  Source: [bson-vector.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-518) · [LMX adapter: document.lm2:18856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18856)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f8cd8f6b4ab95c83).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

<a id="purpose-resources"></a>
## Memory and contexts

Creation, copying and destruction determine ownership of a document and its memory. A view over external bytes depends on that buffer; allocated strings and documents have their own release functions.

### Documents and contexts

| Arguments | Meaning and use |
| --- | --- |
| `bson`, `context`, `ctx` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `mem`, `num_bytes`, `src`, `dst`, `length`, `total_size`, `steal` | Source document/bytes, copy destination, length or requested capacity. Steal operations transfer buffer ownership; a view over external memory does not take ownership of it. |

- [`document\bson\bson_bcon_magic`](../../docs/core_catalog/bindings/document.lm2#L21369)

  **Call shape [`bson_bcon_magic`](../../docs/core_catalog/bindings/document.lm2#L21369):**

  ```lm2
  document\bson\mongo_c_driver\bson_bcon_magic()
  ```

  **C implementation:** [bson-bcon.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=en#line-186)

  Source: [bson-bcon.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-241) · [LMX adapter: document.lm2:21364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21364)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2da404cb00ffaa6d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_bcone_magic`](../../docs/core_catalog/bindings/document.lm2#L21374)

  **Call shape [`bson_bcone_magic`](../../docs/core_catalog/bindings/document.lm2#L21374):**

  ```lm2
  document\bson\mongo_c_driver\bson_bcone_magic()
  ```

  **C implementation:** [bson-bcon.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=en#line-193)

  Source: [bson-bcon.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=en#line-243) · [LMX adapter: document.lm2:21364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21364)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_42961195e2900d40).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_context_destroy`](../../docs/core_catalog/bindings/document.lm2#L21521)

  **Call shape [`bson_context_destroy`](../../docs/core_catalog/bindings/document.lm2#L21521):**

  ```lm2
  document\bson\mongo_c_driver\bson_context_destroy(input_context)
  ```

  **C implementation:** [bson-context.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-context.c&lang=en#line-324)

  Source: [bson-context.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-context.h&lang=en#line-50) · [LMX adapter: document.lm2:21517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21517) · [bson-context.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-context.c&lang=en#line-324)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_28f9bee9cd4b332f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_destroy`](../../docs/core_catalog/bindings/document.lm2#L21643)

  **Upstream usage excerpt:**

  ```c
     b = BCON_NEW("hello", BCON_UTF8("bson!"));
     j = bson_as_canonical_extended_json(b, NULL);
     printf("%s\n", j);

     bson_free(j);
     bson_destroy(b);

     return 0;
  }
  ```

  Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`bson_destroy`](../../docs/core_catalog/bindings/document.lm2#L21643):**

  ```lm2
  document\bson\mongo_c_driver\bson_destroy(input_bson)
  ```

  **C implementation:** [bson.c:2173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2173)

  Source: [bson.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-312) · [LMX adapter: document.lm2:21639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21639) · [hello_bson.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fhello_bson.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a6e2a3766da26d22).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:312 (mongo_c_driver: bson_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-312) · [LMX adapter: document.lm2:21639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21639)

- [`document\bson\bson_destroy_with_steal`](../../docs/core_catalog/bindings/document.lm2#L20595)

  **Call shape [`bson_destroy_with_steal`](../../docs/core_catalog/bindings/document.lm2#L20595):**

  ```lm2
  document\bson\mongo_c_driver\bson_destroy_with_steal(input_bson input_steal input_length)
  ```

  **C implementation:** [bson.c:2281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2281)

  Source: [bson.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-341) · [LMX adapter: document.lm2:20586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20586) · [bson.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-323) · [LMX adapter: document.lm2:20586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20586)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_19f51a373b833db6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:341 (mongo_c_driver: bson_destroy_with_steal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-341) · [LMX adapter: document.lm2:20586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20586)

- [`document\bson\bson_realloc`](../../docs/core_catalog/bindings/document.lm2#L19159)

  **Call shape [`bson_realloc`](../../docs/core_catalog/bindings/document.lm2#L19159):**

  ```lm2
  document\bson\mongo_c_driver\bson_realloc(input_mem input_num_bytes)
  ```

  **C implementation:** [memory.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=en#line-331)

  Source: [memory.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=en#line-55) · [LMX adapter: document.lm2:19152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19152) · [memory.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=en#line-317)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_dca9b99ba2bc004e).

  **Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_realloc_ctx`](../../docs/core_catalog/bindings/document.lm2#L19183)

  **Call shape [`bson_realloc_ctx`](../../docs/core_catalog/bindings/document.lm2#L19183):**

  ```lm2
  document\bson\mongo_c_driver\bson_realloc_ctx(input_mem input_num_bytes input_ctx)
  ```

  **C implementation:** [memory.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=en#line-380)

  Source: [memory.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=en#line-57) · [LMX adapter: document.lm2:19174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19174) · [memory.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=en#line-366)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_546760db6d4ab1b2).

  **Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_reserve_buffer`](../../docs/core_catalog/bindings/document.lm2#L20636)

  **Call shape [`bson_reserve_buffer`](../../docs/core_catalog/bindings/document.lm2#L20636):**

  ```lm2
  document\bson\mongo_c_driver\bson_reserve_buffer(input_bson input_total_size)
  ```

  **C implementation:** [bson.c:2195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2195)

  Source: [bson.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-315) · [LMX adapter: document.lm2:20628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20628) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: document.lm2:20628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20628)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bfdef6ba1038f29e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:315 (mongo_c_driver: bson_reserve_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-315) · [LMX adapter: document.lm2:20628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20628)

- [`document\bson\bson_steal`](../../docs/core_catalog/bindings/document.lm2#L21655)

  **Call shape [`bson_steal`](../../docs/core_catalog/bindings/document.lm2#L21655):**

  ```lm2
  document\bson\mongo_c_driver\bson_steal(input_dst input_src)
  ```

  <a id="worked-capi_f89c3aedbc0fa77f"></a>
  **LMX example · `bson_steal`**

  Record the answer from `bson_steal` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := document\bson\mongo_c_driver\bson_steal(dst src)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [bson.c:2238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=en#line-2238)

  Source: [bson.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-318) · [LMX adapter: document.lm2:21647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21647) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=en#line-27) · [LMX adapter: document.lm2:21647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21647)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f89c3aedbc0fa77f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [C source: bson.h:318 (mongo_c_driver: bson_steal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=en#line-318) · [LMX adapter: document.lm2:21647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21647)

### Vector-data views

| Arguments | Meaning and use |
| --- | --- |
| `view`, `element_count`, `vector_offset_elements`, `unpacked_values_out`, `unpacked_values` | A dense-vector view and an element array. element_count and vector_offset_elements count elements; view_out receives the constructed view. |
| `byte_1` | A vector’s binary/packed representation. Lengths and offsets named bytes/byte count bytes, separately from logical-element counts. |

- [`document\bson\bson_vector_float32_binary_data_length`](../../docs/core_catalog/bindings/document.lm2#L22073)

  **Call shape [`bson_vector_float32_binary_data_length`](../../docs/core_catalog/bindings/document.lm2#L22073):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_binary_data_length(input_element_count)
  ```

  **Implementation in header:** [bson-vector.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-290) · [LMX adapter: document.lm2:22068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22068)

  Source: [bson-vector.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-290) · [LMX adapter: document.lm2:22068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22068)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8fa4cb0003d844c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_float32_const_view_length`](../../docs/core_catalog/bindings/document.lm2#L18330)

  **Call shape [`bson_vector_float32_const_view_length`](../../docs/core_catalog/bindings/document.lm2#L18330):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_const_view_length(input_view)
  ```

  **Implementation in header:** [bson-vector.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-322) · [LMX adapter: document.lm2:18325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18325)

  Source: [bson-vector.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-322) · [LMX adapter: document.lm2:18325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18325)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_aae533d3138c9d7a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_float32_view_length`](../../docs/core_catalog/bindings/document.lm2#L18361)

  **Call shape [`bson_vector_float32_view_length`](../../docs/core_catalog/bindings/document.lm2#L18361):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_view_length(input_view)
  ```

  **Implementation in header:** [bson-vector.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-328) · [LMX adapter: document.lm2:18356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18356)

  Source: [bson-vector.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-328) · [LMX adapter: document.lm2:18356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18356)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a694413a97304186).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_int8_binary_data_length`](../../docs/core_catalog/bindings/document.lm2#L22078)

  **Call shape [`bson_vector_int8_binary_data_length`](../../docs/core_catalog/bindings/document.lm2#L22078):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_binary_data_length(input_element_count)
  ```

  **Implementation in header:** [bson-vector.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-283) · [LMX adapter: document.lm2:22068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22068)

  Source: [bson-vector.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-283) · [LMX adapter: document.lm2:22068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22068)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f6dd3041ca17404f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_int8_const_view_length`](../../docs/core_catalog/bindings/document.lm2#L18392)

  **Call shape [`bson_vector_int8_const_view_length`](../../docs/core_catalog/bindings/document.lm2#L18392):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_const_view_length(input_view)
  ```

  **Implementation in header:** [bson-vector.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-310) · [LMX adapter: document.lm2:18387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18387)

  Source: [bson-vector.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-310) · [LMX adapter: document.lm2:18387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18387)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1a476afbe0805e3b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_int8_const_view_pointer`](../../docs/core_catalog/bindings/document.lm2#L18383)

  **Call shape [`bson_vector_int8_const_view_pointer`](../../docs/core_catalog/bindings/document.lm2#L18383):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_const_view_pointer(input_view)
  ```

  **Implementation in header:** [bson-vector.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-266) · [LMX adapter: document.lm2:18378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18378)

  Source: [bson-vector.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-266) · [LMX adapter: document.lm2:18378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18378)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_819ecd7973b6411b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_int8_view_length`](../../docs/core_catalog/bindings/document.lm2#L18432)

  **Call shape [`bson_vector_int8_view_length`](../../docs/core_catalog/bindings/document.lm2#L18432):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_view_length(input_view)
  ```

  <a id="worked-capi_bb82b5c5ae26e2db"></a>
  **LMX example · `bson_vector_int8_view_length`**

  Compare the result of `bson_vector_int8_view_length` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured := document\bson\mongo_c_driver\bson_vector_int8_view_length(view)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **Implementation in header:** [bson-vector.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-316) · [LMX adapter: document.lm2:18427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18427)

  Source: [bson-vector.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-316) · [LMX adapter: document.lm2:18427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18427)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bb82b5c5ae26e2db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_int8_view_pointer`](../../docs/core_catalog/bindings/document.lm2#L18423)

  **Call shape [`bson_vector_int8_view_pointer`](../../docs/core_catalog/bindings/document.lm2#L18423):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_view_pointer(input_view)
  ```

  **Implementation in header:** [bson-vector.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-274) · [LMX adapter: document.lm2:18418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18418)

  Source: [bson-vector.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-274) · [LMX adapter: document.lm2:18418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18418)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_000b0b5b3488b1ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_binary_data_length`](../../docs/core_catalog/bindings/document.lm2#L22083)

  **Call shape [`bson_vector_packed_bit_binary_data_length`](../../docs/core_catalog/bindings/document.lm2#L22083):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_binary_data_length(input_element_count)
  ```

  **Implementation in header:** [bson-vector.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-299) · [LMX adapter: document.lm2:22068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22068)

  Source: [bson-vector.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-299) · [LMX adapter: document.lm2:22068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22068)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_89f4665c901cb77c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_const_view_length`](../../docs/core_catalog/bindings/document.lm2#L18454)

  **Call shape [`bson_vector_packed_bit_const_view_length`](../../docs/core_catalog/bindings/document.lm2#L18454):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_const_view_length(input_view)
  ```

  **Implementation in header:** [bson-vector.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-367) · [LMX adapter: document.lm2:18449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18449)

  Source: [bson-vector.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-367) · [LMX adapter: document.lm2:18449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18449)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_52926d65db195ae6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_const_view_length_bytes`](../../docs/core_catalog/bindings/document.lm2#L18459)

  **Call shape [`bson_vector_packed_bit_const_view_length_bytes`](../../docs/core_catalog/bindings/document.lm2#L18459):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_const_view_length_bytes(input_view)
  ```

  **Implementation in header:** [bson-vector.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-334) · [LMX adapter: document.lm2:18449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18449)

  Source: [bson-vector.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-334) · [LMX adapter: document.lm2:18449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18449)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_71432da79d9af501).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_const_view_padding`](../../docs/core_catalog/bindings/document.lm2#L18464)

  **Call shape [`bson_vector_packed_bit_const_view_padding`](../../docs/core_catalog/bindings/document.lm2#L18464):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_const_view_padding(input_view)
  ```

  **Implementation in header:** [bson-vector.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-353) · [LMX adapter: document.lm2:18449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18449)

  Source: [bson-vector.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-353) · [LMX adapter: document.lm2:18449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18449)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_de3eb2f9cc7a610d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_const_view_unpack_bool`](../../docs/core_catalog/bindings/document.lm2#L18806)

  **Call shape [`bson_vector_packed_bit_const_view_unpack_bool`](../../docs/core_catalog/bindings/document.lm2#L18806):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_const_view_unpack_bool(input_view input_unpacked_values_out input_element_count input_vector_offset_elements)
  ```

  **Implementation in header:** [bson-vector.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-545) · [LMX adapter: document.lm2:18796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18796)

  Source: [bson-vector.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-545) · [LMX adapter: document.lm2:18796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18796)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_da9453cd8327d741).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_view_length`](../../docs/core_catalog/bindings/document.lm2#L18495)

  **Call shape [`bson_vector_packed_bit_view_length`](../../docs/core_catalog/bindings/document.lm2#L18495):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_view_length(input_view)
  ```

  **Implementation in header:** [bson-vector.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-373) · [LMX adapter: document.lm2:18490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18490)

  Source: [bson-vector.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-373) · [LMX adapter: document.lm2:18490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18490)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_584ea7a0fe10932f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_view_length_bytes`](../../docs/core_catalog/bindings/document.lm2#L18500)

  **Call shape [`bson_vector_packed_bit_view_length_bytes`](../../docs/core_catalog/bindings/document.lm2#L18500):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_view_length_bytes(input_view)
  ```

  **Implementation in header:** [bson-vector.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-340) · [LMX adapter: document.lm2:18490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18490)

  Source: [bson-vector.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-340) · [LMX adapter: document.lm2:18490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18490)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_78451cac02c23346).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_view_pack_bool`](../../docs/core_catalog/bindings/document.lm2#L18851)

  **Call shape [`bson_vector_packed_bit_view_pack_bool`](../../docs/core_catalog/bindings/document.lm2#L18851):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_view_pack_bool(input_view input_unpacked_values input_element_count input_vector_offset_elements)
  ```

  **Implementation in header:** [bson-vector.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-577) · [LMX adapter: document.lm2:18841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18841)

  Source: [bson-vector.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-577) · [LMX adapter: document.lm2:18841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18841)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_12cc31872596b9ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_view_padding`](../../docs/core_catalog/bindings/document.lm2#L18505)

  **Call shape [`bson_vector_packed_bit_view_padding`](../../docs/core_catalog/bindings/document.lm2#L18505):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_view_padding(input_view)
  ```

  **Implementation in header:** [bson-vector.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-361) · [LMX adapter: document.lm2:18490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18490)

  Source: [bson-vector.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-361) · [LMX adapter: document.lm2:18490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18490)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2ac84c13b13b1fda).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_view_unpack_bool`](../../docs/core_catalog/bindings/document.lm2#L18836)

  **Call shape [`bson_vector_packed_bit_view_unpack_bool`](../../docs/core_catalog/bindings/document.lm2#L18836):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_view_unpack_bool(input_view input_unpacked_values_out input_element_count input_vector_offset_elements)
  ```

  **Implementation in header:** [bson-vector.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-567) · [LMX adapter: document.lm2:18826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18826)

  Source: [bson-vector.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-567) · [LMX adapter: document.lm2:18826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18826)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5d00866c7dec6006).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_padding_from_header_byte_1`](../../docs/core_catalog/bindings/document.lm2#L22179)

  Implementation detail, not part of documented API.

  **Call shape [`bson_vector_padding_from_header_byte_1`](../../docs/core_catalog/bindings/document.lm2#L22179):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_padding_from_header_byte_1(input_byte_1)
  ```

  **Implementation in header:** [bson-vector.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-347) · [LMX adapter: document.lm2:22173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22173)

  Source: [bson-vector.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-345) · [LMX adapter: document.lm2:22173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22173) · [bson-vector.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=en#line-347) · [LMX adapter: document.lm2:22173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22173)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_03854bb73eabd964).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Memory and strings

| Arguments | Meaning and use |
| --- | --- |
| `str`, `size`, `num_bytes`, `mem`, `src`, `dst`, `buf` | Source document/bytes, copy destination, length or requested capacity. Steal operations transfer buffer ownership; a view over external memory does not take ownership of it. |
| `format`, `alignment`, `num_elems`, `elem_size`, `varargs`, `args`, `ap`, `strv` | Allocation alignment/element count/element size, a string format and values, or a numeric parsing base. Endptr points to the first unconsumed character. |

- [`document\bson\bson_aligned_alloc`](../../docs/core_catalog/bindings/document.lm2#L22058)

  **Call shape [`bson_aligned_alloc`](../../docs/core_catalog/bindings/document.lm2#L22058):**

  ```lm2
  document\bson\mongo_c_driver\bson_aligned_alloc(input_alignment input_num_bytes)
  ```

  **C implementation:** [memory.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=en#line-181)

  Source: [memory.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=en#line-47) · [LMX adapter: document.lm2:22052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22052) · [memory.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=en#line-167)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0dc0ec9621f3915e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_aligned_alloc0`](../../docs/core_catalog/bindings/document.lm2#L22064)

  **Call shape [`bson_aligned_alloc0`](../../docs/core_catalog/bindings/document.lm2#L22064):**

  ```lm2
  document\bson\mongo_c_driver\bson_aligned_alloc0(input_alignment input_num_bytes)
  ```

  **C implementation:** [memory.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=en#line-219)

  Source: [memory.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=en#line-49) · [LMX adapter: document.lm2:22052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22052) · [memory.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=en#line-205)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8523a42aa2053927).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_array_alloc`](../../docs/core_catalog/bindings/document.lm2#L22107)

  **Call shape [`bson_array_alloc`](../../docs/core_catalog/bindings/document.lm2#L22107):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_alloc(input_num_elems input_elem_size)
  ```

  **C implementation:** [memory.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=en#line-257)

  Source: [memory.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=en#line-51) · [LMX adapter: document.lm2:22101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22101) · [memory.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=en#line-247)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e6cf5a9def3d52b8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_array_alloc0`](../../docs/core_catalog/bindings/document.lm2#L22113)

  **Call shape [`bson_array_alloc0`](../../docs/core_catalog/bindings/document.lm2#L22113):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_alloc0(input_num_elems input_elem_size)
  ```

  **C implementation:** [memory.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=en#line-292)

  Source: [memory.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=en#line-53) · [LMX adapter: document.lm2:22101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22101) · [memory.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=en#line-279)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_de5be01d1056143a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_ascii_strtoll`](../../docs/core_catalog/bindings/document.lm2#L18963)

  --------------------------------------------------------------------------

  **Result:** The result of the conversion.

  Side effects:
  errno will be set on error.

  --------------------------------------------------------------------------

  **Call shape [`bson_ascii_strtoll`](../../docs/core_catalog/bindings/document.lm2#L18963):**

  ```lm2
  document\bson\mongo_c_driver\bson_ascii_strtoll(input_str input_endptr input_base)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bson_ascii_strtoll --

  A portable strtoll.

  Convert a string to a 64-bit signed integer according to the given
  , which must be 16, 10, or 8. Leading whitespace will be ignored.

  If base is 0 is passed in, the base is inferred from the string's
  leading characters. Base-16 numbers start with "0x" or "0X", base-8
  numbers start with "0", base-10 numbers start with a digit from 1 to 9.

  If `is` not NULL, it will be assigned the address of the first invalid
  character of @s, or its null terminating byte if the entire string was
  valid.

  If an invalid value is encountered, errno will be set to EINVAL and
  zero will be returned. If the number is out of range, errno is set to
  ERANGE and LLONG_MAX or LLONG_MIN is returned.

  </details>

  **C implementation:** [bson-string.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=en#line-432)

  Source: [bson-string.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=en#line-400) · [bson-string.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=en#line-60) · [LMX adapter: document.lm2:18951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18951)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ed2b18609a08565d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_error_clear`](../../docs/core_catalog/bindings/document.lm2#L21532)

  Reset the content of a bson_error_t to indicate no error.

  **Call shape [`bson_error_clear`](../../docs/core_catalog/bindings/document.lm2#L21532):**

  ```lm2
  document\bson\mongo_c_driver\bson_error_clear(input_error)
  ```

  **Implementation in header:** [error.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-60) · [LMX adapter: document.lm2:21526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21526)

  Source: [error.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-50) · [LMX adapter: document.lm2:21526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21526) · [error.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-60) · [LMX adapter: document.lm2:21526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21526)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1bee20b5b919b4c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_free`](../../docs/core_catalog/bindings/document.lm2#L21456)

  **Upstream usage excerpt:**

  ```c

     b = BCON_NEW("hello", BCON_UTF8("bson!"));
     j = bson_as_canonical_extended_json(b, NULL);
     printf("%s\n", j);

     bson_free(j);
     bson_destroy(b);

     return 0;
  }
  ```

  Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`bson_free`](../../docs/core_catalog/bindings/document.lm2#L21456):**

  ```lm2
  document\bson\mongo_c_driver\bson_free(input_mem)
  ```

  **C implementation:** [memory.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=en#line-413)

  Source: [memory.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=en#line-59) · [LMX adapter: document.lm2:21452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21452) · [hello_bson.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fhello_bson.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ce721265f77302ba).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_gettimeofday`](../../docs/core_catalog/bindings/document.lm2#L22047)

  **Call shape [`bson_gettimeofday`](../../docs/core_catalog/bindings/document.lm2#L22047):**

  ```lm2
  document\bson\mongo_c_driver\bson_gettimeofday(input_tv)
  ```

  **C implementation:** [bson-clock.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-clock.c&lang=en#line-49)

  Source: [bson-clock.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-clock.h&lang=en#line-35) · [LMX adapter: document.lm2:22042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22042)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_01dd1d52d8504049).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_isspace`](../../docs/core_catalog/bindings/document.lm2#L18651)

  **Call shape [`bson_isspace`](../../docs/core_catalog/bindings/document.lm2#L18651):**

  ```lm2
  document\bson\mongo_c_driver\bson_isspace(input_c)
  ```

  <a id="worked-capi_066c3c725df59ae6"></a>
  **LMX example · `bson_isspace`**

  Record the answer from `bson_isspace` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := document\bson\mongo_c_driver\bson_isspace(c)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [bson-string.c:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=en#line-552)

  Source: [bson-string.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=en#line-66) · [LMX adapter: document.lm2:18646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18646)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_066c3c725df59ae6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_malloc`](../../docs/core_catalog/bindings/document.lm2#L22092)

  **Call shape [`bson_malloc`](../../docs/core_catalog/bindings/document.lm2#L22092):**

  ```lm2
  document\bson\mongo_c_driver\bson_malloc(input_num_bytes)
  ```

  **C implementation:** [memory.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=en#line-101)

  Source: [memory.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=en#line-43) · [LMX adapter: document.lm2:22087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22087) · [memory.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=en#line-88)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_321d694deec0d88f).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_malloc0`](../../docs/core_catalog/bindings/document.lm2#L22097)

  **Call shape [`bson_malloc0`](../../docs/core_catalog/bindings/document.lm2#L22097):**

  ```lm2
  document\bson\mongo_c_driver\bson_malloc0(input_num_bytes)
  ```

  **C implementation:** [memory.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=en#line-139)

  Source: [memory.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=en#line-45) · [LMX adapter: document.lm2:22087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22087) · [memory.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=en#line-126)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fc2459ffeddf997d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_mem_restore_vtable`](../../docs/core_catalog/bindings/document.lm2#L21447)

  **Call shape [`bson_mem_restore_vtable`](../../docs/core_catalog/bindings/document.lm2#L21447):**

  ```lm2
  document\bson\mongo_c_driver\bson_mem_restore_vtable()
  ```

  **C implementation:** [memory.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=en#line-502)

  Source: [memory.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=en#line-41) · [LMX adapter: document.lm2:21443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21443)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e1e33f9faac13c42).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_snprintf`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_778040cac0392684)

  **Call form `bson_snprintf`:** variadic arguments require a finite typed specialization

  **C implementation:** [bson-string.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=en#line-382)

  Source: [bson-string.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=en#line-51) · [LMX description: databases_mongo_c_driver.lmx:1312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1312)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_778040cac0392684).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_strcasecmp`](../../docs/core_catalog/bindings/document.lm2#L18566)

  **Call shape [`bson_strcasecmp`](../../docs/core_catalog/bindings/document.lm2#L18566):**

  ```lm2
  document\bson\mongo_c_driver\bson_strcasecmp(input_s1 input_s2)
  ```

  **C implementation:** [bson-string.c:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=en#line-541)

  Source: [bson-string.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=en#line-63) · [LMX adapter: document.lm2:18560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18560)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8cfc1764244052f0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_strdup`](../../docs/core_catalog/bindings/document.lm2#L18575)

  **Upstream usage excerpt:**

  ```c
  mongoc_init();

  port = (argc == 3) ? atoi(argv[2]) : 27017;

  if (!strncmp(argv[1], "mongodb://", 10) || !strncmp(argv[1], "mongodb+srv://", 14)) {
     host_and_port = bson_strdup(argv[1]);
  } else {
     host_and_port = bson_strdup_printf("mongodb://%s:%hu", argv[1], port);
  }

  uri = mongoc_uri_new_with_error(host_and_port, &error);
  if (!uri) {
     fprintf(stderr,
  ```

  Use an isolated MongoDB instance with no TLS or SCRAM requirement. Supply its address on the command line. Example license — Apache-2.0 plus bundled third-party notices.

  **Call shape [`bson_strdup`](../../docs/core_catalog/bindings/document.lm2#L18575):**

  ```lm2
  document\bson\mongo_c_driver\bson_strdup(input_str)
  ```

  **C implementation:** [bson-string.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=en#line-55)

  Source: [bson-string.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=en#line-33) · [LMX adapter: document.lm2:18570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18570) · [mongoc-ping.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fmongoc-ping.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b8d3f61ecb807f09).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_strdup_printf`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5d22b1f93b2295e8)

  **Call form `bson_strdup_printf`:** variadic arguments require a finite typed specialization

  **Upstream usage excerpt:**

  ```c
  port = (argc == 3) ? atoi(argv[2]) : 27017;

  if (!strncmp(argv[1], "mongodb://", 10) || !strncmp(argv[1], "mongodb+srv://", 14)) {
     host_and_port = bson_strdup(argv[1]);
  } else {
     host_and_port = bson_strdup_printf("mongodb://%s:%hu", argv[1], port);
  }

  uri = mongoc_uri_new_with_error(host_and_port, &error);
  if (!uri) {
     fprintf(stderr,
             "failed to parse URI\n"
             "error message: %s\n",
  ```

  Use an isolated MongoDB instance with no TLS or SCRAM requirement. Supply its address on the command line. Example license — Apache-2.0 plus bundled third-party notices.

  **C implementation:** [bson-string.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=en#line-144)

  Source: [bson-string.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=en#line-36) · [LMX description: databases_mongo_c_driver.lmx:1318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=en#line-1318) · [mongoc-ping.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fmongoc-ping.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5d22b1f93b2295e8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_strdupv_printf`](../../docs/core_catalog/bindings/document.lm2#L19023)

  **Call shape [`bson_strdupv_printf`](../../docs/core_catalog/bindings/document.lm2#L19023):**

  ```lm2
  document\bson\mongo_c_driver\bson_strdupv_printf(input_format input_args)
  ```

  **C implementation:** [bson-string.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=en#line-94)

  Source: [bson-string.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=en#line-39) · [LMX adapter: document.lm2:19016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19016)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a398e58eaba01f15).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_strerror_r`](../../docs/core_catalog/bindings/document.lm2#L19098)

  **Call shape [`bson_strerror_r`](../../docs/core_catalog/bindings/document.lm2#L19098):**

  ```lm2
  document\bson\mongo_c_driver\bson_strerror_r(input_err_code input_buf input_buflen)
  ```

  **C implementation:** [error.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.c&lang=en#line-108)

  Source: [error.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=en#line-48) · [LMX adapter: document.lm2:19089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19089)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1a72513c40a92232).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_strfreev`](../../docs/core_catalog/bindings/document.lm2#L22037)

  **Call shape [`bson_strfreev`](../../docs/core_catalog/bindings/document.lm2#L22037):**

  ```lm2
  document\bson\mongo_c_driver\bson_strfreev(input_strv)
  ```

  **C implementation:** [bson-string.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=en#line-209)

  Source: [bson-string.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=en#line-54) · [LMX adapter: document.lm2:22033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-22033)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e0b229260942ada1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_strncpy`](../../docs/core_catalog/bindings/document.lm2#L20826)

  **Call shape [`bson_strncpy`](../../docs/core_catalog/bindings/document.lm2#L20826):**

  ```lm2
  document\bson\mongo_c_driver\bson_strncpy(input_dst input_src input_size)
  ```

  **C implementation:** [bson-string.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=en#line-277)

  Source: [bson-string.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=en#line-45) · [LMX adapter: document.lm2:20818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20818)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bf099c62810f0df3).

  **Further reading:** [DevDocs: strncpy (related C operation)](https://devdocs.io/c/string/byte/strncpy) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_strndup`](../../docs/core_catalog/bindings/document.lm2#L18997)

  **Call shape [`bson_strndup`](../../docs/core_catalog/bindings/document.lm2#L18997):**

  ```lm2
  document\bson\mongo_c_driver\bson_strndup(input_str input_n_bytes)
  ```

  **C implementation:** [bson-string.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=en#line-177)

  Source: [bson-string.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=en#line-42) · [LMX adapter: document.lm2:18990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18990)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4e72824d94d09843).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_strnlen`](../../docs/core_catalog/bindings/document.lm2#L18975)

  **Call shape [`bson_strnlen`](../../docs/core_catalog/bindings/document.lm2#L18975):**

  ```lm2
  document\bson\mongo_c_driver\bson_strnlen(input_s input_maxlen)
  ```

  **C implementation:** [bson-string.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=en#line-238)

  Source: [bson-string.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=en#line-57) · [LMX adapter: document.lm2:18968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-18968)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6b4bafea9a23068a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_uint32_to_string`](../../docs/core_catalog/bindings/document.lm2#L21360)

  **Call shape [`bson_uint32_to_string`](../../docs/core_catalog/bindings/document.lm2#L21360):**

  ```lm2
  document\bson\mongo_c_driver\bson_uint32_to_string(input_value input_strptr input_str input_size)
  ```

  **C implementation:** [bson-keys.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-keys.c&lang=en#line-128)

  Source: [bson-keys.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-keys.h&lang=en#line-32) · [LMX adapter: document.lm2:21349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-21349) · [bson-keys.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-keys.c&lang=en#line-113)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2ca1bf6dc6048906).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vsnprintf`](../../docs/core_catalog/bindings/document.lm2#L20842)

  **Call shape [`bson_vsnprintf`](../../docs/core_catalog/bindings/document.lm2#L20842):**

  ```lm2
  document\bson\mongo_c_driver\bson_vsnprintf(input_str input_size input_format input_ap)
  ```

  **C implementation:** [bson-string.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=en#line-321)

  Source: [bson-string.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=en#line-48) · [LMX adapter: document.lm2:20831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-20831)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a8b9a1ea0a24e75a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_zero_free`](../../docs/core_catalog/bindings/document.lm2#L19169)

  **Call shape [`bson_zero_free`](../../docs/core_catalog/bindings/document.lm2#L19169):**

  ```lm2
  document\bson\mongo_c_driver\bson_zero_free(input_mem input_size)
  ```

  **C implementation:** [memory.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=en#line-442)

  Source: [memory.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=en#line-61) · [LMX adapter: document.lm2:19163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-19163) · [memory.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=en#line-429)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2ca7242b6effe33b).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: BSON](https://en.wikipedia.org/wiki/BSON) · [Wikipedia: MongoDB](https://en.wikipedia.org/wiki/MongoDB) · [Repository: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

[All operator groups](../operators.en.md)
