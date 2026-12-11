# Decoding and reading — 2

Decoding and reading — the MPack and Nanopb libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lm2) · [Example](../../docs/core_catalog/bindings/help/archives_mpack.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L2566) | MessagePack readers, writers, tags and trees. |
| Nanopb | [Help](../../docs/core_catalog/bindings/archives_nanopb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/archives_nanopb.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L7597) | Small Protocol Buffers encoder/decoder using generated message descriptors and bounded streams. |

<a id="purpose-read"></a>
## Decoding and reading

Decoding advances through input bytes and checks the expected type. MPack expect variants can also check bounds or an exact value; QCBOR can enter a container and select a map field by label.

### Containers and map fields

| Arguments | Meaning and use |
| --- | --- |
| `reader`, `stream` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `max_count`, `count`, `min_count` | Value/element-count bounds, allowed numeric conversions and requirements for a CBOR semantic tag. |
| `substream` | Nanopb takes a field descriptor and destination object; substream bounds a nested field, and wire_type selects its decoding. Callbacks supply bytes and report errors. |

- [`document\binary\mpack_expect_map`](../../docs/core_catalog/bindings/document.lm2#L6423)

  Reads the start of a map, returning its element count.

  **Call shape [`mpack_expect_map`](../../docs/core_catalog/bindings/document.lm2#L6423):**

  ```lm2
  document\binary\mpack\mpack_expect_map(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A number of values follow equal to twice the element count of the map,
  alternating between keys and values. `mpack_done_map`() must be called
  once all elements have been read.

  mpack_error_type if the value is not a map.

  Compound Types

  note: Maps in JSON are unordered, so it is recommended not to expect
  a specific ordering for your map values in case your data is converted
  to/from JSON.

  warning: This call is dangerous! It does not have a size limit, and it
  does not have any way of checking whether there is enough data in the
  message (since the data could be coming from a stream.) When looping
  through the map's contents, you must check for errors on each iteration
  of the loop. Otherwise an attacker could craft a message declaring a map
  of a billion elements which would throw your parsing code into an
  infinite loop! You should strongly consider using mpack_expect_map_max()
  with a safe maximum size instead.

  </details>

  **C implementation:** [mpack-expect.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-369)

  Source: [mpack-expect.c:367](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.c#L367) · [mpack-expect.h:631](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L631)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2695176d71d17b37).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_map](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L653)

- [`document\binary\mpack_expect_map_match`](../../docs/core_catalog/bindings/document.lm2#L4433)

  Reads the start of a map of the exact size given.

  **Call shape [`mpack_expect_map_match`](../../docs/core_catalog/bindings/document.lm2#L4433):**

  ```lm2
  document\binary\mpack\mpack_expect_map_match(input_reader input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A number of values follow equal to twice the element count of the map,
  alternating between keys and values. `mpack_done_map`() must be called
  once all elements have been read.

  mpack_error_type if the value is not a map or if its size
  does not match the given count.

  note: Maps in JSON are unordered, so it is recommended not to expect
  a specific ordering for your map values in case your data is converted
  to/from JSON.

  </details>

  **C implementation:** [mpack-expect.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-377)

  Source: [mpack-expect.h:695](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L695) · [mpack-expect.h:709](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L709)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ebcda0a4de06fc59).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_map_match](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L709)

- [`document\binary\mpack_expect_map_max`](../../docs/core_catalog/bindings/document.lm2#L4460)

  Reads the start of a map with a number of elements at most `max_count`, returning its element count.

  **Call shape [`mpack_expect_map_max`](../../docs/core_catalog/bindings/document.lm2#L4460):**

  ```lm2
  document\binary\mpack\mpack_expect_map_max(input_reader input_max_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A number of values follow equal to twice the element count of the map,
  alternating between keys and values. `mpack_done_map`() must be called
  once all elements have been read.

  mpack_error_type if the value is not a map or if its size is
  greater than max_count.

  note: Maps in JSON are unordered, so it is recommended not to expect
  a specific ordering for your map values in case your data is converted
  to/from JSON.

  Zero is returned if an error occurs.

  </details>

  **Implementation in header:** [mpack-expect.h:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-691)

  Source: [mpack-expect.h:674](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L674) · [mpack-expect.h:691](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L691)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a9c8835183203dd0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_map_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L691)

- [`document\binary\mpack_expect_map_max_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4519)

  Reads a nil node or the start of a map with a number of elements at most max_count, returning whether a map was read and placing its number of key/value pairs in count.

  **Result:** `true` if a map was read successfully; `false` if nil was read
  or an error occurred.

  **Call shape [`mpack_expect_map_max_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4519):**

  ```lm2
  document\binary\mpack\mpack_expect_map_max_or_nil(input_reader input_max_count input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If a map was read, a number of values follow equal to twice the element count
  of the map, alternating between keys and values. `mpack_done_map`() should
  anlso be called once all elements have been read (only if a map was read.)

  mpack_error_type if the value is not a nil or map.

  note: Maps in JSON are unordered, so it is recommended not to expect
  a specific ordering for your map values in case your data is converted
  to/from JSON. Consider using mpack_expect_key_cstr() or mpack_expect_key_uint()
  to switch on the key; see `docs`/expect.md for examples.

  </details>

  **C implementation:** [mpack-expect.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-399)

  Source: [mpack-expect.h:738](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L738) · [mpack-expect.h:756](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L756)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_83f1122d9b0e9f9f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_map_max_or_nil](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L756)

- [`document\binary\mpack_expect_map_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4192)

  Reads a nil node or the start of a map, returning whether a map was read and placing its number of key/value pairs in count.

  **Result:** `true` if a map was read successfully; `false` if nil was read
  or an error occurred.

  **Call shape [`mpack_expect_map_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4192):**

  ```lm2
  document\binary\mpack\mpack_expect_map_or_nil(input_reader input_count)
  ```

  <a id="worked-capi_e6daeed1dae0a129"></a>
  **LMX example · `mpack_expect_map_or_nil`**

  Record the answer from `mpack_expect_map_or_nil` and count true results.

  ```lm2
  int: matches 0
  native_bool: flag document\binary\mpack\mpack_expect_map_or_nil(reader count)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  If a map was read, a number of values follow equal to twice the element count
  of the map, alternating between keys and values. `mpack_done_map`() should
  also be called once all elements have been read (only if a map was read.)

  mpack_error_type if the value is not a nil or map.

  note: Maps in JSON are unordered, so it is recommended not to expect
  a specific ordering for your map values in case your data is converted
  to/from JSON.

  warning: This call is dangerous! It does not have a size limit, and it
  does not have any way of checking whether there is enough data in the
  message (since the data could be coming from a stream.) When looping
  through the map's contents, you must check for errors on each iteration
  of the loop. Otherwise an attacker could craft a message declaring a map
  of a billion elements which would throw your parsing code into an
  infinite loop! You should strongly consider using mpack_expect_map_max_or_nil()
  with a safe maximum size instead.

  </details>

  **C implementation:** [mpack-expect.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-382)

  Source: [mpack-expect.h:711](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L711) · [mpack-expect.h:736](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L736)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e6daeed1dae0a129).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_map_or_nil](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L736)

- [`document\binary\mpack_expect_map_range`](../../docs/core_catalog/bindings/document.lm2#L4542)

  Reads the start of a map with a number of elements in the given range, returning its element count.

  **Call shape [`mpack_expect_map_range`](../../docs/core_catalog/bindings/document.lm2#L4542):**

  ```lm2
  document\binary\mpack\mpack_expect_map_range(input_reader input_min_count input_max_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A number of values follow equal to twice the element count of the map,
  alternating between keys and values. `mpack_done_map`() must be called
  once all elements have been read.

  mpack_error_type if the value is not a map or if its size does
  not fall within the given range.

  note: Maps in JSON are unordered, so it is recommended not to expect
  a specific ordering for your map values in case your data is converted
  to/from JSON.

  min_count is returned if an error occurs.

  </details>

  **C implementation:** [mpack-expect.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-303)

  Source: [mpack-expect.h:655](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L655) · [mpack-expect.h:672](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L672)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fe34f26774ae497e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_map_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L672)

- [`document\binary\pb_close_string_substream`](../../docs/core_catalog/bindings/document.lm2#L8214)

  **Call shape [`pb_close_string_substream`](../../docs/core_catalog/bindings/document.lm2#L8214):**

  ```lm2
  document\binary\nanopb\pb_close_string_substream(input_stream input_substream)
  ```

  **C implementation:** [pb_decode.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-386)

  Source: [pb_decode.h:210](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_1695c2b640333caa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_close_string_substream](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L210)

### Numbers and booleans

| Arguments | Meaning and use |
| --- | --- |
| `reader`, `stream` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `value` | Storage for a decoded item or typed result. QCBOR fills it on a successful read and records errors in its context. |
| `max_value`, `min_value`, `count` | Value/element-count bounds, allowed numeric conversions and requirements for a CBOR semantic tag. |
| `dest`, `data`, `buffer`, `size`, `data_size`, `buffer_size` | Storage for decoded bytes and its capacity. Byte/string operations count bytes; array/map count describes elements or pairs as defined by the format. |

- [`document\binary\mpack_expect_int`](../../docs/core_catalog/bindings/document.lm2#L6262)

  Reads a signed int.

  **Call shape [`mpack_expect_int`](../../docs/core_catalog/bindings/document.lm2#L6262):**

  ```lm2
  document\binary\mpack\mpack_expect_int(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a signed int.

  Returns zero if an error occurs.

  </details>

  **Implementation in header:** [mpack-expect.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-528)

  Source: [mpack-expect.h:520](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L520) · [mpack-expect.h:528](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L528)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f2bf8284f9403728).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_int](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L528)

- [`document\binary\mpack_expect_int_match`](../../docs/core_catalog/bindings/document.lm2#L3724)

  Reads a signed integer, ensuring that it exactly matches the given value.

  **Call shape [`mpack_expect_int_match`](../../docs/core_catalog/bindings/document.lm2#L3724):**

  ```lm2
  document\binary\mpack\mpack_expect_int_match(input_reader input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type is raised if the value is not representable as a signed
  integer or if it does not exactly match the given value.

  </details>

  **C implementation:** [mpack-expect.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-314)

  Source: [mpack-expect.h:558](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L558) · [mpack-expect.h:564](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L564)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a081dd9a25a06bbd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_int_match](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L564)

- [`document\binary\mpack_expect_int_max`](../../docs/core_catalog/bindings/document.lm2#L3644)

  Reads an int, ensuring that it is at least zero and at most `max_value.`

  **Call shape [`mpack_expect_int_max`](../../docs/core_catalog/bindings/document.lm2#L3644):**

  ```lm2
  document\binary\mpack\mpack_expect_int_max(input_reader input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a signed int.

  Returns 0 if an error occurs.

  </details>

  **Implementation in header:** [mpack-expect.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-456)

  Source: [mpack-expect.h:448](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L448) · [mpack-expect.h:456](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L456)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_25ec711bdab9964b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_int_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L456)

- [`document\binary\mpack_expect_int_range`](../../docs/core_catalog/bindings/document.lm2#L3782)

  Reads a signed integer, ensuring that it falls within the given range.

  **Call shape [`mpack_expect_int_range`](../../docs/core_catalog/bindings/document.lm2#L3782):**

  ```lm2
  document\binary\mpack\mpack_expect_int_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a signed int.

  Returns min_value if an error occurs.

  </details>

  **Implementation in header:** [mpack-expect.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-388)

  Source: [mpack-expect.h:380](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L380) · [mpack-expect.h:388](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L388)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_00ca852fbe767f76).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_int_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L388)

- [`document\binary\mpack_expect_key_uint`](../../docs/core_catalog/bindings/document.lm2#L3903)

  Expects an unsigned integer map key between 0 and count-1, marking it as found in the given bool array and returning it.

  **Call shape [`mpack_expect_key_uint`](../../docs/core_catalog/bindings/document.lm2#L3903):**

  ```lm2
  document\binary\mpack\mpack_expect_key_uint(input_reader input_found input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is a helper for switching among int keys in a map. It is
  typically used with an enum to define the key values. It should
  be called in the expression of a switch() statement. See @ref
  docs/expect.md for an example.

  The found array must be cleared before expecting the first key. If the
  flag for a given key is already set when found (i.e. the map contains a
  duplicate key), mpack_error_invalid is flagged.

  If the key is not a non-negative integer, or if the key is `count` or
  larger, `count` is returned and no error is flagged. If you want an error
  on unrecognized keys, flag an error in the default case in your switch;
  otherwise you must call mpack_discard() to discard its content.

  see: `docs`/expect.md

  </details>

  **C implementation:** [mpack-expect.c:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-827)

  Source: [mpack-expect.h:1418](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1418) · [mpack-expect.h:1443](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1443)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ffe428eb0d09b6d3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_key_uint](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1443)

- [`document\binary\mpack_expect_raw_double`](../../docs/core_catalog/bindings/document.lm2#L6451)

  Reads a double as a raw uint64_t. The underlying value must be a double, not a float or an integer.

  **Call shape [`mpack_expect_raw_double`](../../docs/core_catalog/bindings/document.lm2#L6451):**

  ```lm2
  document\binary\mpack\mpack_expect_raw_double(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type if the underlying value is not a double.

  </details>

  **C implementation:** [mpack-expect.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-250)

  Source: [mpack-expect.h:206](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L206) · [mpack-expect.h:212](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L212)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2d6645d0c452875a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_raw_double](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L212)

- [`document\binary\mpack_expect_raw_float`](../../docs/core_catalog/bindings/document.lm2#L6429)

  Reads a float as a raw uint32_t. The underlying value must be a float, not a double or an integer.

  **Call shape [`mpack_expect_raw_float`](../../docs/core_catalog/bindings/document.lm2#L6429):**

  ```lm2
  document\binary\mpack\mpack_expect_raw_float(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type if the underlying value is not a float.

  </details>

  **C implementation:** [mpack-expect.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-240)

  Source: [mpack-expect.h:196](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L196) · [mpack-expect.h:202](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L202)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a4c9af48cacde3dd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_raw_float](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L202)

- [`document\binary\mpack_expect_u16`](../../docs/core_catalog/bindings/document.lm2#L6401)

  Reads a 16-bit unsigned integer.

  **Call shape [`mpack_expect_u16`](../../docs/core_catalog/bindings/document.lm2#L6401):**

  ```lm2
  document\binary\mpack\mpack_expect_u16(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a 16-bit unsigned int.

  Returns zero if an error occurs.

  </details>

  **C implementation:** [mpack-expect.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-89)

  Source: [mpack-expect.h:79](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L79) · [mpack-expect.h:87](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_09bab1f53ec43ac3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_u16](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L87)

- [`document\binary\mpack_expect_u16_max`](../../docs/core_catalog/bindings/document.lm2#L4392)

  Reads a 16-bit unsigned integer, ensuring that it is at most `max_value.`

  **Call shape [`mpack_expect_u16_max`](../../docs/core_catalog/bindings/document.lm2#L4392):**

  ```lm2
  document\binary\mpack\mpack_expect_u16_max(input_reader input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a 16-bit unsigned int.

  Returns 0 if an error occurs.

  </details>

  **Implementation in header:** [mpack-expect.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-300)

  Source: [mpack-expect.h:292](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L292) · [mpack-expect.h:300](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L300)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_47fd46011a639476).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_u16_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L300)

- [`document\binary\mpack_expect_u16_range`](../../docs/core_catalog/bindings/document.lm2#L4407)

  Reads a 16-bit unsigned integer, ensuring that it falls within the given range.

  **Call shape [`mpack_expect_u16_range`](../../docs/core_catalog/bindings/document.lm2#L4407):**

  ```lm2
  document\binary\mpack\mpack_expect_u16_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a 16-bit unsigned int.

  Returns min_value if an error occurs.

  </details>

  **C implementation:** [mpack-expect.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-287)

  Source: [mpack-expect.h:234](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L234) · [mpack-expect.h:242](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4bac13dc6229960b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_u16_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L242)

- [`document\binary\mpack_expect_u32`](../../docs/core_catalog/bindings/document.lm2#L6441)

  Reads a 32-bit unsigned integer.

  **Call shape [`mpack_expect_u32`](../../docs/core_catalog/bindings/document.lm2#L6441):**

  ```lm2
  document\binary\mpack\mpack_expect_u32(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a 32-bit unsigned int.

  Returns zero if an error occurs.

  </details>

  **C implementation:** [mpack-expect.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-102)

  Source: [mpack-expect.h:89](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L89) · [mpack-expect.h:97](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_75d3b006576e23e5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_u32](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L97)

- [`document\binary\mpack_expect_u32_max`](../../docs/core_catalog/bindings/document.lm2#L4472)

  Reads a 32-bit unsigned integer, ensuring that it is at most `max_value.`

  **Call shape [`mpack_expect_u32_max`](../../docs/core_catalog/bindings/document.lm2#L4472):**

  ```lm2
  document\binary\mpack\mpack_expect_u32_max(input_reader input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a 32-bit unsigned int.

  Returns 0 if an error occurs.

  </details>

  **Implementation in header:** [mpack-expect.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-312)

  Source: [mpack-expect.h:304](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L304) · [mpack-expect.h:312](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L312)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_84737ce81f332b69).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_u32_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L312)

- [`document\binary\mpack_expect_u32_range`](../../docs/core_catalog/bindings/document.lm2#L4556)

  Reads a 32-bit unsigned integer, ensuring that it falls within the given range.

  **Call shape [`mpack_expect_u32_range`](../../docs/core_catalog/bindings/document.lm2#L4556):**

  ```lm2
  document\binary\mpack\mpack_expect_u32_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a 32-bit unsigned int.

  Returns min_value if an error occurs.

  </details>

  **C implementation:** [mpack-expect.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-288)

  Source: [mpack-expect.h:244](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L244) · [mpack-expect.h:252](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L252)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f72275830625a29c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_u32_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L252)

- [`document\binary\mpack_expect_u64`](../../docs/core_catalog/bindings/document.lm2#L6457)

  Reads a 64-bit unsigned integer.

  **Call shape [`mpack_expect_u64`](../../docs/core_catalog/bindings/document.lm2#L6457):**

  ```lm2
  document\binary\mpack\mpack_expect_u64(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a 64-bit unsigned int.

  Returns zero if an error occurs.

  </details>

  **C implementation:** [mpack-expect.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-115)

  Source: [mpack-expect.h:99](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L99) · [mpack-expect.h:107](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a84ea7f7ebec7c62).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_u64](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L107)

- [`document\binary\mpack_expect_u64_max`](../../docs/core_catalog/bindings/document.lm2#L4569)

  Reads a 64-bit unsigned integer, ensuring that it is at most `max_value.`

  **Call shape [`mpack_expect_u64_max`](../../docs/core_catalog/bindings/document.lm2#L4569):**

  ```lm2
  document\binary\mpack\mpack_expect_u64_max(input_reader input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a 64-bit unsigned int.

  Returns 0 if an error occurs.

  </details>

  **Implementation in header:** [mpack-expect.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-324)

  Source: [mpack-expect.h:316](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L316) · [mpack-expect.h:324](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L324)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b750c55b3350c29e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_u64_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L324)

- [`document\binary\mpack_expect_u64_range`](../../docs/core_catalog/bindings/document.lm2#L4595)

  Reads a 64-bit unsigned integer, ensuring that it falls within the given range.

  **Call shape [`mpack_expect_u64_range`](../../docs/core_catalog/bindings/document.lm2#L4595):**

  ```lm2
  document\binary\mpack\mpack_expect_u64_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a 64-bit unsigned int.

  Returns min_value if an error occurs.

  </details>

  **C implementation:** [mpack-expect.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-289)

  Source: [mpack-expect.h:254](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L254) · [mpack-expect.h:262](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f7491fc550158fc5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_u64_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L262)

- [`document\binary\mpack_expect_u8`](../../docs/core_catalog/bindings/document.lm2#L6467)

  Reads an 8-bit unsigned integer.

  **Call shape [`mpack_expect_u8`](../../docs/core_catalog/bindings/document.lm2#L6467):**

  ```lm2
  document\binary\mpack\mpack_expect_u8(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in an 8-bit unsigned int.

  Returns zero if an error occurs.

  Basic Number Functions

  </details>

  **C implementation:** [mpack-expect.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-76)

  Source: [mpack-expect.c:74](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.c#L74) · [mpack-expect.h:69](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d570d5884efe3c5d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_u8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L77)

- [`document\binary\mpack_expect_u8_max`](../../docs/core_catalog/bindings/document.lm2#L4608)

  Reads an 8-bit unsigned integer, ensuring that it is at most `max_value.`

  **Call shape [`mpack_expect_u8_max`](../../docs/core_catalog/bindings/document.lm2#L4608):**

  ```lm2
  document\binary\mpack\mpack_expect_u8_max(input_reader input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in an 8-bit unsigned int.

  Returns 0 if an error occurs.

  </details>

  **Implementation in header:** [mpack-expect.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-288)

  Source: [mpack-expect.h:280](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L280) · [mpack-expect.h:288](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L288)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6403a3d0fc9843b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_u8_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L288)

- [`document\binary\mpack_expect_u8_range`](../../docs/core_catalog/bindings/document.lm2#L4623)

  Reads an 8-bit unsigned integer, ensuring that it falls within the given range.

  **Call shape [`mpack_expect_u8_range`](../../docs/core_catalog/bindings/document.lm2#L4623):**

  ```lm2
  document\binary\mpack\mpack_expect_u8_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in an 8-bit unsigned int.

  Returns min_value if an error occurs.

  </details>

  **C implementation:** [mpack-expect.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-286)

  Source: [mpack-expect.h:224](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L224) · [mpack-expect.h:232](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9054a6c98d5921b6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_u8_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L232)

- [`document\binary\mpack_expect_uint`](../../docs/core_catalog/bindings/document.lm2#L6391)

  Reads an unsigned int.

  **Call shape [`mpack_expect_uint`](../../docs/core_catalog/bindings/document.lm2#L6391):**

  ```lm2
  document\binary\mpack\mpack_expect_uint(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in an unsigned int.

  Returns zero if an error occurs.

  </details>

  **Implementation in header:** [mpack-expect.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-509)

  Source: [mpack-expect.h:501](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L501) · [mpack-expect.h:509](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L509)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fc299a26c547ba2b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_uint](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L509)

- [`document\binary\mpack_expect_uint_match`](../../docs/core_catalog/bindings/document.lm2#L4580)

  Reads an unsigned integer, ensuring that it exactly matches the given value.

  **Call shape [`mpack_expect_uint_match`](../../docs/core_catalog/bindings/document.lm2#L4580):**

  ```lm2
  document\binary\mpack\mpack_expect_uint_match(input_reader input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type is raised if the value is not representable as an unsigned
  integer or if it does not exactly match the given value.

  Matching Number Functions

  </details>

  **C implementation:** [mpack-expect.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-309)

  Source: [mpack-expect.c:307](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.c#L307) · [mpack-expect.h:550](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L550)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_628b53b4d678f805).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_uint_match](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L556)

- [`document\binary\mpack_expect_uint_max`](../../docs/core_catalog/bindings/document.lm2#L4379)

  Reads an unsigned integer, ensuring that it is at most `max_value.`

  **Call shape [`mpack_expect_uint_max`](../../docs/core_catalog/bindings/document.lm2#L4379):**

  ```lm2
  document\binary\mpack\mpack_expect_uint_max(input_reader input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in an unsigned int.

  Returns 0 if an error occurs.

  </details>

  **Implementation in header:** [mpack-expect.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-336)

  Source: [mpack-expect.h:328](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L328) · [mpack-expect.h:336](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L336)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_02a4967853584783).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_uint_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L336)

- [`document\binary\mpack_expect_uint_range`](../../docs/core_catalog/bindings/document.lm2#L4638)

  Reads an unsigned integer, ensuring that it falls within the given range.

  **Call shape [`mpack_expect_uint_range`](../../docs/core_catalog/bindings/document.lm2#L4638):**

  ```lm2
  document\binary\mpack\mpack_expect_uint_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in an unsigned int.

  Returns min_value if an error occurs.

  </details>

  **Implementation in header:** [mpack-expect.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-272)

  Source: [mpack-expect.h:264](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L264) · [mpack-expect.h:272](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L272)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9304db0c9d430523).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_uint_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L272)

- [`document\binary\mpack_load_double`](../../docs/core_catalog/bindings/document.lm2#L2600)

  **Call shape [`mpack_load_double`](../../docs/core_catalog/bindings/document.lm2#L2600):**

  ```lm2
  document\binary\mpack\mpack_load_double(input_p)
  ```

  **Implementation in header:** [mpack-common.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-961)

  Source: [mpack-common.h:961](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L961)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ac084f2e86f8c33d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_load_double](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L961)

- [`document\binary\mpack_load_float`](../../docs/core_catalog/bindings/document.lm2#L2609)

  **Call shape [`mpack_load_float`](../../docs/core_catalog/bindings/document.lm2#L2609):**

  ```lm2
  document\binary\mpack\mpack_load_float(input_p)
  ```

  **Implementation in header:** [mpack-common.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-948)

  Source: [mpack-common.h:948](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L948)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d6ad5b8b18ae7ae7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_load_float](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L948)

- [`document\binary\mpack_load_u16`](../../docs/core_catalog/bindings/document.lm2#L2654)

  **Call shape [`mpack_load_u16`](../../docs/core_catalog/bindings/document.lm2#L2654):**

  ```lm2
  document\binary\mpack\mpack_load_u16(input_p)
  ```

  **Implementation in header:** [mpack-common.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-851)

  Source: [mpack-common.h:851](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L851)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ee5b3617036a9f8a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_load_u16](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L851)

- [`document\binary\mpack_load_u32`](../../docs/core_catalog/bindings/document.lm2#L2663)

  **Call shape [`mpack_load_u32`](../../docs/core_catalog/bindings/document.lm2#L2663):**

  ```lm2
  document\binary\mpack\mpack_load_u32(input_p)
  ```

  **Implementation in header:** [mpack-common.h:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-862)

  Source: [mpack-common.h:862](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L862)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fabc9d138d370636).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_load_u32](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L862)

- [`document\binary\mpack_load_u64`](../../docs/core_catalog/bindings/document.lm2#L2672)

  **Call shape [`mpack_load_u64`](../../docs/core_catalog/bindings/document.lm2#L2672):**

  ```lm2
  document\binary\mpack\mpack_load_u64(input_p)
  ```

  **Implementation in header:** [mpack-common.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-875)

  Source: [mpack-common.h:875](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L875)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ea2de03725d4048e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_load_u64](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L875)

- [`document\binary\mpack_load_u8`](../../docs/core_catalog/bindings/document.lm2#L2683)

  Helpers to perform unaligned network-endian loads and stores at arbitrary addresses. Byte-swapping builtins are used if they are available and if they improve performance.

  **Call shape [`mpack_load_u8`](../../docs/core_catalog/bindings/document.lm2#L2683):**

  ```lm2
  document\binary\mpack\mpack_load_u8(input_p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  These will remain available in the public API so feel free to
  use them for other purposes, but they are undocumented.

  </details>

  **Implementation in header:** [mpack-common.h:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-847)

  Source: [mpack-common.h:838](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L838) · [mpack-common.h:847](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L847)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_64e6d84257f9a2fe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_load_u8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L847)

- [`document\binary\mpack_print`](../../docs/core_catalog/bindings/document.lm2#L2779)

  Deprecated.

  **Call shape [`mpack_print`](../../docs/core_catalog/bindings/document.lm2#L2779):**

  ```lm2
  document\binary\mpack\mpack_print(input_data input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Renamed to mpack_print_data_to_stdout().

  </details>

  **Implementation in header:** [mpack-reader.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-879)

  Source: [mpack-reader.h:874](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L874) · [mpack-reader.h:879](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L879)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_5adc8578eaba33c6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_print_data_to_buffer`](../../docs/core_catalog/bindings/document.lm2#L2860)

  Converts a blob of MessagePack to a pseudo-JSON string for debugging purposes, placing the result in the given buffer with a null-terminator.

  **Call shape [`mpack_print_data_to_buffer`](../../docs/core_catalog/bindings/document.lm2#L2860):**

  ```lm2
  document\binary\mpack\mpack_print_data_to_buffer(input_data input_data_size input_buffer input_buffer_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the buffer does not have enough space, the result will be truncated (but
  it is guaranteed to be null-terminated.)

  This is only available in debug mode, and only if stdio is available (since
  it uses snprintf().) It's strictly for debugging purposes.

  </details>

  **C implementation:** [mpack-reader.c:1221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-1221)

  Source: [mpack-reader.h:830](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L830) · [mpack-reader.h:840](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L840)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0dfc6ec159c6765e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_print_data_to_callback`](../../docs/core_catalog/bindings/document.lm2#L2829)

  Converts a node to pseudo-JSON for debugging purposes, calling the given callback as many times as is necessary to output the character data.

  **Call shape [`mpack_print_data_to_callback`](../../docs/core_catalog/bindings/document.lm2#L2829):**

  ```lm2
  document\binary\mpack\mpack_print_data_to_callback(input_data input_size input_callback input_context)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  No null-terminator or trailing newline will be written.

  This is only available in debug mode, and only if stdio is available (since
  it uses snprintf().) It's strictly for debugging purposes.

  </details>

  **C implementation:** [mpack-reader.c:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-1240)

  Source: [mpack-reader.h:842](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L842) · [mpack-reader.h:851](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L851)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e4ff647658d9177c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_print_data_to_file`](../../docs/core_catalog/bindings/document.lm2#L2843)

  Converts a blob of MessagePack to pseudo-JSON for debugging purposes and pretty-prints it to the given file.

  **Call shape [`mpack_print_data_to_file`](../../docs/core_catalog/bindings/document.lm2#L2843):**

  ```lm2
  document\binary\mpack\mpack_print_data_to_file(input_data input_len input_file)
  ```

  **C implementation:** [mpack-reader.c:1252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-1252)

  Source: [mpack-reader.h:853](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L853) · [mpack-reader.h:857](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L857)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ec8e994b6b825516).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_print_data_to_stdout`](../../docs/core_catalog/bindings/document.lm2#L2786)

  Converts a blob of MessagePack to pseudo-JSON for debugging purposes and pretty-prints it to stdout.

  **Call shape [`mpack_print_data_to_stdout`](../../docs/core_catalog/bindings/document.lm2#L2786):**

  ```lm2
  document\binary\mpack\mpack_print_data_to_stdout(input_data input_len)
  ```

  **Implementation in header:** [mpack-reader.h:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-863)

  Source: [mpack-reader.h:859](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L859) · [mpack-reader.h:863](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L863)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_1f760cb728faa6ab).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_print_stdfile_to_callback`](../../docs/core_catalog/bindings/document.lm2#L3294)

  Converts the MessagePack contained in the given `FILE*` to pseudo-JSON for debugging purposes, calling the given callback as many times as is necessary to output the character data.

  **Call shape [`mpack_print_stdfile_to_callback`](../../docs/core_catalog/bindings/document.lm2#L3294):**

  ```lm2
  document\binary\mpack\mpack_print_stdfile_to_callback(input_file input_callback input_context)
  ```

  **C implementation:** [mpack-reader.c:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-1269)

  Source: [mpack-reader.h:867](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L867) · [mpack-reader.h:872](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L872)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_de464fa28dbcde42).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\pb_decode_bool`](../../docs/core_catalog/bindings/document.lm2#L7872)

  Decode a bool value in varint format.

  **Call shape [`pb_decode_bool`](../../docs/core_catalog/bindings/document.lm2#L7872):**

  ```lm2
  document\binary\nanopb\pb_decode_bool(input_stream input_dest)
  ```

  <a id="worked-capi_d09f8c7bad46bb3c"></a>
  **LMX example · `pb_decode_bool`**

  Record the answer from `pb_decode_bool` and count true results.

  ```lm2
  int: matches 0
  native_bool: flag document\binary\nanopb\pb_decode_bool(stream dest)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  Field decoders

  </details>

  **C implementation:** [pb_decode.c:1450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1450)

  Source: [pb_decode.c:1448](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.c#L1448) · [pb_decode.h:182](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_d09f8c7bad46bb3c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_decode_bool](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L183)

- [`document\binary\pb_decode_double_as_float`](../../docs/core_catalog/bindings/document.lm2#L7846)

  Decode a double value into float variable.

  **Call shape [`pb_decode_double_as_float`](../../docs/core_catalog/bindings/document.lm2#L7846):**

  ```lm2
  document\binary\nanopb\pb_decode_double_as_float(input_stream input_dest)
  ```

  **C implementation:** [pb_decode.c:1767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1767)

  Source: [pb_decode.h:204](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L204) · [pb_decode.h:205](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_ec49aebf299e2229).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_decode_double_as_float](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L205)

- [`document\binary\pb_decode_svarint`](../../docs/core_catalog/bindings/document.lm2#L7859)

  Decode an integer in the zig-zagged svarint format. This works for sint32 and sint64.

  **Call shape [`pb_decode_svarint`](../../docs/core_catalog/bindings/document.lm2#L7859):**

  ```lm2
  document\binary\nanopb\pb_decode_svarint(input_stream input_dest)
  ```

  **C implementation:** [pb_decode.c:1460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1460)

  Source: [pb_decode.h:185](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L185) · [pb_decode.h:188](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L188)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_d9aadb871499d889).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_decode_svarint](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L188)

- [`document\binary\pb_decode_varint`](../../docs/core_catalog/bindings/document.lm2#L7946)

  Decode an integer in the varint format. This works for enum, int32, int64, uint32 and uint64 field types.

  **Call shape [`pb_decode_varint`](../../docs/core_catalog/bindings/document.lm2#L7946):**

  ```lm2
  document\binary\nanopb\pb_decode_varint(input_stream input_dest)
  ```

  **C implementation:** [pb_decode.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-246)

  Source: [pb_decode.h:170](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L170) · [pb_decode.h:173](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L173)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_d4b0434a59cbbe38).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_decode_varint](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L173)

- [`document\binary\pb_decode_varint32`](../../docs/core_catalog/bindings/document.lm2#L7933)

  Decode an integer in the varint format. This works for enum, int32, and uint32 field types.

  **Call shape [`pb_decode_varint32`](../../docs/core_catalog/bindings/document.lm2#L7933):**

  ```lm2
  document\binary\nanopb\pb_decode_varint32(input_stream input_dest)
  ```

  **C implementation:** [pb_decode.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-240)

  Source: [pb_decode.h:178](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L178) · [pb_decode.h:180](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L180)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_332269acbc6c4581).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_decode_varint32](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L180)

### Strings, bytes and special values

| Arguments | Meaning and use |
| --- | --- |
| `reader`, `stream` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `count` | Value/element-count bounds, allowed numeric conversions and requirements for a CBOR semantic tag. |
| `buf`, `maxsize`, `byte_count`, `buffer_size`, `size`, `bufsize`, `length` | Storage for decoded bytes and its capacity. Byte/string operations count bytes; array/map count describes elements or pairs as defined by the format. |
| `substream`, `wire_type`, `eof` | Nanopb takes a field descriptor and destination object; substream bounds a nested field, and wire_type selects its decoding. Callbacks supply bytes and report errors. |

- [`document\binary\mpack_expect_key_cstr`](../../docs/core_catalog/bindings/document.lm2#L3531)

  Expects a string map key matching one of the strings in the given key list, marking it as found in the given bool array and returning its index.

  **Call shape [`mpack_expect_key_cstr`](../../docs/core_catalog/bindings/document.lm2#L3531):**

  ```lm2
  document\binary\mpack\mpack_expect_key_cstr(input_reader input_keys input_found input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is a helper for switching among string keys in a map. It is
  typically used with an enum with names matching the strings in the
  array to define the key indices. It should be called in the expression
  of a switch() statement. See `docs`/expect.md for an example.

  The found array must be cleared before expecting the first key. If the
  flag for a given key is already set when found (i.e. the map contains a
  duplicate key), mpack_error_invalid is flagged.

  If the key is unrecognized, count is returned and no error is flagged. If
  you want an error on unrecognized keys, flag an error in the default case
  in your switch; otherwise you must call mpack_discard() to discard its content.

  The maximum key length is the size of the buffer (keys are read in-place.)

  see: `docs`/expect.md

  </details>

  **C implementation:** [mpack-expect.c:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-863)

  Source: [mpack-expect.h:1445](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1445) · [mpack-expect.h:1471](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1471)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_728bef234dd6cd2e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_key_cstr](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1471)

- [`document\binary\mpack_expect_nil`](../../docs/core_catalog/bindings/document.lm2#L6519)

  Reads a nil, raising `mpack_error_type` if the value is not nil.

  **Call shape [`mpack_expect_nil`](../../docs/core_catalog/bindings/document.lm2#L6519):**

  ```lm2
  document\binary\mpack\mpack_expect_nil(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Other Basic Types

  </details>

  **C implementation:** [mpack-expect.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-322)

  Source: [mpack-expect.c:320](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.c#L320) · [mpack-expect.h:575](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L575)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_8e8b572be8ba15ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_nil](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L578)

- [`document\binary\mpack_expect_str`](../../docs/core_catalog/bindings/document.lm2#L6435)

  Reads the start of a string, returning its size in bytes.

  **Call shape [`mpack_expect_str`](../../docs/core_catalog/bindings/document.lm2#L6435):**

  ```lm2
  document\binary\mpack\mpack_expect_str(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The bytes follow and must be read separately with mpack_read_bytes()
  or mpack_read_bytes_inplace(). mpack_done_str() must be called
  once all bytes have been read.

  NUL bytes are allowed in the string, and no encoding checks are done.

  mpack_error_type is raised if the value is not a string.

  Str, Bin and Ext Functions

  </details>

  **C implementation:** [mpack-expect.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-491)

  Source: [mpack-expect.c:489](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.c#L489) · [mpack-expect.h:925](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L925)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_53a88264dfa354b5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_str](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L936)

- [`document\binary\mpack_expect_str_buf`](../../docs/core_catalog/bindings/document.lm2#L3946)

  Reads a string of at most the given size, writing it into the given buffer and returning its size in bytes.

  **Call shape [`mpack_expect_str_buf`](../../docs/core_catalog/bindings/document.lm2#L3946):**

  ```lm2
  document\binary\mpack\mpack_expect_str_buf(input_reader input_buf input_bufsize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This does not add a null-terminator! Use mpack_expect_cstr() to
  add a null-terminator.

  NUL bytes are allowed in the string, and no encoding checks are done.

  </details>

  **C implementation:** [mpack-expect.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-522)

  Source: [mpack-expect.h:938](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L938) · [mpack-expect.h:947](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L947)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_af21388162d283a7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_str_buf](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L947)

- [`document\binary\mpack_expect_str_length`](../../docs/core_catalog/bindings/document.lm2#L4441)

  Reads the start of a string, raising an error if its length is not exactly the given number of bytes (not including any null-terminator.)

  **Call shape [`mpack_expect_str_length`](../../docs/core_catalog/bindings/document.lm2#L4441):**

  ```lm2
  document\binary\mpack\mpack_expect_str_length(input_reader input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The bytes follow and must be read separately with mpack_read_bytes()
  or mpack_read_bytes_inplace(). `mpack_done_str`() must be called
  once all bytes have been read.

  mpack_error_type is raised if the value is not a string or if its
  length does not match.

  </details>

  **Implementation in header:** [mpack-expect.h:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-997)

  Source: [mpack-expect.h:986](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L986) · [mpack-expect.h:997](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L997)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b74af754eae42b81).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_str_length](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L997)

- [`document\binary\mpack_expect_str_match`](../../docs/core_catalog/bindings/document.lm2#L3599)

  Reads a string, ensuring it exactly matches the given string.

  **Call shape [`mpack_expect_str_match`](../../docs/core_catalog/bindings/document.lm2#L3599):**

  ```lm2
  document\binary\mpack\mpack_expect_str_match(input_reader input_str input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Remember that maps are unordered in JSON. Don't use this for map keys
  unless the map has only a single key!

  </details>

  **C implementation:** [mpack-expect.c:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-688)

  Source: [mpack-expect.h:1002](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1002) · [mpack-expect.h:1008](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1008)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_bae4a17def543ac5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_str_match](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1008)

- [`document\binary\mpack_expect_str_max`](../../docs/core_catalog/bindings/document.lm2#L4492)

  Reads the start of a string, raising an error if its length is not at most the given number of bytes (not including any null-terminator.)

  **Call shape [`mpack_expect_str_max`](../../docs/core_catalog/bindings/document.lm2#L4492):**

  ```lm2
  document\binary\mpack\mpack_expect_str_max(input_reader input_maxsize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The bytes follow and must be read separately with mpack_read_bytes()
  or mpack_read_bytes_inplace(). `mpack_done_str`() must be called
  once all bytes have been read.

  mpack_error_type If the value is not a string.
  mpack_error_too_big If the string's length in bytes is larger than the given maximum size.

  </details>

  **Implementation in header:** [mpack-expect.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-977)

  Source: [mpack-expect.h:966](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L966) · [mpack-expect.h:977](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L977)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_566153917c9bf9ac).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_str_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L977)

- [`document\binary\mpack_expect_tag`](../../docs/core_catalog/bindings/document.lm2#L3875)

  Reads a MessagePack object header (an MPack tag), expecting it to exactly match the given tag.

  **Call shape [`mpack_expect_tag`](../../docs/core_catalog/bindings/document.lm2#L3875):**

  ```lm2
  document\binary\mpack\mpack_expect_tag(input_reader input_tag)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the type is compound (i.e. is a map, array, string, binary or
  extension type), additional reads are required to get the contained
  data, and the corresponding done function must be called when done.

  mpack_error_type if the tag does not match

  see: mpack_read_bytes()
  see: mpack_done_array()
  see: mpack_done_map()
  see: mpack_done_str()
  see: mpack_done_bin()
  see: mpack_done_ext()

  </details>

  **C implementation:** [mpack-expect.c:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-710)

  Source: [mpack-expect.h:1330](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1330) · [mpack-expect.h:1347](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1347)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_5fa7a2d8d2b5f434).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_tag](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1347)

- [`document\binary\mpack_expect_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L3990)

  Reads a string into the given buffer, ensures it is a valid UTF-8 string without NUL characters, and adds a null-terminator at the end.

  **Call shape [`mpack_expect_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L3990):**

  ```lm2
  document\binary\mpack\mpack_expect_utf8_cstr(input_reader input_buf input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This does not accept any UTF-8 variant such as Modified UTF-8, CESU-8 or
  WTF-8. Only pure UTF-8 is allowed, but without the NUL character, since
  it cannot be represented in a null-terminated string.

  Raises mpack_error_too_big if there is not enough room for the string and null-terminator.
  Raises mpack_error_type if the value is not a string or is not a valid UTF-8 string.

  </details>

  **C implementation:** [mpack-expect.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-626)

  Source: [mpack-expect.h:1019](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1019) · [mpack-expect.h:1030](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fe8a49510e768682).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_utf8_cstr](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1030)

- [`document\binary\mpack_expect_utf8_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L4305)

  Reads a string with the given total maximum size (including space for a null-terminator), allocates storage for it, ensures it is valid UTF-8 with no null-bytes, and adds a null-terminator at the end. You assume ownership of the returned pointer if reading succeeds.

  **Call shape [`mpack_expect_utf8_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L4305):**

  ```lm2
  document\binary\mpack\mpack_expect_utf8_cstr_alloc(input_reader input_maxsize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The length in bytes of the string, not including the null-terminator,
  will be written to size.

  This does not accept any UTF-8 variant such as Modified UTF-8, CESU-8 or
  WTF-8. Only pure UTF-8 is allowed, but without the NUL character, since
  it cannot be represented in a null-terminated string.

  The allocated string must be freed with MPACK_FREE() (or simply free()
  if MPack's allocator hasn't been customized.)
  if you want a null-terminator.

  mpack_error_too_big If the string plus null-terminator is larger
  than the given maxsize.
  mpack_error_type If the value is not a string or contains
  invalid UTF-8 or a null byte.

  </details>

  **C implementation:** [mpack-expect.c:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-674)

  Source: [mpack-expect.h:1047](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1047) · [mpack-expect.h:1069](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1069)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_56d5a1ef07d611bb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_utf8_cstr_alloc](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1069)

- [`document\binary\mpack_peek_tag`](../../docs/core_catalog/bindings/document.lm2#L6345)

  Parses the next MessagePack object header (an MPack tag) without advancing the reader.

  **Call shape [`mpack_peek_tag`](../../docs/core_catalog/bindings/document.lm2#L6345):**

  ```lm2
  document\binary\mpack\mpack_peek_tag(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If an error occurs, the reader is placed in an error state and a
  nil tag is returned. If the reader is already in an error state,
  a nil tag is returned.

  note: Maps in JSON are unordered, so it is recommended not to expect
  a specific ordering for your map values in case your data is converted
  to/from JSON.

  see: mpack_read_tag()
  see: mpack_discard()

  </details>

  **C implementation:** [mpack-reader.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-976)

  Source: [mpack-reader.h:467](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L467) · [mpack-reader.h:482](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L482)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_863d677abecce32f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_bytes`](../../docs/core_catalog/bindings/document.lm2#L4016)

  Reads bytes from a string, binary blob or extension object, copying them into the given buffer.

  **Call shape [`mpack_read_bytes`](../../docs/core_catalog/bindings/document.lm2#L4016):**

  ```lm2
  document\binary\mpack\mpack_read_bytes(input_reader input_p input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A str, bin or ext must have been opened by a call to mpack_read_tag()
  which yielded one of these types, or by a call to an expect function
  such as mpack_expect_str() or mpack_expect_bin().

  If an error occurs, the buffer contents are undefined.

  This can be called multiple times for a single str, bin or ext
  to read the data in chunks. The total data read must add up
  to the size of the object.

  </details>

  **C implementation:** [mpack-reader.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-441)

  Source: [mpack-reader.h:499](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L499) · [mpack-reader.h:517](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L517)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_675fd5820161b808).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_bytes_alloc`](../../docs/core_catalog/bindings/document.lm2#L4270)

  Reads bytes from a string, binary blob or extension object, allocating storage for them and returning the allocated pointer.

  **Call shape [`mpack_read_bytes_alloc`](../../docs/core_catalog/bindings/document.lm2#L4270):**

  ```lm2
  document\binary\mpack\mpack_read_bytes_alloc(input_reader input_count)
  ```

  <a id="worked-capi_a1ec6f051041eb91"></a>
  **LMX example · `mpack_read_bytes_alloc`**

  Save the address returned by `mpack_read_bytes_alloc` and check it before accessing the data.

  ```lm2
  @char: address document\binary\mpack\mpack_read_bytes_alloc(reader count)
  int: hasAddress address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  The allocated string must be freed with MPACK_FREE() (or simply free()
  if MPack's allocator hasn't been customized.)

  Returns NULL if any error occurs, or if count is zero.

  </details>

  **Implementation in header:** [mpack-reader.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-621)

  Source: [mpack-reader.h:612](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L612) · [mpack-reader.h:621](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L621)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a1ec6f051041eb91).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_bytes_alloc_impl`](../../docs/core_catalog/bindings/document.lm2#L4333)

  This can optionally add a null-terminator, but it does not check whether the data contains null bytes. This must be done separately in a cstring read function (possibly as part of a UTF-8 check.)

  **Call shape [`mpack_read_bytes_alloc_impl`](../../docs/core_catalog/bindings/document.lm2#L4333):**

  ```lm2
  document\binary\mpack\mpack_read_bytes_alloc_impl(input_reader input_count input_null_terminated)
  ```

  **C implementation:** [mpack-reader.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-508)

  Source: [mpack-reader.h:606](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L606) · [mpack-reader.h:609](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L609)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a4699eac5684a223).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_bytes_inplace`](../../docs/core_catalog/bindings/document.lm2#L4206)

  Reads bytes from a string, binary blob or extension object in-place in the buffer. This can be used to avoid copying the data.

  **Call shape [`mpack_read_bytes_inplace`](../../docs/core_catalog/bindings/document.lm2#L4206):**

  ```lm2
  document\binary\mpack\mpack_read_bytes_inplace(input_reader input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A str, bin or ext must have been opened by a call to mpack_read_tag()
  which yielded one of these types, or by a call to an expect function
  such as mpack_expect_str() or mpack_expect_bin().

  If the bytes are from a string, the string is not null-terminated! Use
  mpack_read_cstr() to copy the string into a buffer and add a null-terminator.

  The returned pointer is invalidated on the next read, or when the buffer
  is destroyed.

  The reader will move data around in the buffer if needed to ensure that
  the pointer can always be returned, so this should only be used if
  count is very small compared to the buffer size. If you need to check
  whether a small size is reasonable (for example you intend to handle small and
  large sizes differently), you can call mpack_should_read_bytes_inplace().

  This can be called multiple times for a single str, bin or ext
  to read the data in chunks. The total data read must add up
  to the size of the object.

  NULL is returned if the reader is in an error state.

  mpack_error_too_big if the requested size is larger than the buffer size

  see: mpack_should_read_bytes_inplace()

  </details>

  **C implementation:** [mpack-reader.c:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-564)

  Source: [mpack-reader.h:626](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L626) · [mpack-reader.h:656](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L656)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b39737ed81988f2d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_cstr`](../../docs/core_catalog/bindings/document.lm2#L4050)

  Reads bytes from a string, ensures that the string contains no NUL bytes, copies the bytes into the given buffer and adds a null-terminator.

  **Call shape [`mpack_read_cstr`](../../docs/core_catalog/bindings/document.lm2#L4050):**

  ```lm2
  document\binary\mpack\mpack_read_cstr(input_reader input_buf input_buffer_size input_byte_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A string must have been opened by a call to mpack_read_tag() which
  yielded a string, or by a call to an expect function such as
  mpack_expect_str().

  The given byte count must match the size of the string as returned
  by the tag or expect function. The string will only be copied if
  the buffer is large enough to store it.

  If an error occurs, the buffer will contain an empty string.

  mpack_error_too_big if the string plus null-terminator is larger than the given buffer size
  mpack_error_type if the string contains a null byte.

  note: If you know the object will be a string before reading it,
  it is highly recommended to use mpack_expect_cstr() instead.
  Alternatively you could use mpack_peek_tag() and call
  mpack_expect_cstr() if it's a string.

  see: mpack_peek_tag()
  see: mpack_expect_cstr()
  see: mpack_expect_utf8_cstr()

  </details>

  **C implementation:** [mpack-reader.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-476)

  Source: [mpack-reader.h:544](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L544) · [mpack-reader.h:570](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L570)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9615a53f959fe922).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_native_straddle`](../../docs/core_catalog/bindings/document.lm2#L4033)

  Reads count bytes into p. Used when there are not enough bytes left in the buffer to satisfy a read.

  **Call shape [`mpack_read_native_straddle`](../../docs/core_catalog/bindings/document.lm2#L4033):**

  ```lm2
  document\binary\mpack\mpack_read_native_straddle(input_reader input_p input_count)
  ```

  **C implementation:** [mpack-reader.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-294)

  Source: [mpack-reader.c:292](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.c#L292) · [mpack-reader.h:914](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L914)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_41edf4a40ada7cae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_tag`](../../docs/core_catalog/bindings/document.lm2#L6351)

  Reads a MessagePack object header (an MPack tag.)

  **Call shape [`mpack_read_tag`](../../docs/core_catalog/bindings/document.lm2#L6351):**

  ```lm2
  document\binary\mpack\mpack_read_tag(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If an error occurs, the reader is placed in an error state and a
  nil tag is returned. If the reader is already in an error state,
  a nil tag is returned.

  If the type is compound (i.e. is a map, array, string, binary or
  extension type), additional reads are required to get the contained
  data, and the corresponding done function must be called when done.

  note: Maps in JSON are unordered, so it is recommended not to expect
  a specific ordering for your map values in case your data is converted
  to/from JSON.

  see: mpack_read_bytes()
  see: mpack_done_array()
  see: mpack_done_map()
  see: mpack_done_str()
  see: mpack_done_bin()
  see: mpack_done_ext()

  </details>

  **C implementation:** [mpack-reader.c:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-933)

  Source: [mpack-reader.h:443](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L443) · [mpack-reader.h:465](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L465)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_927f3a2034dcf784).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L4060)

  Reads bytes from a string, ensures that the string is valid UTF-8 with no NUL bytes, copies the bytes into the given buffer and adds a null-terminator.

  **Call shape [`mpack_read_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L4060):**

  ```lm2
  document\binary\mpack\mpack_read_utf8_cstr(input_reader input_buf input_buffer_size input_byte_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A string must have been opened by a call to mpack_read_tag() which
  yielded a string, or by a call to an expect function such as
  mpack_expect_str().

  The given byte count must match the size of the string as returned
  by the tag or expect function. The string will only be copied if
  the buffer is large enough to store it.

  This does not accept any UTF-8 variant such as Modified UTF-8, CESU-8 or
  WTF-8. Only pure UTF-8 is allowed, but without the NUL character, since
  it cannot be represented in a null-terminated string.

  If an error occurs, the buffer will contain an empty string.

  mpack_error_too_big if the string plus null-terminator is larger than the given buffer size
  mpack_error_type if the string contains invalid UTF-8 or a null byte.

  note: If you know the object will be a string before reading it,
  it is highly recommended to use mpack_expect_utf8_cstr() instead.
  Alternatively you could use mpack_peek_tag() and call
  mpack_expect_utf8_cstr() if it's a string.

  see: mpack_peek_tag()
  see: mpack_expect_utf8_cstr()

  </details>

  **C implementation:** [mpack-reader.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-486)

  Source: [mpack-reader.h:572](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L572) · [mpack-reader.h:602](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L602)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7bb9e3119a3a22ba).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_context`](../../docs/core_catalog/bindings/document.lm2#L6381)

  Returns the custom context for reader callbacks.

  **Call shape [`mpack_reader_context`](../../docs/core_catalog/bindings/document.lm2#L6381):**

  ```lm2
  document\binary\mpack\mpack_reader_context(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: mpack_reader_set_context
  see: mpack_reader_set_fill
  see: mpack_reader_set_skip

  </details>

  **Implementation in header:** [mpack-reader.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-305)

  Source: [mpack-reader.h:298](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L298) · [mpack-reader.h:305](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d54be581eb873cb0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_destroy`](../../docs/core_catalog/bindings/document.lm2#L6319)

  Cleans up the MPack reader, ensuring that all compound elements have been completely read. Returns the final error state of the reader.

  **Call shape [`mpack_reader_destroy`](../../docs/core_catalog/bindings/document.lm2#L6319):**

  ```lm2
  document\binary\mpack\mpack_reader_destroy(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will assert in tracking mode if the reader is not in an error
  state and has any incomplete reads. If you want to cancel reading
  in the middle of a document, you need to flag an error on the reader
  before destroying it (such as mpack_error_data).

  see: mpack_read_tag()
  see: mpack_reader_flag_error()
  see: mpack_error_data

  </details>

  **C implementation:** [mpack-reader.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-185)

  Source: [mpack-reader.h:260](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L260) · [mpack-reader.h:274](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L274)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f0a8fe877c8a9bdb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_ensure_straddle`](../../docs/core_catalog/bindings/document.lm2#L4250)

  **Call shape [`mpack_reader_ensure_straddle`](../../docs/core_catalog/bindings/document.lm2#L4250):**

  ```lm2
  document\binary\mpack\mpack_reader_ensure_straddle(input_reader input_count)
  ```

  Source: [mpack-reader.h:898](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L898)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_455c9ae42eac5e70).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_set_context`](../../docs/core_catalog/bindings/document.lm2#L3915)

  Sets the custom pointer to pass to the reader callbacks, such as fill or teardown.

  **Call shape [`mpack_reader_set_context`](../../docs/core_catalog/bindings/document.lm2#L3915):**

  ```lm2
  document\binary\mpack\mpack_reader_set_context(input_reader input_context)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: mpack_reader_context()

  </details>

  **Implementation in header:** [mpack-reader.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-294)

  Source: [mpack-reader.h:285](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L285) · [mpack-reader.h:294](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L294)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_8e4db64feb283ff9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L4225)

  **Call shape [`mpack_reader_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L4225):**

  ```lm2
  document\binary\mpack\mpack_reader_track_bytes(input_reader input_count)
  ```

  **Implementation in header:** [mpack-reader.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-944)

  Source: [mpack-reader.h:944](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L944)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4de283f9ad930ecc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_track_str_bytes_all`](../../docs/core_catalog/bindings/document.lm2#L4231)

  **Call shape [`mpack_reader_track_str_bytes_all`](../../docs/core_catalog/bindings/document.lm2#L4231):**

  ```lm2
  document\binary\mpack\mpack_reader_track_str_bytes_all(input_reader input_count)
  ```

  **Implementation in header:** [mpack-reader.h:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-949)

  Source: [mpack-reader.h:949](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L949)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_c31a2eef012734fe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_should_read_bytes_inplace`](../../docs/core_catalog/bindings/document.lm2#L4257)

  Returns true if it's a good idea to read the given number of bytes in-place.

  **Call shape [`mpack_should_read_bytes_inplace`](../../docs/core_catalog/bindings/document.lm2#L4257):**

  ```lm2
  document\binary\mpack\mpack_should_read_bytes_inplace(input_reader input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the read will be larger than some small fraction of the buffer size,
  this will return false to avoid shuffling too much data back and forth
  in the buffer.

  Use this if you're expecting arbitrary size data, and you want to read
  in-place for the best performance when possible but will fall back to
  a normal read if the data is too large.

  see: mpack_read_bytes_inplace()

  </details>

  **Implementation in header:** [mpack-reader.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-708)

  Source: [mpack-reader.h:694](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L694) · [mpack-reader.h:708](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L708)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_c61408ee6c15329f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_skip_bytes`](../../docs/core_catalog/bindings/document.lm2#L4282)

  Skips bytes from the underlying stream. This is used only to skip the contents of a string, binary blob or extension object.

  **Call shape [`mpack_skip_bytes`](../../docs/core_catalog/bindings/document.lm2#L4282):**

  ```lm2
  document\binary\mpack\mpack_skip_bytes(input_reader input_count)
  ```

  **C implementation:** [mpack-reader.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-395)

  Source: [mpack-reader.h:493](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L493) · [mpack-reader.h:497](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L497)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_8a3379c356e9cefb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\pb_decode_tag`](../../docs/core_catalog/bindings/document.lm2#L7920)

  Decode the tag for the next field in the stream. Gives the wire type and field tag. At end of the message, returns false and sets eof to true.

  **Call shape [`pb_decode_tag`](../../docs/core_catalog/bindings/document.lm2#L7920):**

  ```lm2
  document\binary\nanopb\pb_decode_tag(input_stream input_wire_type input_tag input_eof)
  ```

  **C implementation:** [pb_decode.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-294)

  Source: [pb_decode.h:163](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L163) · [pb_decode.h:165](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_bc02e1b443fd3ecf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_decode_tag](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L165)

- [`document\binary\pb_istream_from_buffer`](../../docs/core_catalog/bindings/document.lm2#L7669)

  Create an input stream for reading from a memory buffer.

  **Call shape [`pb_istream_from_buffer`](../../docs/core_catalog/bindings/document.lm2#L7669):**

  ```lm2
  document\binary\nanopb\pb_istream_from_buffer(input_buf input_msglen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  msglen should be the actual length of the message, not the full size of
  allocated buffer.

  Alternatively, you can use a custom stream that reads directly from e.g.
  a file or a network socket.

  </details>

  **C implementation:** [pb_decode.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-143)

  Source: [pb_decode.h:143](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L143) · [pb_decode.h:151](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_749724f6a09cbfc0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_istream_from_buffer](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L151)

- [`document\binary\pb_make_string_substream`](../../docs/core_catalog/bindings/document.lm2#L8221)

  Make a limited-length substream for reading a PB_WT_STRING field.

  **Call shape [`pb_make_string_substream`](../../docs/core_catalog/bindings/document.lm2#L8221):**

  ```lm2
  document\binary\nanopb\pb_make_string_substream(input_stream input_substream)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Decode string length from stream and return a substream with limited length.
  Remember to close the substream using pb_close_string_substream().

  </details>

  **C implementation:** [pb_decode.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-365)

  Source: [pb_decode.c:362](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.c#L362) · [pb_decode.h:208](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_310818ad93097060).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_make_string_substream](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L209)

### State, buffers and completion

| Arguments | Meaning and use |
| --- | --- |
| `reader`, `stream` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `count` | Value/element-count bounds, allowed numeric conversions and requirements for a CBOR semantic tag. |
| `buf`, `dest`, `data`, `size`, `buffer`, `bufsize`, `byte_count` | Storage for decoded bytes and its capacity. Byte/string operations count bytes; array/map count describes elements or pairs as defined by the format. |
| `fields`, `dest_struct`, `error`, `wire_type`, `fill`, `skip`, `teardown`, `error_fn` | Nanopb takes a field descriptor and destination object; substream bounds a nested field, and wire_type selects its decoding. Callbacks supply bytes and report errors. |

- [`document\binary\mpack_expect_timestamp`](../../docs/core_catalog/bindings/document.lm2#L6361)

  Reads a timestamp.

  **Call shape [`mpack_expect_timestamp`](../../docs/core_catalog/bindings/document.lm2#L6361):**

  ```lm2
  document\binary\mpack\mpack_expect_timestamp(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This requires `MPACK_EXTENSIONS`.

  </details>

  **C implementation:** [mpack-expect.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-345)

  Source: [mpack-expect.h:607](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L607) · [mpack-expect.h:612](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L612)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e1b2d28b4599b0a6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_timestamp](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L612)

- [`document\binary\mpack_expect_timestamp_truncate`](../../docs/core_catalog/bindings/document.lm2#L6298)

  Reads a timestamp in seconds, truncating the nanoseconds (if any).

  **Call shape [`mpack_expect_timestamp_truncate`](../../docs/core_catalog/bindings/document.lm2#L6298):**

  ```lm2
  document\binary\mpack\mpack_expect_timestamp_truncate(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This requires `MPACK_EXTENSIONS`.

  </details>

  **C implementation:** [mpack-expect.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-361)

  Source: [mpack-expect.h:614](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L614) · [mpack-expect.h:619](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L619)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_3fc710510143c7a5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_timestamp_truncate](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L619)

- [`document\binary\mpack_expect_true`](../../docs/core_catalog/bindings/document.lm2#L6525)

  Reads a boolean, raising `mpack_error_type` if its value is not `true.`

  **Call shape [`mpack_expect_true`](../../docs/core_catalog/bindings/document.lm2#L6525):**

  ```lm2
  document\binary\mpack\mpack_expect_true(input_reader)
  ```

  **C implementation:** [mpack-expect.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-334)

  Source: [mpack-expect.h:587](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L587) · [mpack-expect.h:590](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L590)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_79f2e7587c7af157).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_true](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L590)

- [`document\binary\mpack_expect_utf8`](../../docs/core_catalog/bindings/document.lm2#L3954)

  Reads a string into the given buffer, ensuring it is a valid UTF-8 string and returning its size in bytes.

  **Call shape [`mpack_expect_utf8`](../../docs/core_catalog/bindings/document.lm2#L3954):**

  ```lm2
  document\binary\mpack\mpack_expect_utf8(input_reader input_buf input_bufsize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This does not add a null-terminator! Use mpack_expect_utf8_cstr() to
  add a null-terminator.

  This does not accept any UTF-8 variant such as Modified UTF-8, CESU-8 or
  WTF-8. Only pure UTF-8 is allowed.

  NUL bytes are allowed in the string (as they are in UTF-8.)

  Raises mpack_error_too_big if there is not enough room for the string.
  Raises mpack_error_type if the value is not a string or is not a valid UTF-8 string.

  </details>

  **C implementation:** [mpack-expect.c:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-542)

  Source: [mpack-expect.h:949](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L949) · [mpack-expect.h:964](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L964)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d6ca39c32a2b0212).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_utf8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L964)

- [`document\binary\mpack_load_i16`](../../docs/core_catalog/bindings/document.lm2#L2618)

  **Call shape [`mpack_load_i16`](../../docs/core_catalog/bindings/document.lm2#L2618):**

  ```lm2
  document\binary\mpack\mpack_load_i16(input_p)
  ```

  **Implementation in header:** [mpack-common.h:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-939)

  Source: [mpack-common.h:939](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L939)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ea1d35da5185199d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_load_i16](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L939)

- [`document\binary\mpack_load_i32`](../../docs/core_catalog/bindings/document.lm2#L2627)

  **Call shape [`mpack_load_i32`](../../docs/core_catalog/bindings/document.lm2#L2627):**

  ```lm2
  document\binary\mpack\mpack_load_i32(input_p)
  ```

  **Implementation in header:** [mpack-common.h:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-940)

  Source: [mpack-common.h:940](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L940)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_81dc0dbe66d1c079).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_load_i32](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L940)

- [`document\binary\mpack_load_i64`](../../docs/core_catalog/bindings/document.lm2#L2636)

  **Call shape [`mpack_load_i64`](../../docs/core_catalog/bindings/document.lm2#L2636):**

  ```lm2
  document\binary\mpack\mpack_load_i64(input_p)
  ```

  **Implementation in header:** [mpack-common.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-941)

  Source: [mpack-common.h:941](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L941)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_807438a07dbf2212).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_load_i64](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L941)

- [`document\binary\mpack_load_i8`](../../docs/core_catalog/bindings/document.lm2#L2645)

  **Call shape [`mpack_load_i8`](../../docs/core_catalog/bindings/document.lm2#L2645):**

  ```lm2
  document\binary\mpack\mpack_load_i8(input_p)
  ```

  **Implementation in header:** [mpack-common.h:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-938)

  Source: [mpack-common.h:938](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L938)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_596d455ce88dd80c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_load_i8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L938)

- [`document\binary\mpack_read_native`](../../docs/core_catalog/bindings/document.lm2#L4025)

  Reads count bytes into p, deferring to mpack_read_native_straddle() if more bytes are needed than are available in the buffer.

  **Call shape [`mpack_read_native`](../../docs/core_catalog/bindings/document.lm2#L4025):**

  ```lm2
  document\binary\mpack\mpack_read_native(input_reader input_p input_count)
  ```

  **Implementation in header:** [mpack-reader.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-918)

  Source: [mpack-reader.h:916](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L916) · [mpack-reader.h:918](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L918)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f6cc7b7f97944949).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_timestamp`](../../docs/core_catalog/bindings/document.lm2#L4317)

  Reads a timestamp contained in an ext object of the given size, closing the ext type.

  **Call shape [`mpack_read_timestamp`](../../docs/core_catalog/bindings/document.lm2#L4317):**

  ```lm2
  document\binary\mpack\mpack_read_timestamp(input_reader input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  An ext object of exttype `MPACK_EXTTYPE_TIMESTAMP` must have been opened
  by a call to e.g. mpack_read_tag() or mpack_expect_ext().

  You must NOT call mpack_done_ext() after calling this. A timestamp ext
  object can only contain a single timestamp value, so this calls
  mpack_done_ext() automatically.

  mpack_error_invalid if the size is not one of the supported
  timestamp sizes, or if the nanoseconds are out of range.

  note: This requires `MPACK_EXTENSIONS`.

  </details>

  **C implementation:** [mpack-reader.c:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-1035)

  Source: [mpack-reader.h:713](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L713) · [mpack-reader.h:729](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L729)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fdf53eb3fd9766f4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_utf8`](../../docs/core_catalog/bindings/document.lm2#L4003)

  Reads bytes from a string, ensures that the string is valid UTF-8, and copies the bytes into the given buffer.

  **Call shape [`mpack_read_utf8`](../../docs/core_catalog/bindings/document.lm2#L4003):**

  ```lm2
  document\binary\mpack\mpack_read_utf8(input_reader input_p input_byte_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A string must have been opened by a call to mpack_read_tag() which
  yielded a string, or by a call to an expect function such as
  mpack_expect_str().

  The given byte count must match the complete size of the string as
  returned by the tag or expect function. You must ensure that the
  buffer fits the data.

  This does not accept any UTF-8 variant such as Modified UTF-8, CESU-8 or
  WTF-8. Only pure UTF-8 is allowed.

  If an error occurs, the buffer contents are undefined.

  Unlike mpack_read_bytes(), this cannot be used to read the data in
  chunks (since this might split a character's UTF-8 bytes, and the
  reader does not keep track of the UTF-8 decoding state between reads.)

  mpack_error_type if the string contains invalid UTF-8.

  </details>

  **C implementation:** [mpack-reader.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-447)

  Source: [mpack-reader.h:519](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L519) · [mpack-reader.h:542](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L542)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cf8a083eca503f7d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_utf8_inplace`](../../docs/core_catalog/bindings/document.lm2#L4214)

  Reads bytes from a string in-place in the buffer and ensures they are valid UTF-8. This can be used to avoid copying the data.

  **Call shape [`mpack_read_utf8_inplace`](../../docs/core_catalog/bindings/document.lm2#L4214):**

  ```lm2
  document\binary\mpack\mpack_read_utf8_inplace(input_reader input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A string must have been opened by a call to mpack_read_tag() which
  yielded a string, or by a call to an expect function such as
  mpack_expect_str().

  The string is not null-terminated! Use mpack_read_utf8_cstr() to
  copy the string into a buffer and add a null-terminator.

  The returned pointer is invalidated on the next read, or when the buffer
  is destroyed.

  The reader will move data around in the buffer if needed to ensure that
  the pointer can always be returned, so this should only be used if
  count is very small compared to the buffer size. If you need to check
  whether a small size is reasonable (for example you intend to handle small and
  large sizes differently), you can call mpack_should_read_bytes_inplace().

  This does not accept any UTF-8 variant such as Modified UTF-8, CESU-8 or
  WTF-8. Only pure UTF-8 is allowed.

  Unlike mpack_read_bytes_inplace(), this cannot be used to read the data in
  chunks (since this might split a character's UTF-8 bytes, and the
  reader does not keep track of the UTF-8 decoding state between reads.)

  NULL is returned if the reader is in an error state.

  mpack_error_type if the string contains invalid UTF-8
  mpack_error_too_big if the requested size is larger than the buffer size

  see: mpack_should_read_bytes_inplace()

  </details>

  **C implementation:** [mpack-reader.c:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-569)

  Source: [mpack-reader.h:658](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L658) · [mpack-reader.h:692](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L692)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ee785aa1eca1d1da).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_ensure`](../../docs/core_catalog/bindings/document.lm2#L4244)

  Ensures there are at least `count` bytes left in the data, raising an error and returning false if more data cannot be made available.

  **Call shape [`mpack_reader_ensure`](../../docs/core_catalog/bindings/document.lm2#L4244):**

  ```lm2
  document\binary\mpack\mpack_reader_ensure(input_reader input_count)
  ```

  **Implementation in header:** [mpack-reader.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-905)

  Source: [mpack-reader.h:900](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L900) · [mpack-reader.h:905](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L905)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_02d8d75f5a0de138).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_error`](../../docs/core_catalog/bindings/document.lm2#L6325)

  Queries the error state of the MPack reader.

  **Call shape [`mpack_reader_error`](../../docs/core_catalog/bindings/document.lm2#L6325):**

  ```lm2
  document\binary\mpack\mpack_reader_error(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If a reader is in an error state, you should discard all data since the
  last time the error flag was checked. The error flag cannot be cleared.

  </details>

  **Implementation in header:** [mpack-reader.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-391)

  Source: [mpack-reader.h:385](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L385) · [mpack-reader.h:391](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L391)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f54528396792673e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_flag_error`](../../docs/core_catalog/bindings/document.lm2#L3807)

  Places the reader in the given error state, calling the error callback if one is set.

  **Call shape [`mpack_reader_flag_error`](../../docs/core_catalog/bindings/document.lm2#L3807):**

  ```lm2
  document\binary\mpack\mpack_reader_flag_error(input_reader input_error)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This allows you to externally flag errors, for example if you are validating
  data as you read it.

  If the reader is already in an error state, this call is ignored and no
  error callback is called.

  </details>

  **C implementation:** [mpack-reader.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-213)

  Source: [mpack-reader.h:395](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L395) · [mpack-reader.h:405](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L405)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a251d440ae43e8b5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_flag_if_error`](../../docs/core_catalog/bindings/document.lm2#L3796)

  Places the reader in the given error state if the given error is not mpack_ok, returning the resulting error state of the reader.

  **Call shape [`mpack_reader_flag_if_error`](../../docs/core_catalog/bindings/document.lm2#L3796):**

  ```lm2
  document\binary\mpack\mpack_reader_flag_if_error(input_reader input_error)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This allows you to externally flag errors, for example if you are validating
  data as you read it.

  If the given error is mpack_ok or if the reader is already in an error state,
  this call is ignored and the actual error state of the reader is returned.

  </details>

  **Implementation in header:** [mpack-reader.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-417)

  Source: [mpack-reader.h:407](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L407) · [mpack-reader.h:417](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L417)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_c5c353a24a8ce9ee).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_init`](../../docs/core_catalog/bindings/document.lm2#L4076)

  Initializes an MPack reader with the given buffer. The reader does not assume ownership of the buffer, but the buffer must be writeable if a fill function will be used to refill it.

  **Call shape [`mpack_reader_init`](../../docs/core_catalog/bindings/document.lm2#L4076):**

  ```lm2
  document\binary\mpack\mpack_reader_init(input_reader input_buffer input_size input_count)
  ```

  **C implementation:** [mpack-reader.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-32)

  Source: [mpack-reader.h:176](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L176) · [mpack-reader.h:186](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L186)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2e6b4f7e3f7d3a65).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_init_data`](../../docs/core_catalog/bindings/document.lm2#L3586)

  Initializes an MPack reader to parse a pre-loaded contiguous chunk of data. The reader does not assume ownership of the data.

  **Call shape [`mpack_reader_init_data`](../../docs/core_catalog/bindings/document.lm2#L3586):**

  ```lm2
  document\binary\mpack\mpack_reader_init_data(input_reader input_data input_count)
  ```

  **C implementation:** [mpack-reader.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-57)

  Source: [mpack-reader.h:194](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L194) · [mpack-reader.h:202](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L202)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e21b7ebab4e06978).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_init_error`](../../docs/core_catalog/bindings/document.lm2#L3815)

  Initializes an MPack reader directly into an error state. Use this if you are writing a wrapper to mpack_reader_init() which can fail its setup.

  **Call shape [`mpack_reader_init_error`](../../docs/core_catalog/bindings/document.lm2#L3815):**

  ```lm2
  document\binary\mpack\mpack_reader_init_error(input_reader input_error)
  ```

  **C implementation:** [mpack-reader.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-49)

  Source: [mpack-reader.h:188](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L188) · [mpack-reader.h:192](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_1d1b2b0177d3cd17).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_init_file`](../../docs/core_catalog/bindings/document.lm2#L3506)

  Deprecated.

  **Call shape [`mpack_reader_init_file`](../../docs/core_catalog/bindings/document.lm2#L3506):**

  ```lm2
  document\binary\mpack\mpack_reader_init_file(input_reader input_filename)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Renamed to mpack_reader_init_filename().

  </details>

  **Implementation in header:** [mpack-reader.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-217)

  Source: [mpack-reader.h:212](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L212) · [mpack-reader.h:217](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ddea6cdbba07c56b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_init_filename`](../../docs/core_catalog/bindings/document.lm2#L3513)

  Initializes an MPack reader that reads from a file.

  **Call shape [`mpack_reader_init_filename`](../../docs/core_catalog/bindings/document.lm2#L3513):**

  ```lm2
  document\binary\mpack\mpack_reader_init_filename(input_reader input_filename)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The file will be automatically opened and closed by the reader.

  </details>

  **C implementation:** [mpack-reader.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-172)

  Source: [mpack-reader.h:205](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L205) · [mpack-reader.h:210](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a09420e7a56f0e54).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_init_stdfile`](../../docs/core_catalog/bindings/document.lm2#L3931)

  Initializes an MPack reader that reads from a libc FILE. This can be used to read from stdin, or from a file opened separately.

  **Call shape [`mpack_reader_init_stdfile`](../../docs/core_catalog/bindings/document.lm2#L3931):**

  ```lm2
  document\binary\mpack\mpack_reader_init_stdfile(input_reader input_stdfile input_close_when_done)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: The reader is buffered. It will read data in advance of parsing it,
  and it may read more data than it parsed. See mpack_reader_remaining() to
  access the extra data.

  </details>

  **C implementation:** [mpack-reader.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-150)

  Source: [mpack-reader.h:221](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L221) · [mpack-reader.h:235](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_eb42b1da50ca6f79).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_remaining`](../../docs/core_catalog/bindings/document.lm2#L3571)

  Returns bytes left in the reader's buffer.

  **Result:** The number of bytes remaining in the buffer.

  **Call shape [`mpack_reader_remaining`](../../docs/core_catalog/bindings/document.lm2#L3571):**

  ```lm2
  document\binary\mpack\mpack_reader_remaining(input_reader input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If you are done reading MessagePack data but there is other interesting data
  following it, the reader may have buffered too much data. The number of bytes
  remaining in the buffer and a pointer to the position of those bytes can be
  queried here.

  If you know the length of the MPack chunk beforehand, it's better to instead
  have your fill function limit the data it reads so that the reader does not
  have extra data. In this case you can simply check that this returns zero.

  Returns 0 if the reader is in an error state.

  </details>

  **C implementation:** [mpack-reader.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-199)

  Source: [mpack-reader.h:423](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L423) · [mpack-reader.h:441](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L441)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2ecef6c77da38e70).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_set_error_handler`](../../docs/core_catalog/bindings/document.lm2#L3827)

  Sets the error function to call when an error is flagged on the reader.

  **Call shape [`mpack_reader_set_error_handler`](../../docs/core_catalog/bindings/document.lm2#L3827):**

  ```lm2
  document\binary\mpack\mpack_reader_set_error_handler(input_reader input_error_fn)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This should normally be used with mpack_reader_set_context() to register
  a custom pointer to pass to the error function.

  See the definition of mpack_reader_error_t for more information about
  what you can do from an error callback.

  see: mpack_reader_error_t

  </details>

  **Implementation in header:** [mpack-reader.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-359)

  Source: [mpack-reader.h:346](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L346) · [mpack-reader.h:359](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L359)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_87144ef21b8a653b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_set_fill`](../../docs/core_catalog/bindings/document.lm2#L3839)

  Sets the fill function to refill the data buffer when it runs out of data.

  **Call shape [`mpack_reader_set_fill`](../../docs/core_catalog/bindings/document.lm2#L3839):**

  ```lm2
  document\binary\mpack\mpack_reader_set_fill(input_reader input_fill)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If no fill function is used, truncated MessagePack data results in
  mpack_error_invalid (since the buffer is assumed to contain a
  complete MessagePack object.)

  If a fill function is used, truncated MessagePack data usually
  results in mpack_error_io (since the fill function fails to get
  the missing data.)

  This should normally be used with mpack_reader_set_context() to register
  a custom pointer to pass to the fill function.

  </details>

  **C implementation:** [mpack-reader.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-72)

  Source: [mpack-reader.h:309](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L309) · [mpack-reader.h:326](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L326)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_03394e2272c173ed).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_set_skip`](../../docs/core_catalog/bindings/document.lm2#L3851)

  Sets the skip function to discard bytes from the source stream.

  **Call shape [`mpack_reader_set_skip`](../../docs/core_catalog/bindings/document.lm2#L3851):**

  ```lm2
  document\binary\mpack\mpack_reader_set_skip(input_reader input_skip)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It's not necessary to implement this function. If the stream is not
  seekable, don't set a skip callback. The reader will fall back to
  using the fill function instead.

  This should normally be used with mpack_reader_set_context() to register
  a custom pointer to pass to the skip function.

  The skip function is ignored in size-optimized builds to reduce code
  size. Data will be skipped with the fill function when necessary.

  </details>

  **C implementation:** [mpack-reader.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-92)

  Source: [mpack-reader.h:328](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L328) · [mpack-reader.h:344](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L344)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_c2ba0969be333332).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_set_teardown`](../../docs/core_catalog/bindings/document.lm2#L3863)

  Sets the teardown function to call when the reader is destroyed.

  **Call shape [`mpack_reader_set_teardown`](../../docs/core_catalog/bindings/document.lm2#L3863):**

  ```lm2
  document\binary\mpack\mpack_reader_set_teardown(input_reader input_teardown)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This should normally be used with mpack_reader_set_context() to register
  a custom pointer to pass to the teardown function.

  </details>

  **Implementation in header:** [mpack-reader.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-372)

  Source: [mpack-reader.h:363](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L363) · [mpack-reader.h:372](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L372)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4809df38bfd0bd91).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_track_element`](../../docs/core_catalog/bindings/document.lm2#L6330)

  **Call shape [`mpack_reader_track_element`](../../docs/core_catalog/bindings/document.lm2#L6330):**

  ```lm2
  document\binary\mpack\mpack_reader_track_element(input_reader)
  ```

  **Implementation in header:** [mpack-reader.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-936)

  Source: [mpack-reader.h:936](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L936)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ba9f4684e5afe6a4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_track_peek_element`](../../docs/core_catalog/bindings/document.lm2#L6335)

  **Call shape [`mpack_reader_track_peek_element`](../../docs/core_catalog/bindings/document.lm2#L6335):**

  ```lm2
  document\binary\mpack\mpack_reader_track_peek_element(input_reader)
  ```

  **Implementation in header:** [mpack-reader.h:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-940)

  Source: [mpack-reader.h:940](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L940)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_61a9de2112d48bf1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\pb_decode`](../../docs/core_catalog/bindings/document.lm2#L7816)

  Decode a single protocol buffers message from input stream into a C structure. Returns true on success, false on any failure. The actual struct pointed to by dest must match the description in fields. Callback fields of the destination structure must be initialized by caller. All other fields will be initialized by this function.

  **Call shape [`pb_decode`](../../docs/core_catalog/bindings/document.lm2#L7816):**

  ```lm2
  document\binary\nanopb\pb_decode(input_stream input_fields input_dest_struct)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Example usage:
  MyMessage msg = {};
  uint8_t buffer[64];
  pb_istream_t stream;

  // ... read some data into buffer ...

  stream = pb_istream_from_buffer(buffer, count);
  pb_decode(&stream, MyMessage_fields, &msg);

  </details>

  **C implementation:** [pb_decode.c:1280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1280)

  Source: [pb_decode.h:81](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L81) · [pb_decode.h:97](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_eacca447bf380600).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_decode](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L97)

- [`document\binary\pb_decode_ex`](../../docs/core_catalog/bindings/document.lm2#L7833)

  Extended version of pb_decode, with several options to control the decoding process:

  **Call shape [`pb_decode_ex`](../../docs/core_catalog/bindings/document.lm2#L7833):**

  ```lm2
  document\binary\nanopb\pb_decode_ex(input_stream input_fields input_dest_struct input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  PB_DECODE_NOINIT:         Do not initialize the fields to default values.
  This is slightly faster if you do not need the default
  values and instead initialize the structure to 0 using
  e.g. memset(). This can also be used for merging two
  messages, i.e. combine already existing data with new
  values.

  PB_DECODE_DELIMITED:      Input message starts with the message size as varint.
  Corresponds to parseDelimitedFrom() in Google's
  protobuf API.

  PB_DECODE_NULLTERMINATED: Stop reading when field tag is read as 0. This allows
  reading null terminated messages.
  NOTE: Until nanopb-0.4.0, pb_decode() also allows
  null-termination. This behaviour is not supported in
  most other protobuf implementations, so PB_DECODE_DELIMITED
  is a better option for compatibility.

  Multiple flags can be combined with bitwise or (| operator)

  </details>

  **C implementation:** [pb_decode.c:1252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1252)

  Source: [pb_decode.h:99](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L99) · [pb_decode.h:125](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_fa118257211c9d67).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_decode_ex](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L125)

- [`document\binary\pb_decode_fixed32`](../../docs/core_catalog/bindings/document.lm2#L7792)

  Decode a fixed32, sfixed32 or float value. You need to pass a pointer to a 4-byte wide C variable.

  **Call shape [`pb_decode_fixed32`](../../docs/core_catalog/bindings/document.lm2#L7792):**

  ```lm2
  document\binary\nanopb\pb_decode_fixed32(input_stream input_dest)
  ```

  **C implementation:** [pb_decode.c:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1474)

  Source: [pb_decode.h:193](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L193) · [pb_decode.h:195](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_442a0972c3731f98).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_decode_fixed32](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L195)

- [`document\binary\pb_decode_fixed64`](../../docs/core_catalog/bindings/document.lm2#L7799)

  Decode a fixed64, sfixed64 or double value. You need to pass a pointer to a 8-byte wide C variable.

  **Call shape [`pb_decode_fixed64`](../../docs/core_catalog/bindings/document.lm2#L7799):**

  ```lm2
  document\binary\nanopb\pb_decode_fixed64(input_stream input_dest)
  ```

  **C implementation:** [pb_decode.c:1497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1497)

  Source: [pb_decode.h:198](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L198) · [pb_decode.h:200](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L200)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_840a79ecd2f52735).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_decode_fixed64](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L200)

- [`document\binary\pb_read`](../../docs/core_catalog/bindings/document.lm2#L7888)

  Function to read from a pb_istream_t. You can use this if you need to read some custom header data, or to read data in field callbacks.

  **Call shape [`pb_read`](../../docs/core_catalog/bindings/document.lm2#L7888):**

  ```lm2
  document\binary\nanopb\pb_read(input_stream input_buf input_count)
  ```

  **C implementation:** [pb_decode.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-82)

  Source: [pb_decode.h:153](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L153) · [pb_decode.h:156](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_82670cb00e26698b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_read](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L156)

- [`document\binary\pb_release`](../../docs/core_catalog/bindings/document.lm2#L7683)

  Release any allocated pointer fields. If you use dynamic allocation, you should call this for any successfully decoded message when you are done with it. If pb_decode() returns with an error, the message is already released.

  **Call shape [`pb_release`](../../docs/core_catalog/bindings/document.lm2#L7683):**

  ```lm2
  document\binary\nanopb\pb_release(input_fields input_dest_struct)
  ```

  **C implementation — source variants:** [pb_decode.c:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1424) · [pb_decode.c:1440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1440)

  Source: [pb_decode.h:133](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L133) · [pb_decode.h:137](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L137)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_e214601120be9049).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_release](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L137)

- [`document\binary\pb_skip_field`](../../docs/core_catalog/bindings/document.lm2#L7779)

  Skip the field payload data, given the wire type.

  **Call shape [`pb_skip_field`](../../docs/core_catalog/bindings/document.lm2#L7779):**

  ```lm2
  document\binary\nanopb\pb_skip_field(input_stream input_wire_type)
  ```

  <a id="worked-capi_ce05218773a74065"></a>
  **LMX example · `pb_skip_field`**

  Record the answer from `pb_skip_field` and count true results.

  ```lm2
  int: matches 0
  native_bool: flag document\binary\nanopb\pb_skip_field(stream wire_type)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [pb_decode.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-311)

  Source: [pb_decode.h:167](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L167) · [pb_decode.h:168](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_ce05218773a74065).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [Repository: nanopb: pb_skip_field](https://github.com/nanopb/nanopb/blob/93550bb52a6216a7396d0a168a42b3a88223d811/pb_decode.h#L168)

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
