# BSON documents

BSON documents — the libbson library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\bson`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libbson | [Help](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L16721) | Building, traversing and validating BSON, including Decimal128, OID and vector values. |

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

- [`document\bson\bson_array_builder_append_array`](../../docs/core_catalog/bindings/document.lm2#L18445)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_array(bab := input_bab; array := input_array)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:597](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L597)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ada667ccff964679).

- [`document\bson\bson_array_builder_append_array_builder_begin`](../../docs/core_catalog/bindings/document.lm2#L18610)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_array_builder_begin(bab := input_bab; child := input_child)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:1262](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L1262)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5c25ab3cfc0c7ece).

- [`document\bson\bson_array_builder_append_array_builder_end`](../../docs/core_catalog/bindings/document.lm2#L19987)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_array_builder_end(bab := input_bab; child := input_child)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:1268](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L1268)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1364a91bc3c4e77f).

- [`document\bson\bson_array_builder_append_array_from_vector`](../../docs/core_catalog/bindings/document.lm2#L18468)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_array_from_vector(bab := input_bab; iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:616](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L616)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_927350e4683dedc4).

- [`document\bson\bson_array_builder_append_binary`](../../docs/core_catalog/bindings/document.lm2#L18305)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_binary(bab := input_bab; subtype := input_subtype; binary := input_binary; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:638](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L638)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2dd22ac80be014e1).

- [`document\bson\bson_array_builder_append_binary_uninit`](../../docs/core_catalog/bindings/document.lm2#L18321)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_binary_uninit(bab := input_bab; subtype := input_subtype; binary := input_binary; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:662](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L662)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_94b88d2df2cdbbbe).

- [`document\bson\bson_array_builder_append_bool`](../../docs/core_catalog/bindings/document.lm2#L18289)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_bool(bab := input_bab; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:683](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L683)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b809e34ea9bed012).

- [`document\bson\bson_array_builder_append_code`](../../docs/core_catalog/bindings/document.lm2#L18519)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_code(bab := input_bab; javascript := input_javascript)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:702](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L702)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_744621fcfc374fd4).

- [`document\bson\bson_array_builder_append_code_with_scope`](../../docs/core_catalog/bindings/document.lm2#L18381)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_code_with_scope(bab := input_bab; javascript := input_javascript; scope := input_scope)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:723](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L723)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a84c1cd60bef3251).

- [`document\bson\bson_array_builder_append_date_time`](../../docs/core_catalog/bindings/document.lm2#L18345)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_date_time(bab := input_bab; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:1189](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L1189)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_82da6e1d320c24ca).

- [`document\bson\bson_array_builder_append_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L18421)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_dbpointer(bab := input_bab; collection := input_collection; oid := input_oid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:743](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L743)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1c5d02e3f433b13c).

- [`document\bson\bson_array_builder_append_decimal128`](../../docs/core_catalog/bindings/document.lm2#L18486)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_decimal128(bab := input_bab; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:921](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L921)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bf2bf15d5520b0d3).

- [`document\bson\bson_array_builder_append_document`](../../docs/core_catalog/bindings/document.lm2#L18456)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_document(bab := input_bab; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:779](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L779)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d2f50ece0a4a49e3).

- [`document\bson\bson_array_builder_append_document_begin`](../../docs/core_catalog/bindings/document.lm2#L18581)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_document_begin(bab := input_bab; child := input_child)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:804](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L804)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_02519f4e88645b68).

- [`document\bson\bson_array_builder_append_document_end`](../../docs/core_catalog/bindings/document.lm2#L18587)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_document_end(bab := input_bab; child := input_child)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:820](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L820)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f646393ffb18ced4).

- [`document\bson\bson_array_builder_append_double`](../../docs/core_catalog/bindings/document.lm2#L18569)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_double(bab := input_bab; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:760](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L760)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2bc765e694217ebe).

- [`document\bson\bson_array_builder_append_int32`](../../docs/core_catalog/bindings/document.lm2#L18333)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0 plus bundled third-party notices. Execution: NOT_RUN.

  Source: [bson.h:885](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L885) · [creating.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/mongo_c_driver/src/libbson/examples/creating.c#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7313b4768635e3aa).

- [`document\bson\bson_array_builder_append_int64`](../../docs/core_catalog/bindings/document.lm2#L18351)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_int64(bab := input_bab; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:903](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L903)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9827922c69fd775e).

- [`document\bson\bson_array_builder_append_iter`](../../docs/core_catalog/bindings/document.lm2#L18474)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_iter(bab := input_bab; iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:941](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L941)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_15d022f970615990).

- [`document\bson\bson_array_builder_append_maxkey`](../../docs/core_catalog/bindings/document.lm2#L19996)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_maxkey(bab := input_bab)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:981](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L981)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_75b6f878e5dc252a).

- [`document\bson\bson_array_builder_append_minkey`](../../docs/core_catalog/bindings/document.lm2#L20001)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_minkey(bab := input_bab)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:961](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L961)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_75ddf02020f1d6d6).

- [`document\bson\bson_array_builder_append_now_utc`](../../docs/core_catalog/bindings/document.lm2#L20006)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_now_utc(bab := input_bab)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:1208](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L1208)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1813a6c5ed51c3b1).

- [`document\bson\bson_array_builder_append_null`](../../docs/core_catalog/bindings/document.lm2#L20011)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_null(bab := input_bab)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:998](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L998)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_987a0345c0bb7f75).

- [`document\bson\bson_array_builder_append_oid`](../../docs/core_catalog/bindings/document.lm2#L18393)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_oid(bab := input_bab; oid := input_oid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:1017](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L1017)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b80c74849c899d21).

- [`document\bson\bson_array_builder_append_regex`](../../docs/core_catalog/bindings/document.lm2#L18407)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_regex(bab := input_bab; regex := input_regex; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:1048](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L1048)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a170a646e14d11bb).

- [`document\bson\bson_array_builder_append_regex_w_len`](../../docs/core_catalog/bindings/document.lm2#L18367)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_regex_w_len(bab := input_bab; regex := input_regex; regex_length := input_regex_length; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:1080](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L1080)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6d244af6a444dec0).

- [`document\bson\bson_array_builder_append_symbol`](../../docs/core_catalog/bindings/document.lm2#L18500)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_symbol(bab := input_bab; value := input_value; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:1130](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L1130)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e333da4f0f148b7c).

- [`document\bson\bson_array_builder_append_time_t`](../../docs/core_catalog/bindings/document.lm2#L18543)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_time_t(bab := input_bab; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:1151](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L1151)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_02f36d7e30c2a10a).

- [`document\bson\bson_array_builder_append_timestamp`](../../docs/core_catalog/bindings/document.lm2#L18557)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_timestamp(bab := input_bab; timestamp := input_timestamp; increment := input_increment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:1232](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L1232)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_27818f210082feaf).

- [`document\bson\bson_array_builder_append_timeval`](../../docs/core_catalog/bindings/document.lm2#L18531)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_timeval(bab := input_bab; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:1170](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L1170)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_57c8cb9d5b173f1e).

- [`document\bson\bson_array_builder_append_undefined`](../../docs/core_catalog/bindings/document.lm2#L20016)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_undefined(bab := input_bab)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:1251](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L1251)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_895a48be22855a86).

- [`document\bson\bson_array_builder_append_utf8`](../../docs/core_catalog/bindings/document.lm2#L18507)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_utf8(bab := input_bab; value := input_value; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:1106](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L1106)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_17cef4508d5295d1).

- [`document\bson\bson_array_builder_append_value`](../../docs/core_catalog/bindings/document.lm2#L18433)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_value(bab := input_bab; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:577](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L577)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_48ac620a98d1d7dd).

- [`document\bson\bson_array_builder_append_vector_elements`](../../docs/core_catalog/bindings/document.lm2#L18152)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_vector_elements(builder := input_builder; iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:193](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L193)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_018836c37459d594).

- [`document\bson\bson_array_builder_append_vector_float32_elements`](../../docs/core_catalog/bindings/document.lm2#L18116)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_vector_float32_elements(builder := input_builder; view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:185](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4f1d6d129e0f4981).

- [`document\bson\bson_array_builder_append_vector_int8_elements`](../../docs/core_catalog/bindings/document.lm2#L18128)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_vector_int8_elements(builder := input_builder; view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:181](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L181)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8ce0626cbfc14827).

- [`document\bson\bson_array_builder_append_vector_packed_bit_elements`](../../docs/core_catalog/bindings/document.lm2#L18140)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_vector_packed_bit_elements(builder := input_builder; view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:189](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L189)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_02db472fe81aa4f8).

- [`document\bson\bson_array_builder_build`](../../docs/core_catalog/bindings/document.lm2#L18598)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0 plus bundled third-party notices. Execution: NOT_RUN.

  Source: [bson.h:566](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L566) · [creating.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/mongo_c_driver/src/libbson/examples/creating.c#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cde2fb8373c7681f).

- [`document\bson\bson_array_builder_destroy`](../../docs/core_catalog/bindings/document.lm2#L20024)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0 plus bundled third-party notices. Execution: NOT_RUN.

  Source: [bson.h:569](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L569) · [creating.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/mongo_c_driver/src/libbson/examples/creating.c#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f1af81c47ed0e607).

- [`document\bson\bson_array_builder_new`](../../docs/core_catalog/bindings/document.lm2#L19941)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0 plus bundled third-party notices. Execution: NOT_RUN.

  Source: [bson.h:557](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L557) · [bson.h:561](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L561)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c4b770e8779e3486).

### Dense vector values

| Arguments | Meaning and use |
| --- | --- |
| `bson`, `iter` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `key`, `key_length` | Field name and its byte length; key_length accepts −1 for NUL-terminated text. dotkey is a descendant-search path, and first_exclude begins the excluded-key list for copying. |
| `view_out`, `view`, `element_count` | A dense-vector view and an element array. element_count and vector_offset_elements count elements; view_out receives the constructed view. |
| `binary_data`, `binary_data_len` | A vector’s binary/packed representation. Lengths and offsets named bytes/byte count bytes, separately from logical-element counts. |

- [`document\bson\bson_append_array_from_vector`](../../docs/core_catalog/bindings/document.lm2#L19118)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_array_from_vector(bson := input_bson; key := input_key; key_length := input_key_length; iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:611](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L611)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_288d72de02d1e680).

- [`document\bson\bson_append_array_from_vector_float32`](../../docs/core_catalog/bindings/document.lm2#L19480)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_array_from_vector_float32(bson := input_bson; key := input_key; key_length := input_key_length; view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:247](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b800bef23686e8c4).

- [`document\bson\bson_append_array_from_vector_int8`](../../docs/core_catalog/bindings/document.lm2#L19448)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_array_from_vector_int8(bson := input_bson; key := input_key; key_length := input_key_length; view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:241](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3dc26361beef8dcf).

- [`document\bson\bson_append_array_from_vector_packed_bit`](../../docs/core_catalog/bindings/document.lm2#L19464)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_array_from_vector_packed_bit(bson := input_bson; key := input_key; key_length := input_key_length; view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:256](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L256)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0d4f44d286916fcd).

- [`document\bson\bson_append_vector_float32_from_array`](../../docs/core_catalog/bindings/document.lm2#L19299)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_vector_float32_from_array(bson := input_bson; key := input_key; key_length := input_key_length; iter := input_iter; error := input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:226](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L226)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f9675704973f5bb5).

- [`document\bson\bson_append_vector_float32_uninit`](../../docs/core_catalog/bindings/document.lm2#L19162)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_vector_float32_uninit(bson := input_bson; key := input_key; key_length := input_key_length; element_count := input_element_count; view_out := input_view_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:204](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L204)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_114a3b2594e916da).

- [`document\bson\bson_append_vector_int8_from_array`](../../docs/core_catalog/bindings/document.lm2#L19308)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_vector_int8_from_array(bson := input_bson; key := input_key; key_length := input_key_length; iter := input_iter; error := input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:219](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L219)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1b2f6c5788750083).

- [`document\bson\bson_append_vector_int8_uninit`](../../docs/core_catalog/bindings/document.lm2#L19335)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_vector_int8_uninit(bson := input_bson; key := input_key; key_length := input_key_length; element_count := input_element_count; view_out := input_view_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:197](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L197)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2d3c96f5cd9442dc).

- [`document\bson\bson_append_vector_packed_bit_from_array`](../../docs/core_catalog/bindings/document.lm2#L19317)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_vector_packed_bit_from_array(bson := input_bson; key := input_key; key_length := input_key_length; iter := input_iter; error := input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:233](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_54e4bbfa7ba0ab29).

- [`document\bson\bson_append_vector_packed_bit_uninit`](../../docs/core_catalog/bindings/document.lm2#L19369)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_vector_packed_bit_uninit(bson := input_bson; key := input_key; key_length := input_key_length; element_count := input_element_count; view_out := input_view_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:211](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_aa68d0d4fb004f31).

- [`document\bson\bson_vector_float32_const_view_init`](../../docs/core_catalog/bindings/document.lm2#L19662)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_const_view_init(view_out := input_view_out; binary_data := input_binary_data; binary_data_len := input_binary_data_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:146](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fbae0889daf04f65).

- [`document\bson\bson_vector_float32_view_init`](../../docs/core_catalog/bindings/document.lm2#L19700)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_view_init(view_out := input_view_out; binary_data := input_binary_data; binary_data_len := input_binary_data_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:142](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a973af5d055014c7).

- [`document\bson\bson_vector_int8_const_view_init`](../../docs/core_catalog/bindings/document.lm2#L19714)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_const_view_init(view_out := input_view_out; binary_data := input_binary_data; binary_data_len := input_binary_data_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:137](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L137)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3d8c9848db716794).

- [`document\bson\bson_vector_int8_view_init`](../../docs/core_catalog/bindings/document.lm2#L19752)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_view_init(view_out := input_view_out; binary_data := input_binary_data; binary_data_len := input_binary_data_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:134](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a86ca992f2b71f1b).

- [`document\bson\bson_vector_packed_bit_const_view_init`](../../docs/core_catalog/bindings/document.lm2#L19766)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_const_view_init(view_out := input_view_out; binary_data := input_binary_data; binary_data_len := input_binary_data_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:156](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6953c3b99a81e101).

- [`document\bson\bson_vector_packed_bit_view_init`](../../docs/core_catalog/bindings/document.lm2#L19804)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_view_init(view_out := input_view_out; binary_data := input_binary_data; binary_data_len := input_binary_data_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:151](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2780fc8e44cb9b5f).

### Nested documents and arrays

| Arguments | Meaning and use |
| --- | --- |
| `bson` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `key`, `key_length` | Field name and its byte length; key_length accepts −1 for NUL-terminated text. dotkey is a descendant-search path, and first_exclude begins the excluded-key list for copying. |
| `child`, `value`, `array` | A value, prepared array/document or child document for a begin/end pair. Child is built in the parent’s storage and completed by the matching end operation. |

- [`document\bson\bson_append_array`](../../docs/core_catalog/bindings/document.lm2#L19198)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_array(bson := input_bson; key := input_key; key_length := input_key_length; array := input_array)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:592](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L592)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c23578a4abd3540b).

- [`document\bson\bson_append_array_begin`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_86d8096c51438810)

  **Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  Source: [bson.h:846](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L846)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_86d8096c51438810).

- [`document\bson\bson_append_array_builder_begin`](../../docs/core_catalog/bindings/document.lm2#L19062)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0 plus bundled third-party notices. Execution: NOT_RUN.

  Source: [bson.h:1257](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L1257) · [creating.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/mongo_c_driver/src/libbson/examples/creating.c#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_de0321af91c5d9ba).

- [`document\bson\bson_append_array_builder_end`](../../docs/core_catalog/bindings/document.lm2#L19648)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0 plus bundled third-party notices. Execution: NOT_RUN.

  Source: [bson.h:1265](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L1265) · [creating.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/mongo_c_driver/src/libbson/examples/creating.c#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fad70e7a6561a1c0).

- [`document\bson\bson_append_array_end`](../../docs/core_catalog/bindings/document.lm2#L20139)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_array_end(bson := input_bson; child := input_child)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:866](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L866)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cee4358a3d95c185).

- [`document\bson\bson_append_array_unsafe_begin`](../../docs/core_catalog/bindings/document.lm2#L19078)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_array_unsafe_begin(bson := input_bson; key := input_key; key_length := input_key_length; child := input_child)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:851](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L851)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_625e160f57c04665).

- [`document\bson\bson_append_document`](../../docs/core_catalog/bindings/document.lm2#L19213)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_document(bson := input_bson; key := input_key; key_length := input_key_length; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:774](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L774)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_aa3cdd1915db9347).

- [`document\bson\bson_append_document_begin`](../../docs/core_catalog/bindings/document.lm2#L19086)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0 plus bundled third-party notices. Execution: NOT_RUN.

  Source: [bson.h:799](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L799) · [creating.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/mongo_c_driver/src/libbson/examples/creating.c#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d6e24f4e86509837).

- [`document\bson\bson_append_document_end`](../../docs/core_catalog/bindings/document.lm2#L20145)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0 plus bundled third-party notices. Execution: NOT_RUN.

  Source: [bson.h:817](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L817) · [creating.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/mongo_c_driver/src/libbson/examples/creating.c#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_47cb74e6dc38adfb).

### Scalar fields

| Arguments | Meaning and use |
| --- | --- |
| `bson`, `iter` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `key`, `key_length` | Field name and its byte length; key_length accepts −1 for NUL-terminated text. dotkey is a descendant-search path, and first_exclude begins the excluded-key list for copying. |
| `value`, `scope`, `iter` | A value, prepared array/document or child document for a begin/end pair. Child is built in the parent’s storage and completed by the matching end operation. |
| `length`, `binary`, `subtype`, `javascript`, `oid`, `regex`, `options`, `regex_length` | The chosen BSON type’s contents: binary data with subtype/length, ObjectId, regex/options or a timestamp with seconds and increment. |

- [`document\bson\bson_append_binary`](../../docs/core_catalog/bindings/document.lm2#L19030)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_binary(bson := input_bson; key := input_key; key_length := input_key_length; subtype := input_subtype; binary := input_binary; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:632](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L632)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3ad0c947acc27329).

- [`document\bson\bson_append_binary_uninit`](../../docs/core_catalog/bindings/document.lm2#L19249)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_binary_uninit(bson := input_bson; key := input_key; key_length := input_key_length; subtype := input_subtype; binary := input_binary; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:655](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L655)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_330949e13a7a6b60).

- [`document\bson\bson_append_bool`](../../docs/core_catalog/bindings/document.lm2#L19538)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_bool(bson := input_bson; key := input_key; key_length := input_key_length; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:678](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L678)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8da70cb5a688286d).

- [`document\bson\bson_append_code`](../../docs/core_catalog/bindings/document.lm2#L19046)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_code(bson := input_bson; key := input_key; key_length := input_key_length; javascript := input_javascript)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:697](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L697)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f7c39bdd1c4a3bcd).

- [`document\bson\bson_append_code_with_scope`](../../docs/core_catalog/bindings/document.lm2#L19405)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_code_with_scope(bson := input_bson; key := input_key; key_length := input_key_length; javascript := input_javascript; scope := input_scope)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:717](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L717)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f634c5b11530df6e).

- [`document\bson\bson_append_date_time`](../../docs/core_catalog/bindings/document.lm2#L19570)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_date_time(bson := input_bson; key := input_key; key_length := input_key_length; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:1184](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L1184)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c58e7c8009ab340e).

- [`document\bson\bson_append_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L19010)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_dbpointer(bson := input_bson; key := input_key; key_length := input_key_length; collection := input_collection; oid := input_oid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:738](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L738)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_300a3ab9d1679118).

- [`document\bson\bson_append_decimal128`](../../docs/core_catalog/bindings/document.lm2#L19265)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_decimal128(bson := input_bson; key := input_key; key_length := input_key_length; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:916](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L916)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_df6791738468562c).

- [`document\bson\bson_append_double`](../../docs/core_catalog/bindings/document.lm2#L19610)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_double(bson := input_bson; key := input_key; key_length := input_key_length; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:755](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L755)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8edbaaff940637db).

- [`document\bson\bson_append_int32`](../../docs/core_catalog/bindings/document.lm2#L19554)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0 plus bundled third-party notices. Execution: NOT_RUN.

  Source: [bson.h:880](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L880) · [creating.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/mongo_c_driver/src/libbson/examples/creating.c#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b7d22fef2ff1eebb).

- [`document\bson\bson_append_int64`](../../docs/core_catalog/bindings/document.lm2#L19578)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_int64(bson := input_bson; key := input_key; key_length := input_key_length; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:898](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L898)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_27de59c4bff59954).

- [`document\bson\bson_append_iter`](../../docs/core_catalog/bindings/document.lm2#L19126)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_iter(bson := input_bson; key := input_key; key_length := input_key_length; iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:936](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L936)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a954e29acf323b17).

- [`document\bson\bson_append_maxkey`](../../docs/core_catalog/bindings/document.lm2#L19494)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_maxkey(bson := input_bson; key := input_key; key_length := input_key_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:976](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L976)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c67e5c8b5e90430d).

- [`document\bson\bson_append_minkey`](../../docs/core_catalog/bindings/document.lm2#L19501)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_minkey(bson := input_bson; key := input_key; key_length := input_key_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:956](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L956)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bc2917a06b1044d1).

- [`document\bson\bson_append_now_utc`](../../docs/core_catalog/bindings/document.lm2#L19508)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_now_utc(bson := input_bson; key := input_key; key_length := input_key_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:1203](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L1203)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5bcd1805661d4baf).

- [`document\bson\bson_append_null`](../../docs/core_catalog/bindings/document.lm2#L19515)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_null(bson := input_bson; key := input_key; key_length := input_key_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:993](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L993)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_63bbe01d450d0ecc).

- [`document\bson\bson_append_oid`](../../docs/core_catalog/bindings/document.lm2#L19281)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_oid(bson := input_bson; key := input_key; key_length := input_key_length; oid := input_oid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:1012](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L1012)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_61e61fba4f988619).

- [`document\bson\bson_append_regex`](../../docs/core_catalog/bindings/document.lm2#L19144)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_regex(bson := input_bson; key := input_key; key_length := input_key_length; regex := input_regex; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:1043](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L1043)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_105d417e6d8b9917).

- [`document\bson\bson_append_regex_w_len`](../../docs/core_catalog/bindings/document.lm2#L19182)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_regex_w_len(bson := input_bson; key := input_key; key_length := input_key_length; regex := input_regex; regex_length := input_regex_length; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:1076](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L1076)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_89d7d417518eb74e).

- [`document\bson\bson_append_symbol`](../../docs/core_catalog/bindings/document.lm2#L19423)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_symbol(bson := input_bson; key := input_key; key_length := input_key_length; value := input_value; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:1125](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L1125)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6b7cf28c01b0c486).

- [`document\bson\bson_append_time_t`](../../docs/core_catalog/bindings/document.lm2#L19594)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_time_t(bson := input_bson; key := input_key; key_length := input_key_length; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:1146](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L1146)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1101fa6c2b752813).

- [`document\bson\bson_append_timestamp`](../../docs/core_catalog/bindings/document.lm2#L19387)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_timestamp(bson := input_bson; key := input_key; key_length := input_key_length; timestamp := input_timestamp; increment := input_increment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:1227](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L1227)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b7350d493cb882df).

- [`document\bson\bson_append_timeval`](../../docs/core_catalog/bindings/document.lm2#L19102)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_timeval(bson := input_bson; key := input_key; key_length := input_key_length; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:1165](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L1165)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f6491ebf4d5df973).

- [`document\bson\bson_append_undefined`](../../docs/core_catalog/bindings/document.lm2#L19522)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_undefined(bson := input_bson; key := input_key; key_length := input_key_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:1246](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L1246)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1396984c546e9f83).

- [`document\bson\bson_append_utf8`](../../docs/core_catalog/bindings/document.lm2#L19432)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_utf8(bson := input_bson; key := input_key; key_length := input_key_length; value := input_value; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:1101](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L1101)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3c3e48fd6b2411ba).

- [`document\bson\bson_append_value`](../../docs/core_catalog/bindings/document.lm2#L19229)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_append_value(bson := input_bson; key := input_key; key_length := input_key_length; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:572](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L572)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1621ff04bb3e4191).

### Creating and copying documents

| Arguments | Meaning and use |
| --- | --- |
| `bson`, `iter`, `b`, `context` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `key`, `keylen`, `first_exclude` | Field name and its byte length; key_length accepts −1 for NUL-terminated text. dotkey is a descendant-search path, and first_exclude begins the excluded-key list for copying. |
| `data`, `src`, `dst`, `length`, `buf`, `str`, `len`, `size` | Source document/bytes, copy destination, length or requested capacity. Steal operations transfer buffer ownership; a view over external memory does not take ownership of it. |
| `error`, `allow_multiple`, `fd`, `close_on_destroy`, `realloc_func`, `realloc_func_ctx`, `flags`, `mode` | Read/JSON-output mode, length limit, diagnostics and memory callbacks. close_on_destroy controls whether destroying the reader closes its file descriptor. |

- [`document\bson\bson_concat`](../../docs/core_catalog/bindings/document.lm2#L18992)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_concat(dst := input_dst; src := input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:1254](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L1254)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e1e41ec2f3b71a76).

- [`document\bson\bson_context_new`](../../docs/core_catalog/bindings/document.lm2#L16729)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_context_new(flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-context.h:44](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-context.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_15b47c35928adc47).

- [`document\bson\bson_copy`](../../docs/core_catalog/bindings/document.lm2#L17192)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_copy(bson := input_bson)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:277](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6d6edaad2cc5578a).

- [`document\bson\bson_copy_to`](../../docs/core_catalog/bindings/document.lm2#L17862)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_copy_to(src := input_src; dst := input_dst)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:288](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L288)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_02d546972639ecc3).

- [`document\bson\bson_copy_to_excluding_noinit`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_41cb49475db49c0b)

  **Call form:** variadic arguments require a finite typed specialization

  Source: [bson.h:299](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L299)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_41cb49475db49c0b).

- [`document\bson\bson_copy_to_excluding_noinit_va`](../../docs/core_catalog/bindings/document.lm2#L17851)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_copy_to_excluding_noinit_va(src := input_src; dst := input_dst; first_exclude := input_first_exclude; args := input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:302](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L302)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1b474b647316e458).

- [`document\bson\bson_init`](../../docs/core_catalog/bindings/document.lm2#L20123)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0 plus bundled third-party notices. Execution: NOT_RUN. Source prerequisites: Локальный/тестовый MongoDB без обязательного TLS и SCRAM; URI/host/port задаётся argv.

  Source: [bson.h:205](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L205) · [example-client.c:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/mongo_c_driver/src/libmongoc/examples/example-client.c#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ae4425d06b4845ff).

- [`document\bson\bson_init_from_json`](../../docs/core_catalog/bindings/document.lm2#L19351)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_init_from_json(bson := input_bson; data := input_data; len := input_len; error := input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:172](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2c7158b64156023a).

- [`document\bson\bson_init_static`](../../docs/core_catalog/bindings/document.lm2#L19624)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_init_static(b := input_b; data := input_data; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:188](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L188)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_589e61fe26ab993e).

- [`document\bson\bson_iter_init`](../../docs/core_catalog/bindings/document.lm2#L18749)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_init(iter := input_iter; bson := input_bson)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:199](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_23b0d6b6bba5c325).

- [`document\bson\bson_iter_init_find`](../../docs/core_catalog/bindings/document.lm2#L18692)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_init_find(iter := input_iter; bson := input_bson; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:206](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L206)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_dfabb47221468d98).

- [`document\bson\bson_iter_init_find_case`](../../docs/core_catalog/bindings/document.lm2#L18699)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_init_find_case(iter := input_iter; bson := input_bson; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:214](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a3393611f1c77b20).

- [`document\bson\bson_iter_init_find_w_len`](../../docs/core_catalog/bindings/document.lm2#L18715)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_init_find_w_len(iter := input_iter; bson := input_bson; key := input_key; keylen := input_keylen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:210](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e6b6c17efdea6aa4).

- [`document\bson\bson_iter_init_from_data`](../../docs/core_catalog/bindings/document.lm2#L18809)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_init_from_data(iter := input_iter; data := input_data; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:202](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L202)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e2ba4bb5af7ba8ef).

- [`document\bson\bson_iter_init_from_data_at_offset`](../../docs/core_catalog/bindings/document.lm2#L18827)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_init_from_data_at_offset(iter := input_iter; data := input_data; length := input_length; offset := input_offset; keylen := input_keylen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:217](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f70a5d2e3f2c8168).

- [`document\bson\bson_json_data_reader_new`](../../docs/core_catalog/bindings/document.lm2#L17312)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_json_data_reader_new(allow_multiple := input_allow_multiple; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-json.h:83](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-json.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9c9d0d4a3d5d23f4).

- [`document\bson\bson_json_opts_new`](../../docs/core_catalog/bindings/document.lm2#L17324)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_json_opts_new(mode := input_mode; max_len := input_max_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-json.h:61](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-json.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_81c7113963f9adf9).

- [`document\bson\bson_json_reader_new`](../../docs/core_catalog/bindings/document.lm2#L18223)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_json_reader_new(data := input_data; cb := input_cb; dcb := input_dcb; allow_multiple := input_allow_multiple; buf_size := input_buf_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-json.h:72](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-json.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a3b19f2dcdbc3344).

- [`document\bson\bson_json_reader_new_from_fd`](../../docs/core_catalog/bindings/document.lm2#L18180)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_json_reader_new_from_fd(fd := input_fd; close_on_destroy := input_close_on_destroy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-json.h:75](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-json.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1b688ec52799faf5).

- [`document\bson\bson_json_reader_new_from_file`](../../docs/core_catalog/bindings/document.lm2#L17991)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_json_reader_new_from_file(filename := input_filename; error := input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-json.h:77](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-json.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6fea08e9ed8f0a7a).

- [`document\bson\bson_new`](../../docs/core_catalog/bindings/document.lm2#L19959)

  bson_new:

  **Result:** A newly allocated bson_t that should be freed with bson_destroy().

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_new()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [bson.h:155](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L155) · [bson.h:164](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L164)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_16f0a1130b980983).

- [`document\bson\bson_new_from_buffer`](../../docs/core_catalog/bindings/document.lm2#L19861)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_new_from_buffer(buf := input_buf; buf_len := input_buf_len; realloc_func := input_realloc_func; realloc_func_ctx := input_realloc_func_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:251](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L251)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d3d4812aa711dd62).

- [`document\bson\bson_new_from_data`](../../docs/core_catalog/bindings/document.lm2#L18104)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_new_from_data(data := input_data; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:234](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f3e1e2a499113a02).

- [`document\bson\bson_new_from_json`](../../docs/core_catalog/bindings/document.lm2#L18081)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_new_from_json(data := input_data; len := input_len; error := input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:168](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c49ec1d0553b01ab).

- [`document\bson\bson_oid_copy`](../../docs/core_catalog/bindings/document.lm2#L17771)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_copy(src := input_src; dst := input_dst)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-oid.h:38](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-oid.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6ec278566a2052c2).

- [`document\bson\bson_oid_copy_unsafe`](../../docs/core_catalog/bindings/document.lm2#L17780)

  bson_oid_copy_unsafe:

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_copy_unsafe(src := input_src; dst := input_dst)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-oid.h:124](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-oid.h#L124) · [bson-oid.h:135](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-oid.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6407199d4da10429).

- [`document\bson\bson_oid_init`](../../docs/core_catalog/bindings/document.lm2#L18932)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_init(oid := input_oid; context := input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-oid.h:48](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-oid.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c3298f1f82d38e15).

- [`document\bson\bson_oid_init_from_data`](../../docs/core_catalog/bindings/document.lm2#L18921)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_init_from_data(oid := input_oid; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-oid.h:50](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-oid.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c65b565aad2600a5).

- [`document\bson\bson_oid_init_from_string`](../../docs/core_catalog/bindings/document.lm2#L18900)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_init_from_string(oid := input_oid; str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-oid.h:52](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-oid.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_66c67186ced119db).

- [`document\bson\bson_oid_init_from_string_unsafe`](../../docs/core_catalog/bindings/document.lm2#L18910)

  bson_oid_init_from_string_unsafe:

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_init_from_string_unsafe(oid := input_oid; str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-oid.h:199](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-oid.h#L199) · [bson-oid.h:211](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-oid.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3ec5b41843bf1303).

- [`document\bson\bson_reader_new_from_data`](../../docs/core_catalog/bindings/document.lm2#L18093)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_reader_new_from_data(data := input_data; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-reader.h:97](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-reader.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c379ca0372ff8292).

- [`document\bson\bson_reader_new_from_fd`](../../docs/core_catalog/bindings/document.lm2#L18191)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_reader_new_from_fd(fd := input_fd; close_on_destroy := input_close_on_destroy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-reader.h:93](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-reader.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ea83eae1a7083409).

- [`document\bson\bson_reader_new_from_file`](../../docs/core_catalog/bindings/document.lm2#L18002)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_reader_new_from_file(path := input_path; error := input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-reader.h:95](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-reader.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_61e6cd9a1a795d41).

- [`document\bson\bson_reader_new_from_handle`](../../docs/core_catalog/bindings/document.lm2#L18241)

  --------------------------------------------------------------------------

  **Result:** A newly allocated bson_reader_t if successful, otherwise NULL.
  Free the successful result with bson_reader_destroy().

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_reader_new_from_handle(handle := input_handle; rf := input_rf; df := input_df)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-reader.c:139](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-reader.c#L139) · [bson-reader.h:91](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-reader.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9a5ed374b45c27d0).

- [`document\bson\bson_reinit`](../../docs/core_catalog/bindings/document.lm2#L20128)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_reinit(b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:218](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L218)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_dac63a2d3e95552e).

- [`document\bson\bson_sized_new`](../../docs/core_catalog/bindings/document.lm2#L20287)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_sized_new(size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:264](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L264)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3e2380ee66efd6c6).

- [`document\bson\bson_value_copy`](../../docs/core_catalog/bindings/document.lm2#L17929)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_value_copy(src := input_src; dst := input_dst)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-value.h:32](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-value.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7ff4cbfd50dee2fe).

- [`document\bson\bson_writer_new`](../../docs/core_catalog/bindings/document.lm2#L19879)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_writer_new(buf := input_buf; buflen := input_buflen; offset := input_offset; realloc_func := input_realloc_func; realloc_func_ctx := input_realloc_func_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-writer.h:43](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-writer.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bc74c9a6aa814cf5).

<a id="purpose-values"></a>
## Values and conversions

OID, Decimal128, strings and vectors have distinct representations. Extended JSON converts BSON to text with a selected level of type preservation.

### JSON representation and document reading

| Arguments | Meaning and use |
| --- | --- |
| `bson`, `reader` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `length`, `data`, `len` | Source document/bytes, copy destination, length or requested capacity. Steal operations transfer buffer ownership; a view over external memory does not take ownership of it. |
| `opts`, `error` | Read/JSON-output mode, length limit, diagnostics and memory callbacks. close_on_destroy controls whether destroying the reader closes its file descriptor. |

- [`document\bson\bson_array_as_canonical_extended_json`](../../docs/core_catalog/bindings/document.lm2#L17888)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_as_canonical_extended_json(bson := input_bson; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:551](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L551)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_385f84f4905aff9d).

- [`document\bson\bson_array_as_legacy_extended_json`](../../docs/core_catalog/bindings/document.lm2#L17894)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_as_legacy_extended_json(bson := input_bson; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:541](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L541)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3af1ad69afeff830).

- [`document\bson\bson_array_as_relaxed_extended_json`](../../docs/core_catalog/bindings/document.lm2#L17900)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0 plus bundled third-party notices. Execution: NOT_RUN.

  Source: [bson.h:546](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L546) · [creating.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/mongo_c_driver/src/libbson/examples/creating.c#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_46846cb1066ea3a4).

- [`document\bson\bson_as_canonical_extended_json`](../../docs/core_catalog/bindings/document.lm2#L17906)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0 plus bundled third-party notices. Execution: NOT_RUN.

  Source: [bson.h:496](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L496) · [hello_bson.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/mongo_c_driver/src/libbson/examples/hello_bson.c#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_25d289b90608df01).

- [`document\bson\bson_as_json_with_opts`](../../docs/core_catalog/bindings/document.lm2#L17876)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_as_json_with_opts(bson := input_bson; length := input_length; opts := input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:474](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L474)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a7a3d7dfe32787d9).

- [`document\bson\bson_as_legacy_extended_json`](../../docs/core_catalog/bindings/document.lm2#L17912)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_as_legacy_extended_json(bson := input_bson; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:514](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fcd89a35c82a6e88).

- [`document\bson\bson_as_relaxed_extended_json`](../../docs/core_catalog/bindings/document.lm2#L17918)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0 plus bundled third-party notices. Execution: NOT_RUN.

  Source: [bson.h:536](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L536) · [creating.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/mongo_c_driver/src/libbson/examples/creating.c#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_052eae64cf706020).

- [`document\bson\bson_json_data_reader_ingest`](../../docs/core_catalog/bindings/document.lm2#L18875)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_json_data_reader_ingest(reader := input_reader; data := input_data; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-json.h:85](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-json.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5b51aa55706d94dc).

- [`document\bson\bson_json_opts_destroy`](../../docs/core_catalog/bindings/document.lm2#L20081)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_json_opts_destroy(opts := input_opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-json.h:63](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-json.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c8b46c5b442327f1).

- [`document\bson\bson_json_opts_set_outermost_array`](../../docs/core_catalog/bindings/document.lm2#L18862)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_json_opts_set_outermost_array(opts := input_opts; is_outermost_array := input_is_outermost_array)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-json.h:65](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-json.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_dc09ce35fbac9dbb).

- [`document\bson\bson_json_reader_destroy`](../../docs/core_catalog/bindings/document.lm2#L20090)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_json_reader_destroy(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-json.h:79](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-json.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e4f65e99cf1349f4).

- [`document\bson\bson_json_reader_read`](../../docs/core_catalog/bindings/document.lm2#L18889)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_json_reader_read(reader := input_reader; bson := input_bson; error := input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-json.h:81](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-json.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_dd83901bd53965b8).

- [`document\bson\bson_reader_set_destroy_func`](../../docs/core_catalog/bindings/document.lm2#L18943)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_reader_set_destroy_func(reader := input_reader; func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-reader.h:103](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-reader.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cdc1f46e3553adad).

- [`document\bson\bson_reader_set_read_func`](../../docs/core_catalog/bindings/document.lm2#L18954)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_reader_set_read_func(reader := input_reader; func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-reader.h:101](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-reader.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0d5471d36c1c330a).

- [`document\bson\bson_utf8_escape_for_json`](../../docs/core_catalog/bindings/document.lm2#L17941)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_utf8_escape_for_json(utf8 := input_utf8; utf8_len := input_utf8_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-utf8.h:34](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-utf8.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_938bc0703f6911dc).

### ObjectId and Decimal128

| Arguments | Meaning and use |
| --- | --- |
| `oid`, `oid1`, `oid2`, `dec`, `str`, `string`, `len`, `length` | An ObjectId/Decimal128 and its text representation. ObjectId uses 24 hexadecimal characters; comparison functions take two OIDs. |

- [`document\bson\bson_decimal128_from_string`](../../docs/core_catalog/bindings/document.lm2#L17979)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_decimal128_from_string(string := input_string; dec := input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-decimal128.h:54](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-decimal128.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d102000482ecbead).

- [`document\bson\bson_decimal128_from_string_w_len`](../../docs/core_catalog/bindings/document.lm2#L17967)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_decimal128_from_string_w_len(string := input_string; len := input_len; dec := input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-decimal128.h:57](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-decimal128.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4687f7f88da3e190).

- [`document\bson\bson_decimal128_to_string`](../../docs/core_catalog/bindings/document.lm2#L17540)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_decimal128_to_string(dec := input_dec; str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-decimal128.h:49](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-decimal128.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_97be4b1508bb3303).

- [`document\bson\bson_oid_compare`](../../docs/core_catalog/bindings/document.lm2#L17096)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_compare(oid1 := input_oid1; oid2 := input_oid2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-oid.h:36](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-oid.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_544d783a73a094e4).

- [`document\bson\bson_oid_compare_unsafe`](../../docs/core_catalog/bindings/document.lm2#L17107)

  bson_oid_compare_unsafe:

  **Result:** An integer < 0 if @oid1 is less than @oid2. Zero if they are equal.
  An integer > 0 if @oid1 is greater than @oid2.

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_compare_unsafe(oid1 := input_oid1; oid2 := input_oid2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-oid.h:57](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-oid.h#L57) · [bson-oid.h:71](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-oid.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_58ac9aa634226614).

- [`document\bson\bson_oid_equal`](../../docs/core_catalog/bindings/document.lm2#L17075)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_equal(oid1 := input_oid1; oid2 := input_oid2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-oid.h:40](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-oid.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0bb5775a7421fcdb).

- [`document\bson\bson_oid_equal_unsafe`](../../docs/core_catalog/bindings/document.lm2#L17085)

  bson_oid_equal_unsafe:

  **Result:** true if @oid1 and @oid2 are equal; otherwise false.

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_equal_unsafe(oid1 := input_oid1; oid2 := input_oid2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-oid.h:77](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-oid.h#L77) · [bson-oid.h:90](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-oid.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4c00eede778f1dfd).

- [`document\bson\bson_oid_get_time_t`](../../docs/core_catalog/bindings/document.lm2#L17116)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_get_time_t(oid := input_oid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-oid.h:44](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-oid.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0da7e12e0aa2050d).

- [`document\bson\bson_oid_get_time_t_unsafe`](../../docs/core_catalog/bindings/document.lm2#L17123)

  bson_oid_get_time_t_unsafe:

  **Result:** A time_t containing the UNIX timestamp of generation.

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_get_time_t_unsafe(oid := input_oid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-oid.h:223](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-oid.h#L223) · [bson-oid.h:232](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-oid.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_590bfc24e9dbc2b0).

- [`document\bson\bson_oid_hash`](../../docs/core_catalog/bindings/document.lm2#L17132)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_hash(oid := input_oid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-oid.h:46](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-oid.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ea4c4998906e5d06).

- [`document\bson\bson_oid_hash_unsafe`](../../docs/core_catalog/bindings/document.lm2#L17142)

  bson_oid_hash_unsafe:

  **Result:** A uint32_t containing a hash code.

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_hash_unsafe(oid := input_oid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-oid.h:95](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-oid.h#L95) · [bson-oid.h:109](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-oid.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5cb7fd1d724f8eeb).

- [`document\bson\bson_oid_is_valid`](../../docs/core_catalog/bindings/document.lm2#L18042)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_is_valid(str := input_str; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-oid.h:42](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-oid.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3d648f6f66147eba).

- [`document\bson\bson_oid_parse_hex_char`](../../docs/core_catalog/bindings/document.lm2#L17276)

  bson_oid_parse_hex_char:

  **Result:** An integer between 0 and 15.

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_parse_hex_char(hex := input_hex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-oid.h:141](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-oid.h#L141) · [bson-oid.h:152](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-oid.h#L152)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b507257395e7b727).

- [`document\bson\bson_oid_to_string`](../../docs/core_catalog/bindings/document.lm2#L17760)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_to_string(oid := input_oid; str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-oid.h:54](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-oid.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5484ce8e8cf58652).

### UTF-8

| Arguments | Meaning and use |
| --- | --- |
| `utf8`, `utf8_len`, `len`, `unichar`, `allow_null` | UTF-8 with its byte length, or one Unicode code point. allow_null permits a NUL byte inside the validated range. |

- [`document\bson\bson_utf8_from_unichar`](../../docs/core_catalog/bindings/document.lm2#L17337)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_utf8_from_unichar(unichar := input_unichar; utf8 := input_utf8; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-utf8.h:40](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-utf8.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_41d16f89f6f004dd).

- [`document\bson\bson_utf8_get_char`](../../docs/core_catalog/bindings/document.lm2#L17222)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_utf8_get_char(utf8 := input_utf8)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-utf8.h:36](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-utf8.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_53681e44c21d31fa).

- [`document\bson\bson_utf8_next_char`](../../docs/core_catalog/bindings/document.lm2#L17231)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_utf8_next_char(utf8 := input_utf8)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-utf8.h:38](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-utf8.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_73a2bbd8935ee33b).

- [`document\bson\bson_utf8_validate`](../../docs/core_catalog/bindings/document.lm2#L18067)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_utf8_validate(utf8 := input_utf8; utf8_len := input_utf8_len; allow_null := input_allow_null)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-utf8.h:32](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-utf8.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8d00c5b16d2bf8be).

### Views, memory and version information

| Arguments | Meaning and use |
| --- | --- |
| `bson` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `view`, `v`, `value`, `key`, `vtable`, `error`, `domain`, `code` | A BSON value/view, lookup key or allocator table. Domain/code and format build a diagnostic error. |

- [`document\bson\bson_context_get_default`](../../docs/core_catalog/bindings/document.lm2#L19949)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_context_get_default()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [bson-context.h:58](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-context.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9536a00f9d8450ac).

- [`document\bson\bson_get_data`](../../docs/core_catalog/bindings/document.lm2#L17174)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_get_data(bson := input_bson)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:353](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L353)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_81c1dccd6b0d0fd2).

- [`document\bson\bson_get_major_version`](../../docs/core_catalog/bindings/document.lm2#L19919)

  bson_get_major_version:

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_get_major_version()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [bson-version-functions.c:21](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-version-functions.c#L21) · [bson-version-functions.h:29](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-version-functions.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_198a741c0cd2d423).

- [`document\bson\bson_get_micro_version`](../../docs/core_catalog/bindings/document.lm2#L19925)

  bson_get_micro_version:

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_get_micro_version()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [bson-version-functions.c:43](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-version-functions.c#L43) · [bson-version-functions.h:33](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-version-functions.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_644d8d6ec642bb68).

- [`document\bson\bson_get_minor_version`](../../docs/core_catalog/bindings/document.lm2#L19931)

  bson_get_minor_version:

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_get_minor_version()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [bson-version-functions.c:32](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-version-functions.c#L32) · [bson-version-functions.h:31](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-version-functions.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3477be4ff319dfda).

- [`document\bson\bson_get_monotonic_time`](../../docs/core_catalog/bindings/document.lm2#L19891)

  --------------------------------------------------------------------------

  **Result:** The monotonic clock in microseconds.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_get_monotonic_time()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [bson-clock.c:95](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-clock.c#L95) · [bson-clock.h:33](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-clock.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4a769ac09f1854f1).

- [`document\bson\bson_get_version`](../../docs/core_catalog/bindings/document.lm2#L19910)

  bson_get_version:

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_get_version()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [bson-version-functions.c:54](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-version-functions.c#L54) · [bson-version-functions.h:35](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-version-functions.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7ee1338abd8c6261).

- [`document\bson\bson_has_field`](../../docs/core_catalog/bindings/document.lm2#L17836)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_has_field(bson := input_bson; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:378](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L378)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5f44bfe8a2946141).

- [`document\bson\bson_is_power_of_two`](../../docs/core_catalog/bindings/document.lm2#L17251)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_is_power_of_two(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-types.h:466](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-types.h#L466)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_88e7b6a8dd1bdc55).

- [`document\bson\bson_mem_set_vtable`](../../docs/core_catalog/bindings/document.lm2#L17063)

  --------------------------------------------------------------------------

  **Result:** None.

  Side effects:
  None.

  --------------------------------------------------------------------------

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_mem_set_vtable(vtable := input_vtable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [memory.c:461](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/memory.c#L461) · [memory.h:39](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/memory.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cb4e6427fa92f7b3).

- [`document\bson\bson_next_power_of_two`](../../docs/core_catalog/bindings/document.lm2#L20299)

  bson_next_power_of_two:

  **Result:** The next power of 2 from @v.

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_next_power_of_two(v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-types.h:436](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-types.h#L436) · [bson-types.h:448](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-types.h#L448)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_540eb701685154e0).

- [`document\bson\bson_set_error`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a2e8e6ae5474efe1)

  **Call form:** variadic arguments require a finite typed specialization

  Source: [error.h:45](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/error.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a2e8e6ae5474efe1).

- [`document\bson\bson_value_destroy`](../../docs/core_catalog/bindings/document.lm2#L20173)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_value_destroy(value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-value.h:34](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-value.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a3f2ffe826b515df).

- [`document\bson\bson_vector_binary_view_impl_as_const`](../../docs/core_catalog/bindings/document.lm2#L16740)

  Implementation detail. Obtain a const reference from a non-const reference without re-validating.

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_binary_view_impl_as_const(view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:65](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L65) · [bson-vector.h:67](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_62db4ed9dd33d10d).

- [`document\bson\bson_vector_float32_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L16760)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_view_as_const(view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:117](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ca81305b1753ef36).

- [`document\bson\bson_vector_int8_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L16798)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_view_as_const(view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:109](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_91d503d7c4fb4325).

- [`document\bson\bson_vector_packed_bit_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L16846)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_view_as_const(view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:125](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5e208409477d38d6).

<a id="example-capi_198a741c0cd2d423"></a>
#### Example: `document\bson\bson_get_major_version`

Read the major version of the pinned BSON library.

```lm2
Examples:
    usage:
        return: int
        run:
            return: document\bson\bson_get_major_version()
```

With these initialized values, the call in CODE is:

```lm2
C99Help_databases_mongo_c_driver\Examples\usage\run()
```

The check expects the native result: `2`.

[LMX example](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2#L40) · [LMX test](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2#L52)

Test execution status: `NOT_RUN`.

<a id="purpose-iteration"></a>
## Field iteration and lookup

An iterator points to one document field. Initialize it and move to a field before checking its type and reading its value; recursive traversal enters a nested document or array.

### Advancing, finding and visiting fields

| Arguments | Meaning and use |
| --- | --- |
| `iter` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `key`, `keylen`, `dotkey` | Field name and its byte length; key_length accepts −1 for NUL-terminated text. dotkey is a descendant-search path, and first_exclude begins the excluded-key list for copying. |
| `descendant`, `child`, `visitor`, `data` | Descendant/child receives an iterator for a found/nested field. Visitor supplies type-specific callbacks, with data passed as user context. |

- [`document\bson\bson_iter_find`](../../docs/core_catalog/bindings/document.lm2#L18761)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_find(iter := input_iter; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:281](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_60720ea7833f6ad3).

- [`document\bson\bson_iter_find_case`](../../docs/core_catalog/bindings/document.lm2#L18767)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_find_case(iter := input_iter; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:289](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L289)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5ed59baac22c2e70).

- [`document\bson\bson_iter_find_descendant`](../../docs/core_catalog/bindings/document.lm2#L18795)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_find_descendant(iter := input_iter; dotkey := input_dotkey; descendant := input_descendant)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:293](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L293)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_42b1efdee2c467bb).

- [`document\bson\bson_iter_find_w_len`](../../docs/core_catalog/bindings/document.lm2#L18781)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_find_w_len(iter := input_iter; key := input_key; keylen := input_keylen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:285](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b9ecd3bd881d1b44).

- [`document\bson\bson_iter_key`](../../docs/core_catalog/bindings/document.lm2#L16990)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_key(iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:350](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L350)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9fbe7e321df42efe).

- [`document\bson\bson_iter_key_len`](../../docs/core_catalog/bindings/document.lm2#L17022)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_key_len(iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:353](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L353)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cb79603ed85b9dfc).

- [`document\bson\bson_iter_key_unsafe`](../../docs/core_catalog/bindings/document.lm2#L16997)

  bson_iter_key_unsafe:

  **Result:** A string that should not be modified or freed.

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_key_unsafe(iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:356](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L356) · [bson-iter.h:365](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L365)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_90b8873a8bcdf0fe).

- [`document\bson\bson_iter_next`](../../docs/core_catalog/bindings/document.lm2#L20054)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_next(iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:297](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L297)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_dceece65b10dd4fa).

- [`document\bson\bson_iter_offset`](../../docs/core_catalog/bindings/document.lm2#L20072)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_offset(iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:548](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L548)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_883de86d45c3f591).

- [`document\bson\bson_iter_overwrite_binary`](../../docs/core_catalog/bindings/document.lm2#L18636)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_overwrite_binary(iter := input_iter; subtype := input_subtype; binary_len := input_binary_len; binary := input_binary)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:128](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_378ef0171070989e).

- [`document\bson\bson_iter_overwrite_bool`](../../docs/core_catalog/bindings/document.lm2#L18621)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_overwrite_bool(iter := input_iter; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:529](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L529)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f804b16bda2b027d).

- [`document\bson\bson_iter_overwrite_date_time`](../../docs/core_catalog/bindings/document.lm2#L18658)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_overwrite_date_time(iter := input_iter; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:541](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L541)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f2945e39f08023af).

- [`document\bson\bson_iter_overwrite_decimal128`](../../docs/core_catalog/bindings/document.lm2#L18726)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_overwrite_decimal128(iter := input_iter; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:525](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L525)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b75b4273557bfd99).

- [`document\bson\bson_iter_overwrite_double`](../../docs/core_catalog/bindings/document.lm2#L18851)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_overwrite_double(iter := input_iter; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:521](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L521)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_eac57ea174cf5de9).

- [`document\bson\bson_iter_overwrite_int32`](../../docs/core_catalog/bindings/document.lm2#L18647)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_overwrite_int32(iter := input_iter; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:513](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L513)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1e21253425891569).

- [`document\bson\bson_iter_overwrite_int64`](../../docs/core_catalog/bindings/document.lm2#L18664)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_overwrite_int64(iter := input_iter; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:517](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L517)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_05cb96b26fa648b1).

- [`document\bson\bson_iter_overwrite_oid`](../../docs/core_catalog/bindings/document.lm2#L18737)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_overwrite_oid(iter := input_iter; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:533](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L533)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_87aed7d9cf859057).

- [`document\bson\bson_iter_overwrite_timestamp`](../../docs/core_catalog/bindings/document.lm2#L18840)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_overwrite_timestamp(iter := input_iter; timestamp := input_timestamp; increment := input_increment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:537](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L537)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_50ff7e52c29b311e).

- [`document\bson\bson_iter_recurse`](../../docs/core_catalog/bindings/document.lm2#L17691)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_recurse(iter := input_iter; child := input_child)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:509](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L509)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_754c3b01dc0afd9d).

- [`document\bson\bson_iter_type`](../../docs/core_catalog/bindings/document.lm2#L16916)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_type(iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:488](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L488)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1e409c8e9d83e5e7).

- [`document\bson\bson_iter_type_unsafe`](../../docs/core_catalog/bindings/document.lm2#L16923)

  bson_iter_type_unsafe:

  **Result:** A bson_type_t.

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_type_unsafe(iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:491](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L491) · [bson-iter.h:500](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L500)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_81d3cf6e81973718).

- [`document\bson\bson_iter_visit_all`](../../docs/core_catalog/bindings/document.lm2#L18678)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_visit_all(iter := input_iter; visitor := input_visitor; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:545](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L545)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a57051ccec106266).

### Reading a typed value

| Arguments | Meaning and use |
| --- | --- |
| `iter`, `writer`, `bson` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `length`, `array_len`, `array`, `document_len`, `document`, `binary_len`, `binary`, `subtype` | Locations for the read value and its length. Array, document, binary and scope ranges refer to BSON data and share the document’s lifetime. |
| `view_out`, `dec`, `tv`, `collection_len`, `collection`, `timestamp`, `increment`, `iter_a` | A vector view, Decimal128, time or components of a special value; iter_a/iter_b selects two binary values for equality testing. |

- [`document\bson\bson_iter_array`](../../docs/core_catalog/bindings/document.lm2#L17667)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_array(iter := input_iter; array_len := input_array_len; array := input_array)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:121](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7fc1997b6e04254d).

- [`document\bson\bson_iter_as_bool`](../../docs/core_catalog/bindings/document.lm2#L16886)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_as_bool(iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:476](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L476)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5f2c994278443913).

- [`document\bson\bson_iter_as_double`](../../docs/core_catalog/bindings/document.lm2#L17039)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_as_double(iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:176](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3012111229181444).

- [`document\bson\bson_iter_as_int64`](../../docs/core_catalog/bindings/document.lm2#L16948)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_as_int64(iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:253](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L253)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4bd51adc930a1dd8).

- [`document\bson\bson_iter_binary`](../../docs/core_catalog/bindings/document.lm2#L17623)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_binary(iter := input_iter; subtype := input_subtype; binary_len := input_binary_len; binary := input_binary)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:125](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_231af2806ceba699).

- [`document\bson\bson_iter_binary_equal`](../../docs/core_catalog/bindings/document.lm2#L16877)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_binary_equal(iter_a := input_iter_a; iter_b := input_iter_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:134](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cfc8f8a00dd45d1f).

- [`document\bson\bson_iter_binary_subtype`](../../docs/core_catalog/bindings/document.lm2#L16907)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_binary_subtype(iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:131](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_db5c235298410eb4).

- [`document\bson\bson_iter_bool`](../../docs/core_catalog/bindings/document.lm2#L16891)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_bool(iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:452](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L452)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7ed3b77373d21200).

- [`document\bson\bson_iter_bool_unsafe`](../../docs/core_catalog/bindings/document.lm2#L16898)

  bson_iter_bool_unsafe:

  **Result:** true or false.

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_bool_unsafe(iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:455](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L455) · [bson-iter.h:464](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L464)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bea4310726c3eb09).

- [`document\bson\bson_iter_code`](../../docs/core_catalog/bindings/document.lm2#L17703)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_code(iter := input_iter; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:138](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ea092c5ff93272a5).

- [`document\bson\bson_iter_code_unsafe`](../../docs/core_catalog/bindings/document.lm2#L17712)

  bson_iter_code_unsafe:

  **Result:** A string that should not be modified or freed.

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_code_unsafe(iter := input_iter; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:141](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L141) · [bson-iter.h:151](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_66ddf140c5fb4ac8).

- [`document\bson\bson_iter_codewscope`](../../docs/core_catalog/bindings/document.lm2#L17556)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_codewscope(iter := input_iter; length := input_length; scope_len := input_scope_len; scope := input_scope)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:161](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_161596caa78aa80d).

- [`document\bson\bson_iter_date_time`](../../docs/core_catalog/bindings/document.lm2#L16953)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_date_time(iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:399](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L399)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_083d8c0e3bb92064).

- [`document\bson\bson_iter_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L17596)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_dbpointer(iter := input_iter; collection_len := input_collection_len; collection := input_collection; oid := input_oid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:165](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7e172cf3a97caab2).

- [`document\bson\bson_iter_decimal128`](../../docs/core_catalog/bindings/document.lm2#L17568)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_decimal128(iter := input_iter; dec := input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:322](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L322)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9864a79c00423727).

- [`document\bson\bson_iter_decimal128_unsafe`](../../docs/core_catalog/bindings/document.lm2#L17581)

  bson_iter_decimal128_unsafe:

  **Result:** A #bson_decimal128_t.

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_decimal128_unsafe(iter := input_iter; dec := input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:325](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L325) · [bson-iter.h:334](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L334)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6fc1c17a31589647).

- [`document\bson\bson_iter_document`](../../docs/core_catalog/bindings/document.lm2#L17679)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_document(iter := input_iter; document_len := input_document_len; document := input_document)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:169](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4a139b12bf88197b).

- [`document\bson\bson_iter_double`](../../docs/core_catalog/bindings/document.lm2#L17044)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_double(iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:173](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L173)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8c31f236d85eee8b).

- [`document\bson\bson_iter_double_unsafe`](../../docs/core_catalog/bindings/document.lm2#L17052)

  bson_iter_double_unsafe:

  **Result:** A double.

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_double_unsafe(iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:178](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L178) · [bson-iter.h:187](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_220c2b386a0d3a03).

- [`document\bson\bson_iter_dup_utf8`](../../docs/core_catalog/bindings/document.lm2#L17735)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_dup_utf8(iter := input_iter; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:395](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L395)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2e0e6b897c42b812).

- [`document\bson\bson_iter_int32`](../../docs/core_catalog/bindings/document.lm2#L16932)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_int32(iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:221](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L221)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9e261f56da985841).

- [`document\bson\bson_iter_int32_unsafe`](../../docs/core_catalog/bindings/document.lm2#L16939)

  bson_iter_int32_unsafe:

  **Result:** A 32-bit signed integer.

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_int32_unsafe(iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:224](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L224) · [bson-iter.h:233](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_03bcc75a88ce6f6c).

- [`document\bson\bson_iter_int64`](../../docs/core_catalog/bindings/document.lm2#L16958)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_int64(iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:249](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L249)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6139a0c23082e5f9).

- [`document\bson\bson_iter_int64_unsafe`](../../docs/core_catalog/bindings/document.lm2#L16965)

  bson_iter_int64_unsafe:

  **Result:** A 64-bit signed integer.

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_int64_unsafe(iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:256](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L256) · [bson-iter.h:265](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6646ea38eedead56).

- [`document\bson\bson_iter_oid`](../../docs/core_catalog/bindings/document.lm2#L16974)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_oid(iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:301](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L301)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_90bc50d20e7565f2).

- [`document\bson\bson_iter_oid_unsafe`](../../docs/core_catalog/bindings/document.lm2#L16981)

  bson_iter_oid_unsafe:

  **Result:** A #bson_oid_t that should not be modified or freed.

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_oid_unsafe(iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:304](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L304) · [bson-iter.h:313](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L313)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8f5c53f88a373ac2).

- [`document\bson\bson_iter_regex`](../../docs/core_catalog/bindings/document.lm2#L17608)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_regex(iter := input_iter; options := input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:480](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L480)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_63b4cc432c5c727b).

- [`document\bson\bson_iter_symbol`](../../docs/core_catalog/bindings/document.lm2#L17718)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_symbol(iter := input_iter; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:484](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L484)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5c122c1d25eb062c).

- [`document\bson\bson_iter_time_t`](../../docs/core_catalog/bindings/document.lm2#L17006)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_time_t(iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:403](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L403)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_013820a5ce7b99ee).

- [`document\bson\bson_iter_time_t_unsafe`](../../docs/core_catalog/bindings/document.lm2#L17013)

  bson_iter_time_t_unsafe:

  **Result:** A time_t containing the number of seconds since UNIX epoch
  in UTC.

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_time_t_unsafe(iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:406](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L406) · [bson-iter.h:416](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L416)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_49fa56c8628c589e).

- [`document\bson\bson_iter_timestamp`](../../docs/core_catalog/bindings/document.lm2#L17654)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_timestamp(iter := input_iter; timestamp := input_timestamp; increment := input_increment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:448](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L448)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a11dbe54a4e44afd).

- [`document\bson\bson_iter_timeval`](../../docs/core_catalog/bindings/document.lm2#L17634)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_timeval(iter := input_iter; tv := input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:423](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L423)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f7b4100bed66fa49).

- [`document\bson\bson_iter_timeval_unsafe`](../../docs/core_catalog/bindings/document.lm2#L17641)

  bson_iter_timeval_unsafe:

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_timeval_unsafe(iter := input_iter; tv := input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:426](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L426) · [bson-iter.h:434](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L434)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fe8f9fca4fe74911).

- [`document\bson\bson_iter_utf8`](../../docs/core_catalog/bindings/document.lm2#L17724)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_utf8(iter := input_iter; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:374](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L374)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_73c32af600cde95b).

- [`document\bson\bson_iter_utf8_len_unsafe`](../../docs/core_catalog/bindings/document.lm2#L17030)

  bson_iter_utf8_len_unsafe:

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_utf8_len_unsafe(iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:95](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L95) · [bson-iter.h:104](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_dce0fdbd6471e48e).

- [`document\bson\bson_iter_utf8_unsafe`](../../docs/core_catalog/bindings/document.lm2#L17749)

  bson_iter_utf8_unsafe:

  **Result:** A string that should not be modified or freed.

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_utf8_unsafe(iter := input_iter; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:377](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L377) · [bson-iter.h:385](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L385)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f9b17180c191a23b).

- [`document\bson\bson_iter_value`](../../docs/core_catalog/bindings/document.lm2#L20063)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_value(iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-iter.h:92](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-iter.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_663bcdd3e8ffb134).

- [`document\bson\bson_vector_float32_const_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L19674)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_const_view_from_iter(view_out := input_view_out; iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:171](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d282e9e237746148).

- [`document\bson\bson_vector_float32_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L19686)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_view_from_iter(view_out := input_view_out; iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:168](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d782c8895d9b5983).

- [`document\bson\bson_vector_int8_const_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L19726)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_const_view_from_iter(view_out := input_view_out; iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:165](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2ae7dfaef2a8eb28).

- [`document\bson\bson_vector_int8_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L19738)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_view_from_iter(view_out := input_view_out; iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:162](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fb33562af4103ed7).

- [`document\bson\bson_vector_packed_bit_const_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L19778)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_const_view_from_iter(view_out := input_view_out; iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:177](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L177)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8bb7360351cc38c8).

- [`document\bson\bson_vector_packed_bit_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L19790)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_view_from_iter(view_out := input_view_out; iter := input_iter)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:174](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3be2163b2ec7801d).

- [`document\bson\bson_writer_begin`](../../docs/core_catalog/bindings/document.lm2#L19816)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_writer_begin(writer := input_writer; bson := input_bson)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-writer.h:49](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-writer.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f61df43bfd84a702).

- [`document\bson\bson_writer_destroy`](../../docs/core_catalog/bindings/document.lm2#L20191)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_writer_destroy(writer := input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-writer.h:45](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-writer.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_96b092e589d3e14a).

- [`document\bson\bson_writer_end`](../../docs/core_catalog/bindings/document.lm2#L20196)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_writer_end(writer := input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-writer.h:51](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-writer.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d8530b64ad19b28d).

- [`document\bson\bson_writer_get_length`](../../docs/core_catalog/bindings/document.lm2#L20183)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_writer_get_length(writer := input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-writer.h:47](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-writer.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bfbc5722981dc64d).

- [`document\bson\bson_writer_rollback`](../../docs/core_catalog/bindings/document.lm2#L20201)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_writer_rollback(writer := input_writer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-writer.h:53](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-writer.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_9f966290e99f37de).

<a id="purpose-validation"></a>
## Validation and comparison

BSON validation detects format violations and can report an error position. Document comparison and key counting are separate operations, not substitutes for validation.

| Arguments | Meaning and use |
| --- | --- |
| `bson` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `flags`, `offset`, `error`, `other`, `required_major`, `required_minor`, `required_micro` | BSON-validation flags and error/byte-offset storage. Other is the second document for comparison; required_* supplies the version triple to check. |

- [`document\bson\bson_check_version`](../../docs/core_catalog/bindings/document.lm2#L17300)

  bson_check_version:

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_check_version(required_major := input_required_major; required_minor := input_required_minor; required_micro := input_required_micro)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-version-functions.c:65](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-version-functions.c#L65) · [bson-version-functions.h:37](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-version-functions.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4af9a5c5b9c069a3).

- [`document\bson\bson_compare`](../../docs/core_catalog/bindings/document.lm2#L17165)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_compare(bson := input_bson; other := input_other)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:392](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L392)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d9543cd59bfd5bb8).

- [`document\bson\bson_count_keys`](../../docs/core_catalog/bindings/document.lm2#L17183)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_count_keys(bson := input_bson)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:363](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L363)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_38a53c6d47b65faa).

- [`document\bson\bson_equal`](../../docs/core_catalog/bindings/document.lm2#L17154)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_equal(bson := input_bson; other := input_other)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:404](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L404)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a5c0b524c7263fa1).

- [`document\bson\bson_validate`](../../docs/core_catalog/bindings/document.lm2#L17794)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_validate(bson := input_bson; flags := input_flags; offset := input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:418](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L418)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f7eba4bbe6a5ce0c).

- [`document\bson\bson_validate_with_error`](../../docs/core_catalog/bindings/document.lm2#L17824)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_validate_with_error(bson := input_bson; flags := input_flags; error := input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:432](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L432)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a91a6e7c6643e407).

- [`document\bson\bson_validate_with_error_and_offset`](../../docs/core_catalog/bindings/document.lm2#L17810)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_validate_with_error_and_offset(bson := input_bson; flags := input_flags; offset := input_offset; error := input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:448](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L448)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_893399d2ad94433b).

<a id="purpose-io"></a>
## Reading and writing

A reader consumes BSON documents sequentially from its source. Vector views separately read and write packed-array elements within the range represented by the view.

| Arguments | Meaning and use |
| --- | --- |
| `reader` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `view`, `element_count`, `vector_offset_elements`, `values_out`, `values` | A dense-vector view and an element array. element_count and vector_offset_elements count elements; view_out receives the constructed view. |
| `byte_count`, `vector_offset_bytes`, `packed_values_out`, `packed_values` | A vector’s binary/packed representation. Lengths and offsets named bytes/byte count bytes, separately from logical-element counts. |
| `reader`, `reached_eof` | Reader retains the position in a BSON sequence; reached_eof receives the end-of-input flag. |

- [`document\bson\bson_reader_destroy`](../../docs/core_catalog/bindings/document.lm2#L20108)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_reader_destroy(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-reader.h:99](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-reader.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_530fa5aaf2af062d).

- [`document\bson\bson_reader_read`](../../docs/core_catalog/bindings/document.lm2#L18966)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_reader_read(reader := input_reader; reached_eof := input_reached_eof)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-reader.h:105](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-reader.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a93f3f0b240c1035).

- [`document\bson\bson_reader_reset`](../../docs/core_catalog/bindings/document.lm2#L20114)

  --------------------------------------------------------------------------

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_reader_reset(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-reader.c:795](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-reader.c#L795) · [bson-reader.h:109](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-reader.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cd991c412aca93ef).

- [`document\bson\bson_reader_tell`](../../docs/core_catalog/bindings/document.lm2#L20100)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_reader_tell(reader := input_reader)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-reader.h:107](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-reader.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ff0e9829707e4d03).

- [`document\bson\bson_vector_float32_const_view_read`](../../docs/core_catalog/bindings/document.lm2#L17353)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_const_view_read(view := input_view; values_out := input_values_out; element_count := input_element_count; vector_offset_elements := input_vector_offset_elements)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:427](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L427)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_49738668c52ab27a).

- [`document\bson\bson_vector_float32_view_read`](../../docs/core_catalog/bindings/document.lm2#L17369)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_view_read(view := input_view; values_out := input_values_out; element_count := input_element_count; vector_offset_elements := input_vector_offset_elements)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:454](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L454)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_071a738bf19846f4).

- [`document\bson\bson_vector_float32_view_write`](../../docs/core_catalog/bindings/document.lm2#L17385)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_view_write(view := input_view; values := input_values; element_count := input_element_count; vector_offset_elements := input_vector_offset_elements)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:464](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L464)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e5b2c30042a57bf6).

- [`document\bson\bson_vector_int8_const_view_read`](../../docs/core_catalog/bindings/document.lm2#L17401)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_const_view_read(view := input_view; values_out := input_values_out; element_count := input_element_count; vector_offset_elements := input_vector_offset_elements)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:380](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L380)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8b7f90294351613e).

- [`document\bson\bson_vector_int8_view_read`](../../docs/core_catalog/bindings/document.lm2#L17417)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_view_read(view := input_view; values_out := input_values_out; element_count := input_element_count; vector_offset_elements := input_vector_offset_elements)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:397](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L397)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_90d39ee2f8f07c6e).

- [`document\bson\bson_vector_int8_view_write`](../../docs/core_catalog/bindings/document.lm2#L17433)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_view_write(view := input_view; values := input_values; element_count := input_element_count; vector_offset_elements := input_vector_offset_elements)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:407](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L407)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ff764d4190bd224a).

- [`document\bson\bson_vector_packed_bit_const_view_read_packed`](../../docs/core_catalog/bindings/document.lm2#L17449)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_const_view_read_packed(view := input_view; packed_values_out := input_packed_values_out; byte_count := input_byte_count; vector_offset_bytes := input_vector_offset_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:491](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L491)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d9dbf36bd8f5f825).

- [`document\bson\bson_vector_packed_bit_view_read_packed`](../../docs/core_catalog/bindings/document.lm2#L17513)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_view_read_packed(view := input_view; packed_values_out := input_packed_values_out; byte_count := input_byte_count; vector_offset_bytes := input_vector_offset_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:508](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L508)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0a72c7dc0e57ee90).

- [`document\bson\bson_vector_packed_bit_view_write_packed`](../../docs/core_catalog/bindings/document.lm2#L17481)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_view_write_packed(view := input_view; packed_values := input_packed_values; byte_count := input_byte_count; vector_offset_bytes := input_vector_offset_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:518](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L518)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f8cd8f6b4ab95c83).

<a id="purpose-resources"></a>
## Memory and contexts

Creation, copying and destruction determine ownership of a document and its memory. A view over external bytes depends on that buffer; allocated strings and documents have their own release functions.

### Documents and contexts

| Arguments | Meaning and use |
| --- | --- |
| `bson`, `context`, `ctx` | A BSON document, array builder, reader/writer or iterator. Iterators and nested builders work with their document’s storage. |
| `mem`, `num_bytes`, `src`, `dst`, `length`, `total_size`, `steal` | Source document/bytes, copy destination, length or requested capacity. Steal operations transfer buffer ownership; a view over external memory does not take ownership of it. |

- [`document\bson\bson_bcon_magic`](../../docs/core_catalog/bindings/document.lm2#L19899)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_bcon_magic()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [bson-bcon.h:241](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2da404cb00ffaa6d).

- [`document\bson\bson_bcone_magic`](../../docs/core_catalog/bindings/document.lm2#L19904)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_bcone_magic()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [bson-bcon.h:243](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_42961195e2900d40).

- [`document\bson\bson_context_destroy`](../../docs/core_catalog/bindings/document.lm2#L20033)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_context_destroy(context := input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-context.h:50](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-context.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_28f9bee9cd4b332f).

- [`document\bson\bson_destroy`](../../docs/core_catalog/bindings/document.lm2#L20153)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0 plus bundled third-party notices. Execution: NOT_RUN.

  Source: [bson.h:312](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L312) · [hello_bson.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/mongo_c_driver/src/libbson/examples/hello_bson.c#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a6e2a3766da26d22).

- [`document\bson\bson_destroy_with_steal`](../../docs/core_catalog/bindings/document.lm2#L18980)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_destroy_with_steal(bson := input_bson; steal := input_steal; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:341](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L341)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_19f51a373b833db6).

- [`document\bson\bson_realloc`](../../docs/core_catalog/bindings/document.lm2#L18253)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_realloc(mem := input_mem; num_bytes := input_num_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [memory.h:55](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/memory.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_dca9b99ba2bc004e).

- [`document\bson\bson_realloc_ctx`](../../docs/core_catalog/bindings/document.lm2#L18277)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_realloc_ctx(mem := input_mem; num_bytes := input_num_bytes; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [memory.h:57](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/memory.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_546760db6d4ab1b2).

- [`document\bson\bson_reserve_buffer`](../../docs/core_catalog/bindings/document.lm2#L19636)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_reserve_buffer(bson := input_bson; total_size := input_total_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:315](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L315)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bfdef6ba1038f29e).

- [`document\bson\bson_steal`](../../docs/core_catalog/bindings/document.lm2#L20164)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_steal(dst := input_dst; src := input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson.h:318](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson.h#L318)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f89c3aedbc0fa77f).

### Vector-data views

| Arguments | Meaning and use |
| --- | --- |
| `view`, `element_count`, `vector_offset_elements`, `unpacked_values_out`, `unpacked_values` | A dense-vector view and an element array. element_count and vector_offset_elements count elements; view_out receives the constructed view. |
| `byte_1` | A vector’s binary/packed representation. Lengths and offsets named bytes/byte count bytes, separately from logical-element counts. |

- [`document\bson\bson_vector_float32_binary_data_length`](../../docs/core_catalog/bindings/document.lm2#L20237)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_binary_data_length(element_count := input_element_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:290](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8fa4cb0003d844c8).

- [`document\bson\bson_vector_float32_const_view_length`](../../docs/core_catalog/bindings/document.lm2#L16750)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_const_view_length(view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:322](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L322)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_aae533d3138c9d7a).

- [`document\bson\bson_vector_float32_view_length`](../../docs/core_catalog/bindings/document.lm2#L16769)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_view_length(view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:328](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L328)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a694413a97304186).

- [`document\bson\bson_vector_int8_binary_data_length`](../../docs/core_catalog/bindings/document.lm2#L20242)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_binary_data_length(element_count := input_element_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:283](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_f6dd3041ca17404f).

- [`document\bson\bson_vector_int8_const_view_length`](../../docs/core_catalog/bindings/document.lm2#L16788)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_const_view_length(view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:310](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L310)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1a476afbe0805e3b).

- [`document\bson\bson_vector_int8_const_view_pointer`](../../docs/core_catalog/bindings/document.lm2#L16779)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_const_view_pointer(view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:266](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L266)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_819ecd7973b6411b).

- [`document\bson\bson_vector_int8_view_length`](../../docs/core_catalog/bindings/document.lm2#L16816)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_view_length(view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:316](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L316)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bb82b5c5ae26e2db).

- [`document\bson\bson_vector_int8_view_pointer`](../../docs/core_catalog/bindings/document.lm2#L16807)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_view_pointer(view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:274](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L274)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_000b0b5b3488b1ba).

- [`document\bson\bson_vector_packed_bit_binary_data_length`](../../docs/core_catalog/bindings/document.lm2#L20247)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_binary_data_length(element_count := input_element_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:299](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L299)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_89f4665c901cb77c).

- [`document\bson\bson_vector_packed_bit_const_view_length`](../../docs/core_catalog/bindings/document.lm2#L16826)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_const_view_length(view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:367](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L367)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_52926d65db195ae6).

- [`document\bson\bson_vector_packed_bit_const_view_length_bytes`](../../docs/core_catalog/bindings/document.lm2#L16831)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_const_view_length_bytes(view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:334](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L334)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_71432da79d9af501).

- [`document\bson\bson_vector_packed_bit_const_view_padding`](../../docs/core_catalog/bindings/document.lm2#L16836)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_const_view_padding(view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:353](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L353)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_de3eb2f9cc7a610d).

- [`document\bson\bson_vector_packed_bit_const_view_unpack_bool`](../../docs/core_catalog/bindings/document.lm2#L17465)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_const_view_unpack_bool(view := input_view; unpacked_values_out := input_unpacked_values_out; element_count := input_element_count; vector_offset_elements := input_vector_offset_elements)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:545](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L545)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_da9453cd8327d741).

- [`document\bson\bson_vector_packed_bit_view_length`](../../docs/core_catalog/bindings/document.lm2#L16855)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_view_length(view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:373](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L373)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_584ea7a0fe10932f).

- [`document\bson\bson_vector_packed_bit_view_length_bytes`](../../docs/core_catalog/bindings/document.lm2#L16860)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_view_length_bytes(view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:340](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L340)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_78451cac02c23346).

- [`document\bson\bson_vector_packed_bit_view_pack_bool`](../../docs/core_catalog/bindings/document.lm2#L17497)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_view_pack_bool(view := input_view; unpacked_values := input_unpacked_values; element_count := input_element_count; vector_offset_elements := input_vector_offset_elements)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:577](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L577)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_12cc31872596b9ec).

- [`document\bson\bson_vector_packed_bit_view_padding`](../../docs/core_catalog/bindings/document.lm2#L16865)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_view_padding(view := input_view)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:361](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L361)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2ac84c13b13b1fda).

- [`document\bson\bson_vector_packed_bit_view_unpack_bool`](../../docs/core_catalog/bindings/document.lm2#L17529)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_view_unpack_bool(view := input_view; unpacked_values_out := input_unpacked_values_out; element_count := input_element_count; vector_offset_elements := input_vector_offset_elements)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:567](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L567)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5d00866c7dec6006).

- [`document\bson\bson_vector_padding_from_header_byte_1`](../../docs/core_catalog/bindings/document.lm2#L17262)

  Implementation detail, not part of documented API.

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_padding_from_header_byte_1(byte_1 := input_byte_1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-vector.h:345](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L345) · [bson-vector.h:347](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-vector.h#L347)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_03854bb73eabd964).

### Memory and strings

| Arguments | Meaning and use |
| --- | --- |
| `str`, `size`, `num_bytes`, `mem`, `src`, `dst`, `buf` | Source document/bytes, copy destination, length or requested capacity. Steal operations transfer buffer ownership; a view over external memory does not take ownership of it. |
| `format`, `alignment`, `num_elems`, `elem_size`, `varargs`, `args`, `ap`, `strv` | Allocation alignment/element count/element size, a string format and values, or a numeric parsing base. Endptr points to the first unconsumed character. |

- [`document\bson\bson_aligned_alloc`](../../docs/core_catalog/bindings/document.lm2#L20222)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_aligned_alloc(alignment := input_alignment; num_bytes := input_num_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [memory.h:47](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/memory.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0dc0ec9621f3915e).

- [`document\bson\bson_aligned_alloc0`](../../docs/core_catalog/bindings/document.lm2#L20228)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_aligned_alloc0(alignment := input_alignment; num_bytes := input_num_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [memory.h:49](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/memory.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8523a42aa2053927).

- [`document\bson\bson_array_alloc`](../../docs/core_catalog/bindings/document.lm2#L20272)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_alloc(num_elems := input_num_elems; elem_size := input_elem_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [memory.h:51](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/memory.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e6cf5a9def3d52b8).

- [`document\bson\bson_array_alloc0`](../../docs/core_catalog/bindings/document.lm2#L20278)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_array_alloc0(num_elems := input_num_elems; elem_size := input_elem_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [memory.h:53](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/memory.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_de5be01d1056143a).

- [`document\bson\bson_ascii_strtoll`](../../docs/core_catalog/bindings/document.lm2#L18019)

  --------------------------------------------------------------------------

  **Result:** The result of the conversion.

  Side effects:
  errno will be set on error.

  --------------------------------------------------------------------------

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_ascii_strtoll(str := input_str; endptr := input_endptr; base := input_base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-string.c:400](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-string.c#L400) · [bson-string.h:60](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-string.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ed2b18609a08565d).

- [`document\bson\bson_error_clear`](../../docs/core_catalog/bindings/document.lm2#L20044)

  Reset the content of a bson_error_t to indicate no error.

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_error_clear(error := input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [error.h:50](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/error.h#L50) · [error.h:60](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/error.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1bee20b5b919b4c5).

- [`document\bson\bson_free`](../../docs/core_catalog/bindings/document.lm2#L19975)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0 plus bundled third-party notices. Execution: NOT_RUN.

  Source: [memory.h:59](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/memory.h#L59) · [hello_bson.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/mongo_c_driver/src/libbson/examples/hello_bson.c#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ce721265f77302ba).

- [`document\bson\bson_gettimeofday`](../../docs/core_catalog/bindings/document.lm2#L17241)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_gettimeofday(tv := input_tv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-clock.h:35](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-clock.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_01dd1d52d8504049).

- [`document\bson\bson_isspace`](../../docs/core_catalog/bindings/document.lm2#L17286)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_isspace(c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-string.h:66](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-string.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_066c3c725df59ae6).

- [`document\bson\bson_malloc`](../../docs/core_catalog/bindings/document.lm2#L20256)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_malloc(num_bytes := input_num_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [memory.h:43](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/memory.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_321d694deec0d88f).

- [`document\bson\bson_malloc0`](../../docs/core_catalog/bindings/document.lm2#L20261)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_malloc0(num_bytes := input_num_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [memory.h:45](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/memory.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_fc2459ffeddf997d).

- [`document\bson\bson_mem_restore_vtable`](../../docs/core_catalog/bindings/document.lm2#L19966)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_mem_restore_vtable()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [memory.h:41](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/memory.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e1e33f9faac13c42).

- [`document\bson\bson_snprintf`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_778040cac0392684)

  **Call form:** variadic arguments require a finite typed specialization

  Source: [bson-string.h:51](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-string.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_778040cac0392684).

- [`document\bson\bson_strcasecmp`](../../docs/core_catalog/bindings/document.lm2#L17204)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_strcasecmp(s1 := input_s1; s2 := input_s2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-string.h:63](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-string.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8cfc1764244052f0).

- [`document\bson\bson_strdup`](../../docs/core_catalog/bindings/document.lm2#L17213)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0 plus bundled third-party notices. Execution: NOT_RUN. Source prerequisites: Локальный/тестовый MongoDB без обязательного TLS и SCRAM; URI/host/port задаётся argv.

  Source: [bson-string.h:33](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-string.h#L33) · [mongoc-ping.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/mongo_c_driver/src/libmongoc/examples/mongoc-ping.c#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b8d3f61ecb807f09).

- [`document\bson\bson_strdup_printf`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5d22b1f93b2295e8)

  **Call form:** variadic arguments require a finite typed specialization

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0 plus bundled third-party notices. Execution: NOT_RUN. Source prerequisites: Локальный/тестовый MongoDB без обязательного TLS и SCRAM; URI/host/port задаётся argv.

  Source: [bson-string.h:36](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-string.h#L36) · [mongoc-ping.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/mongo_c_driver/src/libmongoc/examples/mongoc-ping.c#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5d22b1f93b2295e8).

- [`document\bson\bson_strdupv_printf`](../../docs/core_catalog/bindings/document.lm2#L17953)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_strdupv_printf(format := input_format; args := input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-string.h:39](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-string.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a398e58eaba01f15).

- [`document\bson\bson_strerror_r`](../../docs/core_catalog/bindings/document.lm2#L18205)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_strerror_r(err_code := input_err_code; buf := input_buf; buflen := input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [error.h:48](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/error.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1a72513c40a92232).

- [`document\bson\bson_strfreev`](../../docs/core_catalog/bindings/document.lm2#L20210)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_strfreev(strv := input_strv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-string.h:54](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-string.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e0b229260942ada1).

- [`document\bson\bson_strncpy`](../../docs/core_catalog/bindings/document.lm2#L19829)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_strncpy(dst := input_dst; src := input_src; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-string.h:45](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-string.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bf099c62810f0df3).

- [`document\bson\bson_strndup`](../../docs/core_catalog/bindings/document.lm2#L18053)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_strndup(str := input_str; n_bytes := input_n_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-string.h:42](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-string.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_4e72824d94d09843).

- [`document\bson\bson_strnlen`](../../docs/core_catalog/bindings/document.lm2#L18031)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_strnlen(s := input_s; maxlen := input_maxlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-string.h:57](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-string.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6b4bafea9a23068a).

- [`document\bson\bson_uint32_to_string`](../../docs/core_catalog/bindings/document.lm2#L18168)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_uint32_to_string(value := input_value; strptr := input_strptr; str := input_str; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-keys.h:32](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-keys.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2ca1bf6dc6048906).

- [`document\bson\bson_vsnprintf`](../../docs/core_catalog/bindings/document.lm2#L19845)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_vsnprintf(str := input_str; size := input_size; format := input_format; ap := input_ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bson-string.h:48](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-string.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a8b9a1ea0a24e75a).

- [`document\bson\bson_zero_free`](../../docs/core_catalog/bindings/document.lm2#L18263)

  **Call shape:**

  ```lm2
  document\bson\mongo_c_driver\bson_zero_free(mem := input_mem; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [memory.h:61](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/memory.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2ca7242b6effe33b).

[All operator groups](../operators.en.md)
