# Decoding and reading — 2

Decoding and reading — the MPack and Nanopb libraries.

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lm2) · [Example](../../docs/core_catalog/bindings/help/archives_mpack.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L2753) | MessagePack readers, writers, tags and trees. |
| Nanopb | [Help](../../docs/core_catalog/bindings/archives_nanopb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/archives_nanopb.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L7805) | Small Protocol Buffers encoder/decoder using generated message descriptors and bounded streams. |

<a id="purpose-read"></a>
## Decoding and reading

Decoding advances through input bytes and checks the expected type. MPack expect variants can also check bounds or an exact value; QCBOR can enter a container and select a map field by label.

### Containers and map fields

| Arguments | Meaning and use |
| --- | --- |
| `reader`, `stream` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `max_count`, `count`, `min_count` | Value/element-count bounds, allowed numeric conversions and requirements for a CBOR semantic tag. |
| `substream` | Nanopb takes a field descriptor and destination object; substream bounds a nested field, and wire_type selects its decoding. Callbacks supply bytes and report errors. |

- [`document\binary\mpack_expect_map`](../../docs/core_catalog/bindings/document.lm2#L6631)

  Reads the start of a map, returning its element count.

  **Call shape [`mpack_expect_map`](../../docs/core_catalog/bindings/document.lm2#L6631):**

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

  Source: [mpack-expect.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-367) · [mpack-expect.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-631) · [LMX adapter: document.lm2:6613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6613)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2695176d71d17b37).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:653 (mpack: mpack_expect_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-653) · [LMX adapter: document.lm2:6613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6613)

- [`document\binary\mpack_expect_map_match`](../../docs/core_catalog/bindings/document.lm2#L4635)

  Reads the start of a map of the exact size given.

  **Call shape [`mpack_expect_map_match`](../../docs/core_catalog/bindings/document.lm2#L4635):**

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

  Source: [mpack-expect.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-695) · [LMX adapter: document.lm2:4614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4614) · [mpack-expect.h:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-709) · [LMX adapter: document.lm2:4614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4614)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ebcda0a4de06fc59).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:709 (mpack: mpack_expect_map_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-709) · [LMX adapter: document.lm2:4614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4614)

- [`document\binary\mpack_expect_map_max`](../../docs/core_catalog/bindings/document.lm2#L4662)

  Reads the start of a map with a number of elements at most `max_count`, returning its element count.

  **Call shape [`mpack_expect_map_max`](../../docs/core_catalog/bindings/document.lm2#L4662):**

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

  **Implementation in header:** [mpack-expect.h:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-691) · [LMX adapter: document.lm2:4647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4647)

  Source: [mpack-expect.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-674) · [LMX adapter: document.lm2:4647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4647) · [mpack-expect.h:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-691) · [LMX adapter: document.lm2:4647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4647)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a9c8835183203dd0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:691 (mpack: mpack_expect_map_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-691) · [LMX adapter: document.lm2:4647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4647)

- [`document\binary\mpack_expect_map_max_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4725)

  Reads a nil node or the start of a map with a number of elements at most max_count, returning whether a map was read and placing its number of key/value pairs in count.

  **Result:** `true` if a map was read successfully; `false` if nil was read
  or an error occurred.

  **Call shape [`mpack_expect_map_max_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4725):**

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

  Source: [mpack-expect.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-738) · [LMX adapter: document.lm2:4701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4701) · [mpack-expect.h:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-756) · [LMX adapter: document.lm2:4701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4701)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_83f1122d9b0e9f9f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:756 (mpack: mpack_expect_map_max_or_nil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-756) · [LMX adapter: document.lm2:4701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4701)

- [`document\binary\mpack_expect_map_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4390)

  Reads a nil node or the start of a map, returning whether a map was read and placing its number of key/value pairs in count.

  **Result:** `true` if a map was read successfully; `false` if nil was read
  or an error occurred.

  **Call shape [`mpack_expect_map_or_nil`](../../docs/core_catalog/bindings/document.lm2#L4390):**

  ```lm2
  document\binary\mpack\mpack_expect_map_or_nil(input_reader input_count)
  ```

  <a id="worked-capi_e6daeed1dae0a129"></a>
  **LMX example · `mpack_expect_map_or_nil`**

  Record the answer from `mpack_expect_map_or_nil` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := document\binary\mpack\mpack_expect_map_or_nil(reader count)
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

  Source: [mpack-expect.h:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-711) · [LMX adapter: document.lm2:4369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4369) · [mpack-expect.h:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-736) · [LMX adapter: document.lm2:4369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4369)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e6daeed1dae0a129).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:736 (mpack: mpack_expect_map_or_nil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-736) · [LMX adapter: document.lm2:4369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4369)

- [`document\binary\mpack_expect_map_range`](../../docs/core_catalog/bindings/document.lm2#L4748)

  Reads the start of a map with a number of elements in the given range, returning its element count.

  **Call shape [`mpack_expect_map_range`](../../docs/core_catalog/bindings/document.lm2#L4748):**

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

  Source: [mpack-expect.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-655) · [LMX adapter: document.lm2:4730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4730) · [mpack-expect.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-672) · [LMX adapter: document.lm2:4730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4730)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fe34f26774ae497e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:672 (mpack: mpack_expect_map_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-672) · [LMX adapter: document.lm2:4730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4730)

- [`document\binary\pb_close_string_substream`](../../docs/core_catalog/bindings/document.lm2#L8441)

  **Call shape [`pb_close_string_substream`](../../docs/core_catalog/bindings/document.lm2#L8441):**

  ```lm2
  document\binary\nanopb\pb_close_string_substream(input_stream input_substream)
  ```

  **C implementation:** [pb_decode.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-386)

  Source: [pb_decode.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-210) · [LMX adapter: document.lm2:8432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8432)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_1695c2b640333caa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:210 (nanopb: pb_close_string_substream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-210) · [LMX adapter: document.lm2:8432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8432)

### Numbers and booleans

| Arguments | Meaning and use |
| --- | --- |
| `reader`, `stream` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `value` | Storage for a decoded item or typed result. QCBOR fills it on a successful read and records errors in its context. |
| `max_value`, `min_value`, `count` | Value/element-count bounds, allowed numeric conversions and requirements for a CBOR semantic tag. |
| `dest`, `data`, `buffer`, `size`, `data_size`, `buffer_size` | Storage for decoded bytes and its capacity. Byte/string operations count bytes; array/map count describes elements or pairs as defined by the format. |

- [`document\binary\mpack_expect_int`](../../docs/core_catalog/bindings/document.lm2#L6470)

  Reads a signed int.

  **Call shape [`mpack_expect_int`](../../docs/core_catalog/bindings/document.lm2#L6470):**

  ```lm2
  document\binary\mpack\mpack_expect_int(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a signed int.

  Returns zero if an error occurs.

  </details>

  **Implementation in header:** [mpack-expect.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-528) · [LMX adapter: document.lm2:6464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6464)

  Source: [mpack-expect.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-520) · [LMX adapter: document.lm2:6464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6464) · [mpack-expect.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-528) · [LMX adapter: document.lm2:6464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6464)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f2bf8284f9403728).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:528 (mpack: mpack_expect_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-528) · [LMX adapter: document.lm2:6464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6464)

- [`document\binary\mpack_expect_int_match`](../../docs/core_catalog/bindings/document.lm2#L3911)

  Reads a signed integer, ensuring that it exactly matches the given value.

  **Call shape [`mpack_expect_int_match`](../../docs/core_catalog/bindings/document.lm2#L3911):**

  ```lm2
  document\binary\mpack\mpack_expect_int_match(input_reader input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type is raised if the value is not representable as a signed
  integer or if it does not exactly match the given value.

  </details>

  **C implementation:** [mpack-expect.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-314)

  Source: [mpack-expect.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-558) · [LMX adapter: document.lm2:3904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3904) · [mpack-expect.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-564) · [LMX adapter: document.lm2:3904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3904)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a081dd9a25a06bbd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:564 (mpack: mpack_expect_int_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-564) · [LMX adapter: document.lm2:3904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3904)

- [`document\binary\mpack_expect_int_max`](../../docs/core_catalog/bindings/document.lm2#L3831)

  Reads an int, ensuring that it is at least zero and at most `max_value.`

  **Call shape [`mpack_expect_int_max`](../../docs/core_catalog/bindings/document.lm2#L3831):**

  ```lm2
  document\binary\mpack\mpack_expect_int_max(input_reader input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a signed int.

  Returns 0 if an error occurs.

  </details>

  **Implementation in header:** [mpack-expect.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-456) · [LMX adapter: document.lm2:3823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3823)

  Source: [mpack-expect.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-448) · [LMX adapter: document.lm2:3823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3823) · [mpack-expect.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-456) · [LMX adapter: document.lm2:3823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3823)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_25ec711bdab9964b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:456 (mpack: mpack_expect_int_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-456) · [LMX adapter: document.lm2:3823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3823)

- [`document\binary\mpack_expect_int_range`](../../docs/core_catalog/bindings/document.lm2#L3969)

  Reads a signed integer, ensuring that it falls within the given range.

  **Call shape [`mpack_expect_int_range`](../../docs/core_catalog/bindings/document.lm2#L3969):**

  ```lm2
  document\binary\mpack\mpack_expect_int_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a signed int.

  Returns min_value if an error occurs.

  </details>

  **Implementation in header:** [mpack-expect.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-388) · [LMX adapter: document.lm2:3959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3959)

  Source: [mpack-expect.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-380) · [LMX adapter: document.lm2:3959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3959) · [mpack-expect.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-388) · [LMX adapter: document.lm2:3959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3959)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_00ca852fbe767f76).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:388 (mpack: mpack_expect_int_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-388) · [LMX adapter: document.lm2:3959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3959)

- [`document\binary\mpack_expect_key_uint`](../../docs/core_catalog/bindings/document.lm2#L4090)

  Expects an unsigned integer map key between 0 and count-1, marking it as found in the given bool array and returning it.

  **Call shape [`mpack_expect_key_uint`](../../docs/core_catalog/bindings/document.lm2#L4090):**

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

  Source: [mpack-expect.h:1418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1418) · [LMX adapter: document.lm2:4079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4079) · [mpack-expect.h:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1443) · [LMX adapter: document.lm2:4079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4079)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ffe428eb0d09b6d3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1443 (mpack: mpack_expect_key_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1443) · [LMX adapter: document.lm2:4079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4079)

- [`document\binary\mpack_expect_raw_double`](../../docs/core_catalog/bindings/document.lm2#L6659)

  Reads a double as a raw uint64_t. The underlying value must be a double, not a float or an integer.

  **Call shape [`mpack_expect_raw_double`](../../docs/core_catalog/bindings/document.lm2#L6659):**

  ```lm2
  document\binary\mpack\mpack_expect_raw_double(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type if the underlying value is not a double.

  </details>

  **C implementation:** [mpack-expect.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-250)

  Source: [mpack-expect.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-206) · [LMX adapter: document.lm2:6653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6653) · [mpack-expect.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-212) · [LMX adapter: document.lm2:6653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6653)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2d6645d0c452875a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:212 (mpack: mpack_expect_raw_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-212) · [LMX adapter: document.lm2:6653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6653)

- [`document\binary\mpack_expect_raw_float`](../../docs/core_catalog/bindings/document.lm2#L6637)

  Reads a float as a raw uint32_t. The underlying value must be a float, not a double or an integer.

  **Call shape [`mpack_expect_raw_float`](../../docs/core_catalog/bindings/document.lm2#L6637):**

  ```lm2
  document\binary\mpack\mpack_expect_raw_float(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_error_type if the underlying value is not a float.

  </details>

  **C implementation:** [mpack-expect.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-240)

  Source: [mpack-expect.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-196) · [LMX adapter: document.lm2:6613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6613) · [mpack-expect.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-202) · [LMX adapter: document.lm2:6613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6613)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a4c9af48cacde3dd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:202 (mpack: mpack_expect_raw_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-202) · [LMX adapter: document.lm2:6613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6613)

- [`document\binary\mpack_expect_u16`](../../docs/core_catalog/bindings/document.lm2#L6609)

  Reads a 16-bit unsigned integer.

  **Call shape [`mpack_expect_u16`](../../docs/core_catalog/bindings/document.lm2#L6609):**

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

  Source: [mpack-expect.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-79) · [LMX adapter: document.lm2:6603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6603) · [mpack-expect.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-87) · [LMX adapter: document.lm2:6603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6603)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_09bab1f53ec43ac3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:87 (mpack: mpack_expect_u16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-87) · [LMX adapter: document.lm2:6603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6603)

- [`document\binary\mpack_expect_u16_max`](../../docs/core_catalog/bindings/document.lm2#L4594)

  Reads a 16-bit unsigned integer, ensuring that it is at most `max_value.`

  **Call shape [`mpack_expect_u16_max`](../../docs/core_catalog/bindings/document.lm2#L4594):**

  ```lm2
  document\binary\mpack\mpack_expect_u16_max(input_reader input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a 16-bit unsigned int.

  Returns 0 if an error occurs.

  </details>

  **Implementation in header:** [mpack-expect.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-300) · [LMX adapter: document.lm2:4586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4586)

  Source: [mpack-expect.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-292) · [LMX adapter: document.lm2:4586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4586) · [mpack-expect.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-300) · [LMX adapter: document.lm2:4586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4586)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_47fd46011a639476).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:300 (mpack: mpack_expect_u16_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-300) · [LMX adapter: document.lm2:4586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4586)

- [`document\binary\mpack_expect_u16_range`](../../docs/core_catalog/bindings/document.lm2#L4609)

  Reads a 16-bit unsigned integer, ensuring that it falls within the given range.

  **Call shape [`mpack_expect_u16_range`](../../docs/core_catalog/bindings/document.lm2#L4609):**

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

  Source: [mpack-expect.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-234) · [LMX adapter: document.lm2:4599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4599) · [mpack-expect.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-242) · [LMX adapter: document.lm2:4599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4599)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4bac13dc6229960b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:242 (mpack: mpack_expect_u16_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-242) · [LMX adapter: document.lm2:4599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4599)

- [`document\binary\mpack_expect_u32`](../../docs/core_catalog/bindings/document.lm2#L6649)

  Reads a 32-bit unsigned integer.

  **Call shape [`mpack_expect_u32`](../../docs/core_catalog/bindings/document.lm2#L6649):**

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

  Source: [mpack-expect.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-89) · [LMX adapter: document.lm2:6613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6613) · [mpack-expect.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-97) · [LMX adapter: document.lm2:6613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6613)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_75d3b006576e23e5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:97 (mpack: mpack_expect_u32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-97) · [LMX adapter: document.lm2:6613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6613)

- [`document\binary\mpack_expect_u32_max`](../../docs/core_catalog/bindings/document.lm2#L4674)

  Reads a 32-bit unsigned integer, ensuring that it is at most `max_value.`

  **Call shape [`mpack_expect_u32_max`](../../docs/core_catalog/bindings/document.lm2#L4674):**

  ```lm2
  document\binary\mpack\mpack_expect_u32_max(input_reader input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a 32-bit unsigned int.

  Returns 0 if an error occurs.

  </details>

  **Implementation in header:** [mpack-expect.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-312) · [LMX adapter: document.lm2:4666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4666)

  Source: [mpack-expect.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-304) · [LMX adapter: document.lm2:4666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4666) · [mpack-expect.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-312) · [LMX adapter: document.lm2:4666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4666)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_84737ce81f332b69).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:312 (mpack: mpack_expect_u32_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-312) · [LMX adapter: document.lm2:4666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4666)

- [`document\binary\mpack_expect_u32_range`](../../docs/core_catalog/bindings/document.lm2#L4762)

  Reads a 32-bit unsigned integer, ensuring that it falls within the given range.

  **Call shape [`mpack_expect_u32_range`](../../docs/core_catalog/bindings/document.lm2#L4762):**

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

  Source: [mpack-expect.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-244) · [LMX adapter: document.lm2:4752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4752) · [mpack-expect.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-252) · [LMX adapter: document.lm2:4752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4752)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f72275830625a29c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:252 (mpack: mpack_expect_u32_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-252) · [LMX adapter: document.lm2:4752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4752)

- [`document\binary\mpack_expect_u64`](../../docs/core_catalog/bindings/document.lm2#L6665)

  Reads a 64-bit unsigned integer.

  **Call shape [`mpack_expect_u64`](../../docs/core_catalog/bindings/document.lm2#L6665):**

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

  Source: [mpack-expect.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-99) · [LMX adapter: document.lm2:6653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6653) · [mpack-expect.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-107) · [LMX adapter: document.lm2:6653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6653)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a84ea7f7ebec7c62).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:107 (mpack: mpack_expect_u64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-107) · [LMX adapter: document.lm2:6653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6653)

- [`document\binary\mpack_expect_u64_max`](../../docs/core_catalog/bindings/document.lm2#L4775)

  Reads a 64-bit unsigned integer, ensuring that it is at most `max_value.`

  **Call shape [`mpack_expect_u64_max`](../../docs/core_catalog/bindings/document.lm2#L4775):**

  ```lm2
  document\binary\mpack\mpack_expect_u64_max(input_reader input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in a 64-bit unsigned int.

  Returns 0 if an error occurs.

  </details>

  **Implementation in header:** [mpack-expect.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-324) · [LMX adapter: document.lm2:4767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4767)

  Source: [mpack-expect.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-316) · [LMX adapter: document.lm2:4767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4767) · [mpack-expect.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-324) · [LMX adapter: document.lm2:4767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4767)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b750c55b3350c29e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:324 (mpack: mpack_expect_u64_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-324) · [LMX adapter: document.lm2:4767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4767)

- [`document\binary\mpack_expect_u64_range`](../../docs/core_catalog/bindings/document.lm2#L4801)

  Reads a 64-bit unsigned integer, ensuring that it falls within the given range.

  **Call shape [`mpack_expect_u64_range`](../../docs/core_catalog/bindings/document.lm2#L4801):**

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

  Source: [mpack-expect.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-254) · [LMX adapter: document.lm2:4791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4791) · [mpack-expect.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-262) · [LMX adapter: document.lm2:4791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4791)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f7491fc550158fc5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:262 (mpack: mpack_expect_u64_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-262) · [LMX adapter: document.lm2:4791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4791)

- [`document\binary\mpack_expect_u8`](../../docs/core_catalog/bindings/document.lm2#L6675)

  Reads an 8-bit unsigned integer.

  **Call shape [`mpack_expect_u8`](../../docs/core_catalog/bindings/document.lm2#L6675):**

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

  Source: [mpack-expect.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-74) · [mpack-expect.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-69) · [LMX adapter: document.lm2:6669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6669)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d570d5884efe3c5d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:77 (mpack: mpack_expect_u8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-77) · [LMX adapter: document.lm2:6669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6669)

- [`document\binary\mpack_expect_u8_max`](../../docs/core_catalog/bindings/document.lm2#L4814)

  Reads an 8-bit unsigned integer, ensuring that it is at most `max_value.`

  **Call shape [`mpack_expect_u8_max`](../../docs/core_catalog/bindings/document.lm2#L4814):**

  ```lm2
  document\binary\mpack\mpack_expect_u8_max(input_reader input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in an 8-bit unsigned int.

  Returns 0 if an error occurs.

  </details>

  **Implementation in header:** [mpack-expect.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-288) · [LMX adapter: document.lm2:4806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4806)

  Source: [mpack-expect.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-280) · [LMX adapter: document.lm2:4806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4806) · [mpack-expect.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-288) · [LMX adapter: document.lm2:4806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4806)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_6403a3d0fc9843b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:288 (mpack: mpack_expect_u8_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-288) · [LMX adapter: document.lm2:4806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4806)

- [`document\binary\mpack_expect_u8_range`](../../docs/core_catalog/bindings/document.lm2#L4829)

  Reads an 8-bit unsigned integer, ensuring that it falls within the given range.

  **Call shape [`mpack_expect_u8_range`](../../docs/core_catalog/bindings/document.lm2#L4829):**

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

  Source: [mpack-expect.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-224) · [LMX adapter: document.lm2:4819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4819) · [mpack-expect.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-232) · [LMX adapter: document.lm2:4819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4819)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9054a6c98d5921b6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:232 (mpack: mpack_expect_u8_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-232) · [LMX adapter: document.lm2:4819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4819)

- [`document\binary\mpack_expect_uint`](../../docs/core_catalog/bindings/document.lm2#L6599)

  Reads an unsigned int.

  **Call shape [`mpack_expect_uint`](../../docs/core_catalog/bindings/document.lm2#L6599):**

  ```lm2
  document\binary\mpack\mpack_expect_uint(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in an unsigned int.

  Returns zero if an error occurs.

  </details>

  **Implementation in header:** [mpack-expect.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-509) · [LMX adapter: document.lm2:6593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6593)

  Source: [mpack-expect.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-501) · [LMX adapter: document.lm2:6593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6593) · [mpack-expect.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-509) · [LMX adapter: document.lm2:6593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6593)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fc299a26c547ba2b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:509 (mpack: mpack_expect_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-509) · [LMX adapter: document.lm2:6593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6593)

- [`document\binary\mpack_expect_uint_match`](../../docs/core_catalog/bindings/document.lm2#L4786)

  Reads an unsigned integer, ensuring that it exactly matches the given value.

  **Call shape [`mpack_expect_uint_match`](../../docs/core_catalog/bindings/document.lm2#L4786):**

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

  Source: [mpack-expect.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-307) · [mpack-expect.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-550) · [LMX adapter: document.lm2:4779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4779)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_628b53b4d678f805).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:556 (mpack: mpack_expect_uint_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-556) · [LMX adapter: document.lm2:4779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4779)

- [`document\binary\mpack_expect_uint_max`](../../docs/core_catalog/bindings/document.lm2#L4581)

  Reads an unsigned integer, ensuring that it is at most `max_value.`

  **Call shape [`mpack_expect_uint_max`](../../docs/core_catalog/bindings/document.lm2#L4581):**

  ```lm2
  document\binary\mpack\mpack_expect_uint_max(input_reader input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in an unsigned int.

  Returns 0 if an error occurs.

  </details>

  **Implementation in header:** [mpack-expect.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-336) · [LMX adapter: document.lm2:4573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4573)

  Source: [mpack-expect.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-328) · [LMX adapter: document.lm2:4573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4573) · [mpack-expect.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-336) · [LMX adapter: document.lm2:4573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4573)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_02a4967853584783).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:336 (mpack: mpack_expect_uint_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-336) · [LMX adapter: document.lm2:4573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4573)

- [`document\binary\mpack_expect_uint_range`](../../docs/core_catalog/bindings/document.lm2#L4844)

  Reads an unsigned integer, ensuring that it falls within the given range.

  **Call shape [`mpack_expect_uint_range`](../../docs/core_catalog/bindings/document.lm2#L4844):**

  ```lm2
  document\binary\mpack\mpack_expect_uint_range(input_reader input_min_value input_max_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The underlying type may be an integer type of any size and signedness,
  as long as the value can be represented in an unsigned int.

  Returns min_value if an error occurs.

  </details>

  **Implementation in header:** [mpack-expect.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-272) · [LMX adapter: document.lm2:4834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4834)

  Source: [mpack-expect.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-264) · [LMX adapter: document.lm2:4834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4834) · [mpack-expect.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-272) · [LMX adapter: document.lm2:4834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4834)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9304db0c9d430523).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:272 (mpack: mpack_expect_uint_range)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-272) · [LMX adapter: document.lm2:4834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4834)

- [`document\binary\mpack_load_double`](../../docs/core_catalog/bindings/document.lm2#L2787)

  **Call shape [`mpack_load_double`](../../docs/core_catalog/bindings/document.lm2#L2787):**

  ```lm2
  document\binary\mpack\mpack_load_double(input_p)
  ```

  **Implementation in header:** [mpack-common.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-961) · [LMX adapter: document.lm2:2782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2782)

  Source: [mpack-common.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-961) · [LMX adapter: document.lm2:2782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2782)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ac084f2e86f8c33d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:961 (mpack: mpack_load_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-961) · [LMX adapter: document.lm2:2782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2782)

- [`document\binary\mpack_load_float`](../../docs/core_catalog/bindings/document.lm2#L2796)

  **Call shape [`mpack_load_float`](../../docs/core_catalog/bindings/document.lm2#L2796):**

  ```lm2
  document\binary\mpack\mpack_load_float(input_p)
  ```

  **Implementation in header:** [mpack-common.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-948) · [LMX adapter: document.lm2:2791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2791)

  Source: [mpack-common.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-948) · [LMX adapter: document.lm2:2791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2791)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d6ad5b8b18ae7ae7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:948 (mpack: mpack_load_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-948) · [LMX adapter: document.lm2:2791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2791)

- [`document\binary\mpack_load_u16`](../../docs/core_catalog/bindings/document.lm2#L2841)

  **Call shape [`mpack_load_u16`](../../docs/core_catalog/bindings/document.lm2#L2841):**

  ```lm2
  document\binary\mpack\mpack_load_u16(input_p)
  ```

  **Implementation in header:** [mpack-common.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-851) · [LMX adapter: document.lm2:2836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2836)

  Source: [mpack-common.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-851) · [LMX adapter: document.lm2:2836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2836)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ee5b3617036a9f8a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:851 (mpack: mpack_load_u16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-851) · [LMX adapter: document.lm2:2836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2836)

- [`document\binary\mpack_load_u32`](../../docs/core_catalog/bindings/document.lm2#L2850)

  **Call shape [`mpack_load_u32`](../../docs/core_catalog/bindings/document.lm2#L2850):**

  ```lm2
  document\binary\mpack\mpack_load_u32(input_p)
  ```

  **Implementation in header:** [mpack-common.h:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-862) · [LMX adapter: document.lm2:2845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2845)

  Source: [mpack-common.h:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-862) · [LMX adapter: document.lm2:2845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2845)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fabc9d138d370636).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:862 (mpack: mpack_load_u32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-862) · [LMX adapter: document.lm2:2845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2845)

- [`document\binary\mpack_load_u64`](../../docs/core_catalog/bindings/document.lm2#L2859)

  **Call shape [`mpack_load_u64`](../../docs/core_catalog/bindings/document.lm2#L2859):**

  ```lm2
  document\binary\mpack\mpack_load_u64(input_p)
  ```

  **Implementation in header:** [mpack-common.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-875) · [LMX adapter: document.lm2:2854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2854)

  Source: [mpack-common.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-875) · [LMX adapter: document.lm2:2854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2854)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ea2de03725d4048e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:875 (mpack: mpack_load_u64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-875) · [LMX adapter: document.lm2:2854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2854)

- [`document\binary\mpack_load_u8`](../../docs/core_catalog/bindings/document.lm2#L2870)

  Helpers to perform unaligned network-endian loads and stores at arbitrary addresses. Byte-swapping builtins are used if they are available and if they improve performance.

  **Call shape [`mpack_load_u8`](../../docs/core_catalog/bindings/document.lm2#L2870):**

  ```lm2
  document\binary\mpack\mpack_load_u8(input_p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  These will remain available in the public API so feel free to
  use them for other purposes, but they are undocumented.

  </details>

  **Implementation in header:** [mpack-common.h:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-847) · [LMX adapter: document.lm2:2863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2863)

  Source: [mpack-common.h:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-838) · [LMX adapter: document.lm2:2863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2863) · [mpack-common.h:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-847) · [LMX adapter: document.lm2:2863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2863)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_64e6d84257f9a2fe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:847 (mpack: mpack_load_u8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-847) · [LMX adapter: document.lm2:2863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2863)

- [`document\binary\mpack_print`](../../docs/core_catalog/bindings/document.lm2#L2966)

  Deprecated.

  **Call shape [`mpack_print`](../../docs/core_catalog/bindings/document.lm2#L2966):**

  ```lm2
  document\binary\mpack\mpack_print(input_data input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Renamed to mpack_print_data_to_stdout().

  </details>

  **Implementation in header:** [mpack-reader.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-879) · [LMX adapter: document.lm2:2959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2959)

  Source: [mpack-reader.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-874) · [LMX adapter: document.lm2:2959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2959) · [mpack-reader.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-879) · [LMX adapter: document.lm2:2959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2959)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_5adc8578eaba33c6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_print_data_to_buffer`](../../docs/core_catalog/bindings/document.lm2#L3047)

  Converts a blob of MessagePack to a pseudo-JSON string for debugging purposes, placing the result in the given buffer with a null-terminator.

  **Call shape [`mpack_print_data_to_buffer`](../../docs/core_catalog/bindings/document.lm2#L3047):**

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

  Source: [mpack-reader.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-830) · [LMX adapter: document.lm2:3035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3035) · [mpack-reader.h:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-840) · [LMX adapter: document.lm2:3035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3035)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0dfc6ec159c6765e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_print_data_to_callback`](../../docs/core_catalog/bindings/document.lm2#L3016)

  Converts a node to pseudo-JSON for debugging purposes, calling the given callback as many times as is necessary to output the character data.

  **Call shape [`mpack_print_data_to_callback`](../../docs/core_catalog/bindings/document.lm2#L3016):**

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

  Source: [mpack-reader.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-842) · [LMX adapter: document.lm2:3004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3004) · [mpack-reader.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-851) · [LMX adapter: document.lm2:3004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3004)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e4ff647658d9177c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_print_data_to_file`](../../docs/core_catalog/bindings/document.lm2#L3030)

  Converts a blob of MessagePack to pseudo-JSON for debugging purposes and pretty-prints it to the given file.

  **Call shape [`mpack_print_data_to_file`](../../docs/core_catalog/bindings/document.lm2#L3030):**

  ```lm2
  document\binary\mpack\mpack_print_data_to_file(input_data input_len input_file)
  ```

  **C implementation:** [mpack-reader.c:1252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-1252)

  Source: [mpack-reader.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-853) · [LMX adapter: document.lm2:3021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3021) · [mpack-reader.h:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-857) · [LMX adapter: document.lm2:3021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3021)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ec8e994b6b825516).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_print_data_to_stdout`](../../docs/core_catalog/bindings/document.lm2#L2973)

  Converts a blob of MessagePack to pseudo-JSON for debugging purposes and pretty-prints it to stdout.

  **Call shape [`mpack_print_data_to_stdout`](../../docs/core_catalog/bindings/document.lm2#L2973):**

  ```lm2
  document\binary\mpack\mpack_print_data_to_stdout(input_data input_len)
  ```

  **Implementation in header:** [mpack-reader.h:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-863) · [LMX adapter: document.lm2:2959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2959)

  Source: [mpack-reader.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-859) · [LMX adapter: document.lm2:2959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2959) · [mpack-reader.h:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-863) · [LMX adapter: document.lm2:2959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2959)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_1f760cb728faa6ab).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_print_stdfile_to_callback`](../../docs/core_catalog/bindings/document.lm2#L3481)

  Converts the MessagePack contained in the given `FILE*` to pseudo-JSON for debugging purposes, calling the given callback as many times as is necessary to output the character data.

  **Call shape [`mpack_print_stdfile_to_callback`](../../docs/core_catalog/bindings/document.lm2#L3481):**

  ```lm2
  document\binary\mpack\mpack_print_stdfile_to_callback(input_file input_callback input_context)
  ```

  **C implementation:** [mpack-reader.c:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-1269)

  Source: [mpack-reader.h:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-867) · [LMX adapter: document.lm2:3471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3471) · [mpack-reader.h:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-872) · [LMX adapter: document.lm2:3471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3471)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_de464fa28dbcde42).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\pb_decode_bool`](../../docs/core_catalog/bindings/document.lm2#L8051)

  Decode a bool value in varint format.

  **Call shape [`pb_decode_bool`](../../docs/core_catalog/bindings/document.lm2#L8051):**

  ```lm2
  document\binary\nanopb\pb_decode_bool(input_stream input_dest)
  ```

  <a id="worked-capi_d09f8c7bad46bb3c"></a>
  **LMX example · `pb_decode_bool`**

  Record the answer from `pb_decode_bool` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := document\binary\nanopb\pb_decode_bool(stream dest)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  Field decoders

  </details>

  **C implementation:** [pb_decode.c:1450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1450)

  Source: [pb_decode.c:1448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1448) · [pb_decode.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-182) · [LMX adapter: document.lm2:8042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8042)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_d09f8c7bad46bb3c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:183 (nanopb: pb_decode_bool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-183) · [LMX adapter: document.lm2:8042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8042)

- [`document\binary\pb_decode_double_as_float`](../../docs/core_catalog/bindings/document.lm2#L8023)

  Decode a double value into float variable.

  **Call shape [`pb_decode_double_as_float`](../../docs/core_catalog/bindings/document.lm2#L8023):**

  ```lm2
  document\binary\nanopb\pb_decode_double_as_float(input_stream input_dest)
  ```

  **C implementation:** [pb_decode.c:1767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1767)

  Source: [pb_decode.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-204) · [LMX adapter: document.lm2:8014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8014) · [pb_decode.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-205) · [LMX adapter: document.lm2:8014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8014)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_ec49aebf299e2229).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:205 (nanopb: pb_decode_double_as_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-205) · [LMX adapter: document.lm2:8014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8014)

- [`document\binary\pb_decode_svarint`](../../docs/core_catalog/bindings/document.lm2#L8037)

  Decode an integer in the zig-zagged svarint format. This works for sint32 and sint64.

  **Call shape [`pb_decode_svarint`](../../docs/core_catalog/bindings/document.lm2#L8037):**

  ```lm2
  document\binary\nanopb\pb_decode_svarint(input_stream input_dest)
  ```

  **C implementation:** [pb_decode.c:1460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1460)

  Source: [pb_decode.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-185) · [LMX adapter: document.lm2:8028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8028) · [pb_decode.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-188) · [LMX adapter: document.lm2:8028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8028)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_d9aadb871499d889).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:188 (nanopb: pb_decode_svarint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-188) · [LMX adapter: document.lm2:8028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8028)

- [`document\binary\pb_decode_varint`](../../docs/core_catalog/bindings/document.lm2#L8129)

  Decode an integer in the varint format. This works for enum, int32, int64, uint32 and uint64 field types.

  **Call shape [`pb_decode_varint`](../../docs/core_catalog/bindings/document.lm2#L8129):**

  ```lm2
  document\binary\nanopb\pb_decode_varint(input_stream input_dest)
  ```

  **C implementation:** [pb_decode.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-246)

  Source: [pb_decode.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-170) · [LMX adapter: document.lm2:8120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8120) · [pb_decode.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-173) · [LMX adapter: document.lm2:8120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8120)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_d4b0434a59cbbe38).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:173 (nanopb: pb_decode_varint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-173) · [LMX adapter: document.lm2:8120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8120)

- [`document\binary\pb_decode_varint32`](../../docs/core_catalog/bindings/document.lm2#L8115)

  Decode an integer in the varint format. This works for enum, int32, and uint32 field types.

  **Call shape [`pb_decode_varint32`](../../docs/core_catalog/bindings/document.lm2#L8115):**

  ```lm2
  document\binary\nanopb\pb_decode_varint32(input_stream input_dest)
  ```

  **C implementation:** [pb_decode.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-240)

  Source: [pb_decode.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-178) · [LMX adapter: document.lm2:8106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8106) · [pb_decode.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-180) · [LMX adapter: document.lm2:8106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8106)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_332269acbc6c4581).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:180 (nanopb: pb_decode_varint32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-180) · [LMX adapter: document.lm2:8106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8106)

### Strings, bytes and special values

| Arguments | Meaning and use |
| --- | --- |
| `reader`, `stream` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `count` | Value/element-count bounds, allowed numeric conversions and requirements for a CBOR semantic tag. |
| `buf`, `maxsize`, `byte_count`, `buffer_size`, `size`, `bufsize`, `length` | Storage for decoded bytes and its capacity. Byte/string operations count bytes; array/map count describes elements or pairs as defined by the format. |
| `substream`, `wire_type`, `eof` | Nanopb takes a field descriptor and destination object; substream bounds a nested field, and wire_type selects its decoding. Callbacks supply bytes and report errors. |

- [`document\binary\mpack_expect_key_cstr`](../../docs/core_catalog/bindings/document.lm2#L3718)

  Expects a string map key matching one of the strings in the given key list, marking it as found in the given bool array and returning its index.

  **Call shape [`mpack_expect_key_cstr`](../../docs/core_catalog/bindings/document.lm2#L3718):**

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

  Source: [mpack-expect.h:1445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1445) · [LMX adapter: document.lm2:3705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3705) · [mpack-expect.h:1471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1471) · [LMX adapter: document.lm2:3705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3705)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_728bef234dd6cd2e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1471 (mpack: mpack_expect_key_cstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1471) · [LMX adapter: document.lm2:3705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3705)

- [`document\binary\mpack_expect_nil`](../../docs/core_catalog/bindings/document.lm2#L6727)

  Reads a nil, raising `mpack_error_type` if the value is not nil.

  **Call shape [`mpack_expect_nil`](../../docs/core_catalog/bindings/document.lm2#L6727):**

  ```lm2
  document\binary\mpack\mpack_expect_nil(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Other Basic Types

  </details>

  **C implementation:** [mpack-expect.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-322)

  Source: [mpack-expect.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-320) · [mpack-expect.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-575) · [LMX adapter: document.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_8e8b572be8ba15ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:578 (mpack: mpack_expect_nil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-578) · [LMX adapter: document.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679)

- [`document\binary\mpack_expect_str`](../../docs/core_catalog/bindings/document.lm2#L6643)

  Reads the start of a string, returning its size in bytes.

  **Call shape [`mpack_expect_str`](../../docs/core_catalog/bindings/document.lm2#L6643):**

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

  Source: [mpack-expect.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-489) · [mpack-expect.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-925) · [LMX adapter: document.lm2:6613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6613)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_53a88264dfa354b5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:936 (mpack: mpack_expect_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-936) · [LMX adapter: document.lm2:6613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6613)

- [`document\binary\mpack_expect_str_buf`](../../docs/core_catalog/bindings/document.lm2#L4133)

  Reads a string of at most the given size, writing it into the given buffer and returning its size in bytes.

  **Call shape [`mpack_expect_str_buf`](../../docs/core_catalog/bindings/document.lm2#L4133):**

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

  Source: [mpack-expect.h:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-938) · [LMX adapter: document.lm2:4123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4123) · [mpack-expect.h:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-947) · [LMX adapter: document.lm2:4123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4123)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_af21388162d283a7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:947 (mpack: mpack_expect_str_buf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-947) · [LMX adapter: document.lm2:4123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4123)

- [`document\binary\mpack_expect_str_length`](../../docs/core_catalog/bindings/document.lm2#L4643)

  Reads the start of a string, raising an error if its length is not exactly the given number of bytes (not including any null-terminator.)

  **Call shape [`mpack_expect_str_length`](../../docs/core_catalog/bindings/document.lm2#L4643):**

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

  **Implementation in header:** [mpack-expect.h:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-997) · [LMX adapter: document.lm2:4614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4614)

  Source: [mpack-expect.h:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-986) · [LMX adapter: document.lm2:4614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4614) · [mpack-expect.h:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-997) · [LMX adapter: document.lm2:4614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4614)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b74af754eae42b81).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:997 (mpack: mpack_expect_str_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-997) · [LMX adapter: document.lm2:4614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4614)

- [`document\binary\mpack_expect_str_match`](../../docs/core_catalog/bindings/document.lm2#L3786)

  Reads a string, ensuring it exactly matches the given string.

  **Call shape [`mpack_expect_str_match`](../../docs/core_catalog/bindings/document.lm2#L3786):**

  ```lm2
  document\binary\mpack\mpack_expect_str_match(input_reader input_str input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Remember that maps are unordered in JSON. Don't use this for map keys
  unless the map has only a single key!

  </details>

  **C implementation:** [mpack-expect.c:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-688)

  Source: [mpack-expect.h:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1002) · [LMX adapter: document.lm2:3777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3777) · [mpack-expect.h:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1008) · [LMX adapter: document.lm2:3777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3777)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_bae4a17def543ac5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1008 (mpack: mpack_expect_str_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1008) · [LMX adapter: document.lm2:3777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3777)

- [`document\binary\mpack_expect_str_max`](../../docs/core_catalog/bindings/document.lm2#L4696)

  Reads the start of a string, raising an error if its length is not at most the given number of bytes (not including any null-terminator.)

  **Call shape [`mpack_expect_str_max`](../../docs/core_catalog/bindings/document.lm2#L4696):**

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

  **Implementation in header:** [mpack-expect.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-977) · [LMX adapter: document.lm2:4678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4678)

  Source: [mpack-expect.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-966) · [LMX adapter: document.lm2:4678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4678) · [mpack-expect.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-977) · [LMX adapter: document.lm2:4678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4678)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_566153917c9bf9ac).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:977 (mpack: mpack_expect_str_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-977) · [LMX adapter: document.lm2:4678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4678)

- [`document\binary\mpack_expect_tag`](../../docs/core_catalog/bindings/document.lm2#L4062)

  Reads a MessagePack object header (an MPack tag), expecting it to exactly match the given tag.

  **Call shape [`mpack_expect_tag`](../../docs/core_catalog/bindings/document.lm2#L4062):**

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

  Source: [mpack-expect.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1330) · [LMX adapter: document.lm2:4055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4055) · [mpack-expect.h:1347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1347) · [LMX adapter: document.lm2:4055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4055)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_5fa7a2d8d2b5f434).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1347 (mpack: mpack_expect_tag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1347) · [LMX adapter: document.lm2:4055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4055)

- [`document\binary\mpack_expect_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L4180)

  Reads a string into the given buffer, ensures it is a valid UTF-8 string without NUL characters, and adds a null-terminator at the end.

  **Call shape [`mpack_expect_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L4180):**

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

  Source: [mpack-expect.h:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1019) · [LMX adapter: document.lm2:4160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4160) · [mpack-expect.h:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1030) · [LMX adapter: document.lm2:4160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4160)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fe8a49510e768682).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1030 (mpack: mpack_expect_utf8_cstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1030) · [LMX adapter: document.lm2:4160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4160)

- [`document\binary\mpack_expect_utf8_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L4505)

  Reads a string with the given total maximum size (including space for a null-terminator), allocates storage for it, ensures it is valid UTF-8 with no null-bytes, and adds a null-terminator at the end. You assume ownership of the returned pointer if reading succeeds.

  **Call shape [`mpack_expect_utf8_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L4505):**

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

  Source: [mpack-expect.h:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1047) · [LMX adapter: document.lm2:4484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4484) · [mpack-expect.h:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1069) · [LMX adapter: document.lm2:4484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4484)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_56d5a1ef07d611bb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1069 (mpack: mpack_expect_utf8_cstr_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1069) · [LMX adapter: document.lm2:4484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4484)

- [`document\binary\mpack_peek_tag`](../../docs/core_catalog/bindings/document.lm2#L6553)

  Parses the next MessagePack object header (an MPack tag) without advancing the reader.

  **Call shape [`mpack_peek_tag`](../../docs/core_catalog/bindings/document.lm2#L6553):**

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

  Source: [mpack-reader.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-467) · [LMX adapter: document.lm2:6547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6547) · [mpack-reader.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-482) · [LMX adapter: document.lm2:6547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6547)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_863d677abecce32f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_bytes`](../../docs/core_catalog/bindings/document.lm2#L4206)

  Reads bytes from a string, binary blob or extension object, copying them into the given buffer.

  **Call shape [`mpack_read_bytes`](../../docs/core_catalog/bindings/document.lm2#L4206):**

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

  Source: [mpack-reader.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-499) · [LMX adapter: document.lm2:4197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4197) · [mpack-reader.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-517) · [LMX adapter: document.lm2:4197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4197)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_675fd5820161b808).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_bytes_alloc`](../../docs/core_catalog/bindings/document.lm2#L4468)

  Reads bytes from a string, binary blob or extension object, allocating storage for them and returning the allocated pointer.

  **Call shape [`mpack_read_bytes_alloc`](../../docs/core_catalog/bindings/document.lm2#L4468):**

  ```lm2
  document\binary\mpack\mpack_read_bytes_alloc(input_reader input_count)
  ```

  <a id="worked-capi_a1ec6f051041eb91"></a>
  **LMX example · `mpack_read_bytes_alloc`**

  Save the address returned by `mpack_read_bytes_alloc` and check it before accessing the data.

  ```lm2
  @char: address := document\binary\mpack\mpack_read_bytes_alloc(reader count)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  The allocated string must be freed with MPACK_FREE() (or simply free()
  if MPack's allocator hasn't been customized.)

  Returns NULL if any error occurs, or if count is zero.

  </details>

  **Implementation in header:** [mpack-reader.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-621) · [LMX adapter: document.lm2:4459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4459)

  Source: [mpack-reader.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-612) · [LMX adapter: document.lm2:4459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4459) · [mpack-reader.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-621) · [LMX adapter: document.lm2:4459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4459)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a1ec6f051041eb91).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_bytes_alloc_impl`](../../docs/core_catalog/bindings/document.lm2#L4533)

  This can optionally add a null-terminator, but it does not check whether the data contains null bytes. This must be done separately in a cstring read function (possibly as part of a UTF-8 check.)

  **Call shape [`mpack_read_bytes_alloc_impl`](../../docs/core_catalog/bindings/document.lm2#L4533):**

  ```lm2
  document\binary\mpack\mpack_read_bytes_alloc_impl(input_reader input_count input_null_terminated)
  ```

  **C implementation:** [mpack-reader.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-508)

  Source: [mpack-reader.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-606) · [LMX adapter: document.lm2:4522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4522) · [mpack-reader.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-609) · [LMX adapter: document.lm2:4522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4522)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a4699eac5684a223).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_bytes_inplace`](../../docs/core_catalog/bindings/document.lm2#L4404)

  Reads bytes from a string, binary blob or extension object in-place in the buffer. This can be used to avoid copying the data.

  **Call shape [`mpack_read_bytes_inplace`](../../docs/core_catalog/bindings/document.lm2#L4404):**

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

  Source: [mpack-reader.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-626) · [LMX adapter: document.lm2:4395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4395) · [mpack-reader.h:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-656) · [LMX adapter: document.lm2:4395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4395)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b39737ed81988f2d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_cstr`](../../docs/core_catalog/bindings/document.lm2#L4241)

  Reads bytes from a string, ensures that the string contains no NUL bytes, copies the bytes into the given buffer and adds a null-terminator.

  **Call shape [`mpack_read_cstr`](../../docs/core_catalog/bindings/document.lm2#L4241):**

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

  Source: [mpack-reader.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-544) · [LMX adapter: document.lm2:4228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4228) · [mpack-reader.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-570) · [LMX adapter: document.lm2:4228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4228)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_9615a53f959fe922).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_native_straddle`](../../docs/core_catalog/bindings/document.lm2#L4223)

  Reads count bytes into p. Used when there are not enough bytes left in the buffer to satisfy a read.

  **Call shape [`mpack_read_native_straddle`](../../docs/core_catalog/bindings/document.lm2#L4223):**

  ```lm2
  document\binary\mpack\mpack_read_native_straddle(input_reader input_p input_count)
  ```

  **C implementation:** [mpack-reader.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-294)

  Source: [mpack-reader.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-292) · [mpack-reader.h:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-914) · [LMX adapter: document.lm2:4197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4197)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_41edf4a40ada7cae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_tag`](../../docs/core_catalog/bindings/document.lm2#L6559)

  Reads a MessagePack object header (an MPack tag.)

  **Call shape [`mpack_read_tag`](../../docs/core_catalog/bindings/document.lm2#L6559):**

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

  Source: [mpack-reader.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-443) · [LMX adapter: document.lm2:6547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6547) · [mpack-reader.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-465) · [LMX adapter: document.lm2:6547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6547)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_927f3a2034dcf784).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L4252)

  Reads bytes from a string, ensures that the string is valid UTF-8 with no NUL bytes, copies the bytes into the given buffer and adds a null-terminator.

  **Call shape [`mpack_read_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L4252):**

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

  Source: [mpack-reader.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-572) · [LMX adapter: document.lm2:4228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4228) · [mpack-reader.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-602) · [LMX adapter: document.lm2:4228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4228)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7bb9e3119a3a22ba).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_context`](../../docs/core_catalog/bindings/document.lm2#L6589)

  Returns the custom context for reader callbacks.

  **Call shape [`mpack_reader_context`](../../docs/core_catalog/bindings/document.lm2#L6589):**

  ```lm2
  document\binary\mpack\mpack_reader_context(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: mpack_reader_set_context
  see: mpack_reader_set_fill
  see: mpack_reader_set_skip

  </details>

  **Implementation in header:** [mpack-reader.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-305) · [LMX adapter: document.lm2:6583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6583)

  Source: [mpack-reader.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-298) · [LMX adapter: document.lm2:6583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6583) · [mpack-reader.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-305) · [LMX adapter: document.lm2:6583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6583)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d54be581eb873cb0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_destroy`](../../docs/core_catalog/bindings/document.lm2#L6527)

  Cleans up the MPack reader, ensuring that all compound elements have been completely read. Returns the final error state of the reader.

  **Call shape [`mpack_reader_destroy`](../../docs/core_catalog/bindings/document.lm2#L6527):**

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

  Source: [mpack-reader.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-260) · [LMX adapter: document.lm2:6520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6520) · [mpack-reader.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-274) · [LMX adapter: document.lm2:6520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6520)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f0a8fe877c8a9bdb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_ensure_straddle`](../../docs/core_catalog/bindings/document.lm2#L4448)

  **Call shape [`mpack_reader_ensure_straddle`](../../docs/core_catalog/bindings/document.lm2#L4448):**

  ```lm2
  document\binary\mpack\mpack_reader_ensure_straddle(input_reader input_count)
  ```

  Source: [mpack-reader.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-898) · [LMX adapter: document.lm2:4433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4433)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_455c9ae42eac5e70).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_set_context`](../../docs/core_catalog/bindings/document.lm2#L4102)

  Sets the custom pointer to pass to the reader callbacks, such as fill or teardown.

  **Call shape [`mpack_reader_set_context`](../../docs/core_catalog/bindings/document.lm2#L4102):**

  ```lm2
  document\binary\mpack\mpack_reader_set_context(input_reader input_context)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: mpack_reader_context()

  </details>

  **Implementation in header:** [mpack-reader.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-294) · [LMX adapter: document.lm2:4095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4095)

  Source: [mpack-reader.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-285) · [LMX adapter: document.lm2:4095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4095) · [mpack-reader.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-294) · [LMX adapter: document.lm2:4095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4095)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_8e4db64feb283ff9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L4423)

  **Call shape [`mpack_reader_track_bytes`](../../docs/core_catalog/bindings/document.lm2#L4423):**

  ```lm2
  document\binary\mpack\mpack_reader_track_bytes(input_reader input_count)
  ```

  **Implementation in header:** [mpack-reader.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-944) · [LMX adapter: document.lm2:4416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4416)

  Source: [mpack-reader.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-944) · [LMX adapter: document.lm2:4416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4416)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4de283f9ad930ecc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_track_str_bytes_all`](../../docs/core_catalog/bindings/document.lm2#L4429)

  **Call shape [`mpack_reader_track_str_bytes_all`](../../docs/core_catalog/bindings/document.lm2#L4429):**

  ```lm2
  document\binary\mpack\mpack_reader_track_str_bytes_all(input_reader input_count)
  ```

  **Implementation in header:** [mpack-reader.h:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-949) · [LMX adapter: document.lm2:4416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4416)

  Source: [mpack-reader.h:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-949) · [LMX adapter: document.lm2:4416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4416)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_c31a2eef012734fe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_should_read_bytes_inplace`](../../docs/core_catalog/bindings/document.lm2#L4455)

  Returns true if it's a good idea to read the given number of bytes in-place.

  **Call shape [`mpack_should_read_bytes_inplace`](../../docs/core_catalog/bindings/document.lm2#L4455):**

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

  **Implementation in header:** [mpack-reader.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-708) · [LMX adapter: document.lm2:4433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4433)

  Source: [mpack-reader.h:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-694) · [LMX adapter: document.lm2:4433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4433) · [mpack-reader.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-708) · [LMX adapter: document.lm2:4433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4433)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_c61408ee6c15329f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_skip_bytes`](../../docs/core_catalog/bindings/document.lm2#L4480)

  Skips bytes from the underlying stream. This is used only to skip the contents of a string, binary blob or extension object.

  **Call shape [`mpack_skip_bytes`](../../docs/core_catalog/bindings/document.lm2#L4480):**

  ```lm2
  document\binary\mpack\mpack_skip_bytes(input_reader input_count)
  ```

  **C implementation:** [mpack-reader.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-395)

  Source: [mpack-reader.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-493) · [LMX adapter: document.lm2:4472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4472) · [mpack-reader.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-497) · [LMX adapter: document.lm2:4472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4472)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_8a3379c356e9cefb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\pb_decode_tag`](../../docs/core_catalog/bindings/document.lm2#L8101)

  Decode the tag for the next field in the stream. Gives the wire type and field tag. At end of the message, returns false and sets eof to true.

  **Call shape [`pb_decode_tag`](../../docs/core_catalog/bindings/document.lm2#L8101):**

  ```lm2
  document\binary\nanopb\pb_decode_tag(input_stream input_wire_type input_tag input_eof)
  ```

  **C implementation:** [pb_decode.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-294)

  Source: [pb_decode.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-163) · [LMX adapter: document.lm2:8087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8087) · [pb_decode.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-165) · [LMX adapter: document.lm2:8087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8087)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_bc02e1b443fd3ecf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:165 (nanopb: pb_decode_tag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-165) · [LMX adapter: document.lm2:8087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8087)

- [`document\binary\pb_istream_from_buffer`](../../docs/core_catalog/bindings/document.lm2#L7827)

  Create an input stream for reading from a memory buffer.

  **Call shape [`pb_istream_from_buffer`](../../docs/core_catalog/bindings/document.lm2#L7827):**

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

  Source: [pb_decode.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-143) · [LMX adapter: document.lm2:7819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7819) · [pb_decode.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-151) · [LMX adapter: document.lm2:7819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7819)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_749724f6a09cbfc0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:151 (nanopb: pb_istream_from_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-151) · [LMX adapter: document.lm2:7819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7819)

- [`document\binary\pb_make_string_substream`](../../docs/core_catalog/bindings/document.lm2#L8449)

  Make a limited-length substream for reading a PB_WT_STRING field.

  **Call shape [`pb_make_string_substream`](../../docs/core_catalog/bindings/document.lm2#L8449):**

  ```lm2
  document\binary\nanopb\pb_make_string_substream(input_stream input_substream)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Decode string length from stream and return a substream with limited length.
  Remember to close the substream using pb_close_string_substream().

  </details>

  **C implementation:** [pb_decode.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-365)

  Source: [pb_decode.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-362) · [pb_decode.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-208) · [LMX adapter: document.lm2:8432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8432)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_310818ad93097060).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:209 (nanopb: pb_make_string_substream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-209) · [LMX adapter: document.lm2:8432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8432)

### State, buffers and completion

| Arguments | Meaning and use |
| --- | --- |
| `reader`, `stream` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `count` | Value/element-count bounds, allowed numeric conversions and requirements for a CBOR semantic tag. |
| `buf`, `dest`, `data`, `size`, `buffer`, `bufsize`, `byte_count` | Storage for decoded bytes and its capacity. Byte/string operations count bytes; array/map count describes elements or pairs as defined by the format. |
| `fields`, `dest_struct`, `error`, `wire_type`, `fill`, `skip`, `teardown`, `error_fn` | Nanopb takes a field descriptor and destination object; substream bounds a nested field, and wire_type selects its decoding. Callbacks supply bytes and report errors. |

- [`document\binary\mpack_expect_timestamp`](../../docs/core_catalog/bindings/document.lm2#L6569)

  Reads a timestamp.

  **Call shape [`mpack_expect_timestamp`](../../docs/core_catalog/bindings/document.lm2#L6569):**

  ```lm2
  document\binary\mpack\mpack_expect_timestamp(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This requires `MPACK_EXTENSIONS`.

  </details>

  **C implementation:** [mpack-expect.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-345)

  Source: [mpack-expect.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-607) · [LMX adapter: document.lm2:6563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6563) · [mpack-expect.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-612) · [LMX adapter: document.lm2:6563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6563)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e1b2d28b4599b0a6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:612 (mpack: mpack_expect_timestamp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-612) · [LMX adapter: document.lm2:6563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6563)

- [`document\binary\mpack_expect_timestamp_truncate`](../../docs/core_catalog/bindings/document.lm2#L6506)

  Reads a timestamp in seconds, truncating the nanoseconds (if any).

  **Call shape [`mpack_expect_timestamp_truncate`](../../docs/core_catalog/bindings/document.lm2#L6506):**

  ```lm2
  document\binary\mpack\mpack_expect_timestamp_truncate(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This requires `MPACK_EXTENSIONS`.

  </details>

  **C implementation:** [mpack-expect.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-361)

  Source: [mpack-expect.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-614) · [LMX adapter: document.lm2:6494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6494) · [mpack-expect.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-619) · [LMX adapter: document.lm2:6494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6494)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_3fc710510143c7a5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:619 (mpack: mpack_expect_timestamp_truncate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-619) · [LMX adapter: document.lm2:6494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6494)

- [`document\binary\mpack_expect_true`](../../docs/core_catalog/bindings/document.lm2#L6733)

  Reads a boolean, raising `mpack_error_type` if its value is not `true.`

  **Call shape [`mpack_expect_true`](../../docs/core_catalog/bindings/document.lm2#L6733):**

  ```lm2
  document\binary\mpack\mpack_expect_true(input_reader)
  ```

  **C implementation:** [mpack-expect.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-334)

  Source: [mpack-expect.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-587) · [LMX adapter: document.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679) · [mpack-expect.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-590) · [LMX adapter: document.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_79f2e7587c7af157).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:590 (mpack: mpack_expect_true)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-590) · [LMX adapter: document.lm2:6679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679)

- [`document\binary\mpack_expect_utf8`](../../docs/core_catalog/bindings/document.lm2#L4141)

  Reads a string into the given buffer, ensuring it is a valid UTF-8 string and returning its size in bytes.

  **Call shape [`mpack_expect_utf8`](../../docs/core_catalog/bindings/document.lm2#L4141):**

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

  Source: [mpack-expect.h:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-949) · [LMX adapter: document.lm2:4123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4123) · [mpack-expect.h:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-964) · [LMX adapter: document.lm2:4123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4123)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d6ca39c32a2b0212).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:964 (mpack: mpack_expect_utf8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-964) · [LMX adapter: document.lm2:4123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4123)

- [`document\binary\mpack_load_i16`](../../docs/core_catalog/bindings/document.lm2#L2805)

  **Call shape [`mpack_load_i16`](../../docs/core_catalog/bindings/document.lm2#L2805):**

  ```lm2
  document\binary\mpack\mpack_load_i16(input_p)
  ```

  **Implementation in header:** [mpack-common.h:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-939) · [LMX adapter: document.lm2:2800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2800)

  Source: [mpack-common.h:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-939) · [LMX adapter: document.lm2:2800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2800)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ea1d35da5185199d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:939 (mpack: mpack_load_i16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-939) · [LMX adapter: document.lm2:2800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2800)

- [`document\binary\mpack_load_i32`](../../docs/core_catalog/bindings/document.lm2#L2814)

  **Call shape [`mpack_load_i32`](../../docs/core_catalog/bindings/document.lm2#L2814):**

  ```lm2
  document\binary\mpack\mpack_load_i32(input_p)
  ```

  **Implementation in header:** [mpack-common.h:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-940) · [LMX adapter: document.lm2:2809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2809)

  Source: [mpack-common.h:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-940) · [LMX adapter: document.lm2:2809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2809)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_81dc0dbe66d1c079).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:940 (mpack: mpack_load_i32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-940) · [LMX adapter: document.lm2:2809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2809)

- [`document\binary\mpack_load_i64`](../../docs/core_catalog/bindings/document.lm2#L2823)

  **Call shape [`mpack_load_i64`](../../docs/core_catalog/bindings/document.lm2#L2823):**

  ```lm2
  document\binary\mpack\mpack_load_i64(input_p)
  ```

  **Implementation in header:** [mpack-common.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-941) · [LMX adapter: document.lm2:2818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2818)

  Source: [mpack-common.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-941) · [LMX adapter: document.lm2:2818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2818)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_807438a07dbf2212).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:941 (mpack: mpack_load_i64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-941) · [LMX adapter: document.lm2:2818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2818)

- [`document\binary\mpack_load_i8`](../../docs/core_catalog/bindings/document.lm2#L2832)

  **Call shape [`mpack_load_i8`](../../docs/core_catalog/bindings/document.lm2#L2832):**

  ```lm2
  document\binary\mpack\mpack_load_i8(input_p)
  ```

  **Implementation in header:** [mpack-common.h:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-938) · [LMX adapter: document.lm2:2827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2827)

  Source: [mpack-common.h:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-938) · [LMX adapter: document.lm2:2827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2827)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_596d455ce88dd80c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:938 (mpack: mpack_load_i8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-938) · [LMX adapter: document.lm2:2827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2827)

- [`document\binary\mpack_read_native`](../../docs/core_catalog/bindings/document.lm2#L4215)

  Reads count bytes into p, deferring to mpack_read_native_straddle() if more bytes are needed than are available in the buffer.

  **Call shape [`mpack_read_native`](../../docs/core_catalog/bindings/document.lm2#L4215):**

  ```lm2
  document\binary\mpack\mpack_read_native(input_reader input_p input_count)
  ```

  **Implementation in header:** [mpack-reader.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-918) · [LMX adapter: document.lm2:4197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4197)

  Source: [mpack-reader.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-916) · [LMX adapter: document.lm2:4197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4197) · [mpack-reader.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-918) · [LMX adapter: document.lm2:4197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4197)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f6cc7b7f97944949).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_timestamp`](../../docs/core_catalog/bindings/document.lm2#L4517)

  Reads a timestamp contained in an ext object of the given size, closing the ext type.

  **Call shape [`mpack_read_timestamp`](../../docs/core_catalog/bindings/document.lm2#L4517):**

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

  Source: [mpack-reader.h:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-713) · [LMX adapter: document.lm2:4509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4509) · [mpack-reader.h:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-729) · [LMX adapter: document.lm2:4509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4509)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fdf53eb3fd9766f4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_utf8`](../../docs/core_catalog/bindings/document.lm2#L4193)

  Reads bytes from a string, ensures that the string is valid UTF-8, and copies the bytes into the given buffer.

  **Call shape [`mpack_read_utf8`](../../docs/core_catalog/bindings/document.lm2#L4193):**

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

  Source: [mpack-reader.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-519) · [LMX adapter: document.lm2:4184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4184) · [mpack-reader.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-542) · [LMX adapter: document.lm2:4184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4184)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cf8a083eca503f7d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_read_utf8_inplace`](../../docs/core_catalog/bindings/document.lm2#L4412)

  Reads bytes from a string in-place in the buffer and ensures they are valid UTF-8. This can be used to avoid copying the data.

  **Call shape [`mpack_read_utf8_inplace`](../../docs/core_catalog/bindings/document.lm2#L4412):**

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

  Source: [mpack-reader.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-658) · [LMX adapter: document.lm2:4395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4395) · [mpack-reader.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-692) · [LMX adapter: document.lm2:4395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4395)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ee785aa1eca1d1da).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_ensure`](../../docs/core_catalog/bindings/document.lm2#L4442)

  Ensures there are at least `count` bytes left in the data, raising an error and returning false if more data cannot be made available.

  **Call shape [`mpack_reader_ensure`](../../docs/core_catalog/bindings/document.lm2#L4442):**

  ```lm2
  document\binary\mpack\mpack_reader_ensure(input_reader input_count)
  ```

  **Implementation in header:** [mpack-reader.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-905) · [LMX adapter: document.lm2:4433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4433)

  Source: [mpack-reader.h:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-900) · [LMX adapter: document.lm2:4433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4433) · [mpack-reader.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-905) · [LMX adapter: document.lm2:4433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4433)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_02d8d75f5a0de138).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_error`](../../docs/core_catalog/bindings/document.lm2#L6533)

  Queries the error state of the MPack reader.

  **Call shape [`mpack_reader_error`](../../docs/core_catalog/bindings/document.lm2#L6533):**

  ```lm2
  document\binary\mpack\mpack_reader_error(input_reader)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If a reader is in an error state, you should discard all data since the
  last time the error flag was checked. The error flag cannot be cleared.

  </details>

  **Implementation in header:** [mpack-reader.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-391) · [LMX adapter: document.lm2:6520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6520)

  Source: [mpack-reader.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-385) · [LMX adapter: document.lm2:6520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6520) · [mpack-reader.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-391) · [LMX adapter: document.lm2:6520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6520)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f54528396792673e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_flag_error`](../../docs/core_catalog/bindings/document.lm2#L3994)

  Places the reader in the given error state, calling the error callback if one is set.

  **Call shape [`mpack_reader_flag_error`](../../docs/core_catalog/bindings/document.lm2#L3994):**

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

  Source: [mpack-reader.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-395) · [LMX adapter: document.lm2:3987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3987) · [mpack-reader.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-405) · [LMX adapter: document.lm2:3987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3987)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a251d440ae43e8b5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_flag_if_error`](../../docs/core_catalog/bindings/document.lm2#L3983)

  Places the reader in the given error state if the given error is not mpack_ok, returning the resulting error state of the reader.

  **Call shape [`mpack_reader_flag_if_error`](../../docs/core_catalog/bindings/document.lm2#L3983):**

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

  **Implementation in header:** [mpack-reader.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-417) · [LMX adapter: document.lm2:3974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3974)

  Source: [mpack-reader.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-407) · [LMX adapter: document.lm2:3974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3974) · [mpack-reader.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-417) · [LMX adapter: document.lm2:3974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3974)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_c5c353a24a8ce9ee).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_init`](../../docs/core_catalog/bindings/document.lm2#L4268)

  Initializes an MPack reader with the given buffer. The reader does not assume ownership of the buffer, but the buffer must be writeable if a fill function will be used to refill it.

  **Call shape [`mpack_reader_init`](../../docs/core_catalog/bindings/document.lm2#L4268):**

  ```lm2
  document\binary\mpack\mpack_reader_init(input_reader input_buffer input_size input_count)
  ```

  **C implementation:** [mpack-reader.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-32)

  Source: [mpack-reader.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-176) · [LMX adapter: document.lm2:4256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4256) · [mpack-reader.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-186) · [LMX adapter: document.lm2:4256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4256)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2e6b4f7e3f7d3a65).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_init_data`](../../docs/core_catalog/bindings/document.lm2#L3773)

  Initializes an MPack reader to parse a pre-loaded contiguous chunk of data. The reader does not assume ownership of the data.

  **Call shape [`mpack_reader_init_data`](../../docs/core_catalog/bindings/document.lm2#L3773):**

  ```lm2
  document\binary\mpack\mpack_reader_init_data(input_reader input_data input_count)
  ```

  **C implementation:** [mpack-reader.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-57)

  Source: [mpack-reader.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-194) · [LMX adapter: document.lm2:3763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3763) · [mpack-reader.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-202) · [LMX adapter: document.lm2:3763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3763)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e21b7ebab4e06978).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_init_error`](../../docs/core_catalog/bindings/document.lm2#L4002)

  Initializes an MPack reader directly into an error state. Use this if you are writing a wrapper to mpack_reader_init() which can fail its setup.

  **Call shape [`mpack_reader_init_error`](../../docs/core_catalog/bindings/document.lm2#L4002):**

  ```lm2
  document\binary\mpack\mpack_reader_init_error(input_reader input_error)
  ```

  **C implementation:** [mpack-reader.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-49)

  Source: [mpack-reader.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-188) · [LMX adapter: document.lm2:3987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3987) · [mpack-reader.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-192) · [LMX adapter: document.lm2:3987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3987)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_1d1b2b0177d3cd17).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_init_file`](../../docs/core_catalog/bindings/document.lm2#L3693)

  Deprecated.

  **Call shape [`mpack_reader_init_file`](../../docs/core_catalog/bindings/document.lm2#L3693):**

  ```lm2
  document\binary\mpack\mpack_reader_init_file(input_reader input_filename)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Renamed to mpack_reader_init_filename().

  </details>

  **Implementation in header:** [mpack-reader.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-217) · [LMX adapter: document.lm2:3686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3686)

  Source: [mpack-reader.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-212) · [LMX adapter: document.lm2:3686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3686) · [mpack-reader.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-217) · [LMX adapter: document.lm2:3686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3686)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ddea6cdbba07c56b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_init_filename`](../../docs/core_catalog/bindings/document.lm2#L3700)

  Initializes an MPack reader that reads from a file.

  **Call shape [`mpack_reader_init_filename`](../../docs/core_catalog/bindings/document.lm2#L3700):**

  ```lm2
  document\binary\mpack\mpack_reader_init_filename(input_reader input_filename)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The file will be automatically opened and closed by the reader.

  </details>

  **C implementation:** [mpack-reader.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-172)

  Source: [mpack-reader.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-205) · [LMX adapter: document.lm2:3686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3686) · [mpack-reader.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-210) · [LMX adapter: document.lm2:3686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3686)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a09420e7a56f0e54).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_init_stdfile`](../../docs/core_catalog/bindings/document.lm2#L4118)

  Initializes an MPack reader that reads from a libc FILE. This can be used to read from stdin, or from a file opened separately.

  **Call shape [`mpack_reader_init_stdfile`](../../docs/core_catalog/bindings/document.lm2#L4118):**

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

  Source: [mpack-reader.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-221) · [LMX adapter: document.lm2:4107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4107) · [mpack-reader.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-235) · [LMX adapter: document.lm2:4107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4107)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_eb42b1da50ca6f79).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_remaining`](../../docs/core_catalog/bindings/document.lm2#L3758)

  Returns bytes left in the reader's buffer.

  **Result:** The number of bytes remaining in the buffer.

  **Call shape [`mpack_reader_remaining`](../../docs/core_catalog/bindings/document.lm2#L3758):**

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

  Source: [mpack-reader.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-423) · [LMX adapter: document.lm2:3749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3749) · [mpack-reader.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-441) · [LMX adapter: document.lm2:3749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3749)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2ecef6c77da38e70).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_set_error_handler`](../../docs/core_catalog/bindings/document.lm2#L4014)

  Sets the error function to call when an error is flagged on the reader.

  **Call shape [`mpack_reader_set_error_handler`](../../docs/core_catalog/bindings/document.lm2#L4014):**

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

  **Implementation in header:** [mpack-reader.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-359) · [LMX adapter: document.lm2:4007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4007)

  Source: [mpack-reader.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-346) · [LMX adapter: document.lm2:4007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4007) · [mpack-reader.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-359) · [LMX adapter: document.lm2:4007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4007)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_87144ef21b8a653b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_set_fill`](../../docs/core_catalog/bindings/document.lm2#L4026)

  Sets the fill function to refill the data buffer when it runs out of data.

  **Call shape [`mpack_reader_set_fill`](../../docs/core_catalog/bindings/document.lm2#L4026):**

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

  Source: [mpack-reader.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-309) · [LMX adapter: document.lm2:4019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4019) · [mpack-reader.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-326) · [LMX adapter: document.lm2:4019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4019)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_03394e2272c173ed).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_set_skip`](../../docs/core_catalog/bindings/document.lm2#L4038)

  Sets the skip function to discard bytes from the source stream.

  **Call shape [`mpack_reader_set_skip`](../../docs/core_catalog/bindings/document.lm2#L4038):**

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

  Source: [mpack-reader.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-328) · [LMX adapter: document.lm2:4031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4031) · [mpack-reader.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-344) · [LMX adapter: document.lm2:4031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4031)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_c2ba0969be333332).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_set_teardown`](../../docs/core_catalog/bindings/document.lm2#L4050)

  Sets the teardown function to call when the reader is destroyed.

  **Call shape [`mpack_reader_set_teardown`](../../docs/core_catalog/bindings/document.lm2#L4050):**

  ```lm2
  document\binary\mpack\mpack_reader_set_teardown(input_reader input_teardown)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This should normally be used with mpack_reader_set_context() to register
  a custom pointer to pass to the teardown function.

  </details>

  **Implementation in header:** [mpack-reader.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-372) · [LMX adapter: document.lm2:4043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4043)

  Source: [mpack-reader.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-363) · [LMX adapter: document.lm2:4043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4043) · [mpack-reader.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-372) · [LMX adapter: document.lm2:4043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4043)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4809df38bfd0bd91).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_track_element`](../../docs/core_catalog/bindings/document.lm2#L6538)

  **Call shape [`mpack_reader_track_element`](../../docs/core_catalog/bindings/document.lm2#L6538):**

  ```lm2
  document\binary\mpack\mpack_reader_track_element(input_reader)
  ```

  **Implementation in header:** [mpack-reader.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-936) · [LMX adapter: document.lm2:6520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6520)

  Source: [mpack-reader.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-936) · [LMX adapter: document.lm2:6520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6520)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ba9f4684e5afe6a4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\mpack_reader_track_peek_element`](../../docs/core_catalog/bindings/document.lm2#L6543)

  **Call shape [`mpack_reader_track_peek_element`](../../docs/core_catalog/bindings/document.lm2#L6543):**

  ```lm2
  document\binary\mpack\mpack_reader_track_peek_element(input_reader)
  ```

  **Implementation in header:** [mpack-reader.h:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-940) · [LMX adapter: document.lm2:6520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6520)

  Source: [mpack-reader.h:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-940) · [LMX adapter: document.lm2:6520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6520)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_61a9de2112d48bf1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

- [`document\binary\pb_decode`](../../docs/core_catalog/bindings/document.lm2#L7988)

  Decode a single protocol buffers message from input stream into a C structure. Returns true on success, false on any failure. The actual struct pointed to by dest must match the description in fields. Callback fields of the destination structure must be initialized by caller. All other fields will be initialized by this function.

  **Call shape [`pb_decode`](../../docs/core_catalog/bindings/document.lm2#L7988):**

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

  Source: [pb_decode.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-81) · [LMX adapter: document.lm2:7973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7973) · [pb_decode.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-97) · [LMX adapter: document.lm2:7973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7973)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_eacca447bf380600).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:97 (nanopb: pb_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-97) · [LMX adapter: document.lm2:7973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7973)

- [`document\binary\pb_decode_ex`](../../docs/core_catalog/bindings/document.lm2#L8009)

  Extended version of pb_decode, with several options to control the decoding process:

  **Call shape [`pb_decode_ex`](../../docs/core_catalog/bindings/document.lm2#L8009):**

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

  Source: [pb_decode.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-99) · [LMX adapter: document.lm2:7993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7993) · [pb_decode.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-125) · [LMX adapter: document.lm2:7993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7993)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_fa118257211c9d67).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:125 (nanopb: pb_decode_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-125) · [LMX adapter: document.lm2:7993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7993)

- [`document\binary\pb_decode_fixed32`](../../docs/core_catalog/bindings/document.lm2#L7960)

  Decode a fixed32, sfixed32 or float value. You need to pass a pointer to a 4-byte wide C variable.

  **Call shape [`pb_decode_fixed32`](../../docs/core_catalog/bindings/document.lm2#L7960):**

  ```lm2
  document\binary\nanopb\pb_decode_fixed32(input_stream input_dest)
  ```

  **C implementation:** [pb_decode.c:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1474)

  Source: [pb_decode.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-193) · [LMX adapter: document.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7951) · [pb_decode.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-195) · [LMX adapter: document.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7951)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_442a0972c3731f98).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:195 (nanopb: pb_decode_fixed32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-195) · [LMX adapter: document.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7951)

- [`document\binary\pb_decode_fixed64`](../../docs/core_catalog/bindings/document.lm2#L7968)

  Decode a fixed64, sfixed64 or double value. You need to pass a pointer to a 8-byte wide C variable.

  **Call shape [`pb_decode_fixed64`](../../docs/core_catalog/bindings/document.lm2#L7968):**

  ```lm2
  document\binary\nanopb\pb_decode_fixed64(input_stream input_dest)
  ```

  **C implementation:** [pb_decode.c:1497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1497)

  Source: [pb_decode.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-198) · [LMX adapter: document.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7951) · [pb_decode.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-200) · [LMX adapter: document.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7951)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_840a79ecd2f52735).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:200 (nanopb: pb_decode_fixed64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-200) · [LMX adapter: document.lm2:7951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7951)

- [`document\binary\pb_read`](../../docs/core_catalog/bindings/document.lm2#L8068)

  Function to read from a pb_istream_t. You can use this if you need to read some custom header data, or to read data in field callbacks.

  **Call shape [`pb_read`](../../docs/core_catalog/bindings/document.lm2#L8068):**

  ```lm2
  document\binary\nanopb\pb_read(input_stream input_buf input_count)
  ```

  **C implementation:** [pb_decode.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-82)

  Source: [pb_decode.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-153) · [LMX adapter: document.lm2:8056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8056) · [pb_decode.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-156) · [LMX adapter: document.lm2:8056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8056)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_82670cb00e26698b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:156 (nanopb: pb_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-156) · [LMX adapter: document.lm2:8056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8056)

- [`document\binary\pb_release`](../../docs/core_catalog/bindings/document.lm2#L7842)

  Release any allocated pointer fields. If you use dynamic allocation, you should call this for any successfully decoded message when you are done with it. If pb_decode() returns with an error, the message is already released.

  **Call shape [`pb_release`](../../docs/core_catalog/bindings/document.lm2#L7842):**

  ```lm2
  document\binary\nanopb\pb_release(input_fields input_dest_struct)
  ```

  **C implementation — source variants:** [pb_decode.c:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1424) · [pb_decode.c:1440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-1440)

  Source: [pb_decode.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-133) · [LMX adapter: document.lm2:7832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7832) · [pb_decode.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-137) · [LMX adapter: document.lm2:7832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7832)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_e214601120be9049).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:137 (nanopb: pb_release)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-137) · [LMX adapter: document.lm2:7832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7832)

- [`document\binary\pb_skip_field`](../../docs/core_catalog/bindings/document.lm2#L7946)

  Skip the field payload data, given the wire type.

  **Call shape [`pb_skip_field`](../../docs/core_catalog/bindings/document.lm2#L7946):**

  ```lm2
  document\binary\nanopb\pb_skip_field(input_stream input_wire_type)
  ```

  <a id="worked-capi_ce05218773a74065"></a>
  **LMX example · `pb_skip_field`**

  Record the answer from `pb_skip_field` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := document\binary\nanopb\pb_skip_field(stream wire_type)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [pb_decode.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.c&lang=en#line-311)

  Source: [pb_decode.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-167) · [LMX adapter: document.lm2:7937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7937) · [pb_decode.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-168) · [LMX adapter: document.lm2:7937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7937)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_ce05218773a74065).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) · [C source: pb_decode.h:168 (nanopb: pb_skip_field)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_decode.h&lang=en#line-168) · [LMX adapter: document.lm2:7937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7937)

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
