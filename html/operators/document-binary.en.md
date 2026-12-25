# Binary data formats

Binary data formats — the Apache APR, Apache APR-util, CMP, MPack, Nanopb, QCBOR, SDL 3 and TinyCBOR libraries.

[All operator groups](../operators.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document.binary`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| CMP | [Help](../../docs/core_catalog/bindings/archives_cmp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/archives_cmp.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L645) | Read and write MessagePack through caller-supplied I/O callbacks. |
| MPack | [Help](../../docs/core_catalog/bindings/archives_mpack.help.lm2) · [Example](../../docs/core_catalog/bindings/help/archives_mpack.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L2755) | MessagePack readers, writers, tags and trees. |
| Nanopb | [Help](../../docs/core_catalog/bindings/archives_nanopb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/archives_nanopb.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L7787) | Small Protocol Buffers encoder/decoder using generated message descriptors and bounded streams. |
| QCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2) · [Example](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L8507) | CBOR encoding and decoding with semantic tags. |
| TinyCBOR | [Help](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lm2) · [Example](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L15286) | A compact CBOR encoder and decoder with caller-supplied memory buffers and explicit error results. |

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [Byte buffers](document-binary--buffers.en.md) | 51 |
| [Types and values](document-binary--values.en.md) | 214 |
| [Decoding and reading — 1](document-binary--read-01.en.md) | 302 |
| [Decoding and reading — 2](document-binary--read-02.en.md) | 113 |
| [Encoding and writing — 1](document-binary--write-01.en.md) | 298 |
| [Encoding and writing — 2](document-binary--write-02.en.md) | 145 |

## Contents

- [Contexts, options and errors](#purpose-configuration)
- [Trees and traversal](#purpose-trees)

<a id="purpose-configuration"></a>
## Contexts, options and errors

A context connects a format to byte input, output storage and error handling. CMP and MPack use MessagePack, QCBOR and TinyCBOR use CBOR, and Nanopb uses Protocol Buffers.

| Arguments | Meaning and use |
| --- | --- |
| `ctx`, `parser`, `it` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `data`, `buffer`, `buf`, `size` | Input/output storage with its length; MPack limits bound message size and node count, while node_pool supplies preallocated nodes. |
| `error`, `read`, `write`, `skip`, `context` | I/O, error and teardown callbacks with user context; close_when_done controls closure of the supplied file stream. |
| `str`, `bytes`, `message`, `format`, `varargs`, `print`, `istream`, `ostream` | Message text/bytes, a diagnostic-output format or a Nanopb stream/field description. Flags selects operation mode; uErr is a QCBOR error code to store. |

- [`document.binary\cbor_error_string`](../../docs/core_catalog/bindings/document.lm2#L15375)

  **Call shape [`cbor_error_string`](../../docs/core_catalog/bindings/document.lm2#L15375):**

  ```lm2
  document.binary\tinycbor\cbor_error_string(input_error)
  ```

  **C implementation:** [cborerrorstrings.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborerrorstrings.c&lang=en#line-80)

  Source: [cbor.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-206) · [LMX adapter: document.lm2:15370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15370)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_af53907239dc3b15).

  <a id="reading-method-capi_af53907239dc3b15"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\cbor_parser_init`](../../docs/core_catalog/bindings/document.lm2#L15415)

  Initializes the CBOR parser for parsing `size` bytes beginning at \a buffer. Parsing will use flags set in `flags.` The iterator to the first element is returned in `it.`

  **Call shape [`cbor_parser_init`](../../docs/core_catalog/bindings/document.lm2#L15415):**

  ```lm2
  document.binary\tinycbor\cbor_parser_init(input_buffer input_size input_flags input_parser input_it)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The `parser` structure needs to remain valid throughout the decoding
  process. It is not thread-safe to share one CborParser among multiple
  threads iterating at the same time, but the object can be copied so multiple
  threads can iterate.

  </details>

  **C implementation:** [cborparser.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-336)

  Source: [cborparser.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=en#line-326) · [cbor.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=en#line-355) · [LMX adapter: document.lm2:15400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-15400)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.md#method-capi_7bc3525d35c88fd2).

  <a id="reading-method-capi_7bc3525d35c88fd2"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_init`](../../docs/core_catalog/bindings/document.lm2#L1139)

  Initializes a CMP context

  **Call shape [`cmp_init`](../../docs/core_catalog/bindings/document.lm2#L1139):**

  ```lm2
  document.binary\cmp\cmp_init(input_ctx input_buf input_read input_skip input_write)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If you don't intend to read, `read` may be NULL, but calling `*read*`
  functions will crash; there is no check.

  `skip` may be NULL, in which case skipping functions will use `read`.

  If you don't intend to write, `write` may be NULL, but calling `*write*`
  functions will crash; there is no check.

  </details>

  **C implementation:** [cmp.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-789)

  Source: [cmp.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-126) · [LMX adapter: document.lm2:1125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1125) · [cmp.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-137) · [LMX adapter: document.lm2:1125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-1125)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_3fede6602bf80f33).

  <a id="reading-method-capi_3fede6602bf80f33"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_mp_version`](../../docs/core_catalog/bindings/document.lm2#L2290)

  Returns the MessagePack version employed by CMP

  **Call shape [`cmp_mp_version`](../../docs/core_catalog/bindings/document.lm2#L2290):**

  ```lm2
  document.binary\cmp\cmp_mp_version()
  ```

  **C implementation:** [cmp.c:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-803)

  Source: [cmp.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-144) · [LMX adapter: document.lm2:2284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2284) · [cmp.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-145) · [LMX adapter: document.lm2:2284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2284)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_08f8746b69de6589).

  <a id="reading-method-capi_08f8746b69de6589"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\cmp_strerror`](../../docs/core_catalog/bindings/document.lm2#L2308)

  Returns a string description of a CMP context's error

  **Call shape [`cmp_strerror`](../../docs/core_catalog/bindings/document.lm2#L2308):**

  ```lm2
  document.binary\cmp\cmp_strerror(input_ctx)
  ```

  **C implementation:** [cmp.c:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-807)

  Source: [cmp.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-147) · [LMX adapter: document.lm2:2301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2301) · [cmp.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-148) · [LMX adapter: document.lm2:2301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2301)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_09dcba533d2ecf6b).

  <a id="reading-method-capi_09dcba533d2ecf6b"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\cmp_version`](../../docs/core_catalog/bindings/document.lm2#L2296)

  Returns CMP's version

  **Call shape [`cmp_version`](../../docs/core_catalog/bindings/document.lm2#L2296):**

  ```lm2
  document.binary\cmp\cmp_version()
  ```

  **C implementation:** [cmp.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=en#line-799)

  Source: [cmp.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-141) · [LMX adapter: document.lm2:2284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2284) · [cmp.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=en#line-142) · [LMX adapter: document.lm2:2284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2284)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_481dd9eb7c705fb6).

  <a id="reading-method-capi_481dd9eb7c705fb6"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_assert_fail`](../../docs/core_catalog/bindings/document.lm2#L2774)

  Implement this and define `MPACK_CUSTOM_ASSERT` to use a custom assertion function.

  **Call shape [`mpack_assert_fail`](../../docs/core_catalog/bindings/document.lm2#L2774):**

  ```lm2
  document.binary\mpack\mpack_assert_fail(input_message)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function should not return. If it does, MPack will `abort`().

  If you use C++, make sure you include `mpack.h` where you define
  this to get the correct linkage (or define it  extern "C" .)

  Asserts are only used when `MPACK_DEBUG` is enabled, and can be
  triggered by bugs in MPack or bugs due to incorrect usage of MPack.

  </details>

  **C implementation:** [mpack-platform.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-59)

  Source: [mpack-platform.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=en#line-891) · [LMX adapter: document.lm2:2769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2769) · [mpack-platform.h:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=en#line-903) · [LMX adapter: document.lm2:2769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2769)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fc6b05a21c9a44cf).

  <a id="reading-method-capi_fc6b05a21c9a44cf"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_break_hit`](../../docs/core_catalog/bindings/document.lm2#L2781)

  If we have a custom assert handler, break wraps it by default. This allows users of MPack to only implement mpack_assert_fail() without having to worry about the difference between assert and break.

  **Call shape [`mpack_break_hit`](../../docs/core_catalog/bindings/document.lm2#L2781):**

  ```lm2
  document.binary\mpack\mpack_break_hit(input_message)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  MPACK_CUSTOM_BREAK is available to define a separate break handler
  (which is needed by the unit test suite), but this is not offered in
  mpack-config.h for simplicity.

  </details>

  **C implementation — source variants:** [mpack-platform.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-112) · [mpack-platform.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-116)

  Source: [mpack-platform.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-103) · [mpack-platform.h:1699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=en#line-1699) · [LMX adapter: document.lm2:2769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2769)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_259c0718e55d36e3).

  <a id="reading-method-capi_259c0718e55d36e3"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_break_hit_format`](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_dd858b6825ec94b2)

  **Call form `mpack_break_hit_format`:** variadic arguments require a finite typed specialization

  **C implementation:** [mpack-platform.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-47)

  Source: [mpack-platform.h:1701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=en#line-1701) · [LMX description: archives_mpack.lmx:100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=en#line-100)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_dd858b6825ec94b2).

  <a id="reading-method-capi_dd858b6825ec94b2"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L5717)

  Converts an MPack error to a string. This function returns an empty string when MPACK_DEBUG is not set.

  **Call shape [`mpack_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L5717):**

  ```lm2
  document.binary\mpack\mpack_error_to_string(input_error)
  ```

  **C implementation:** [mpack-common.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-28)

  Source: [mpack-common.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-174) · [LMX adapter: document.lm2:5711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5711) · [mpack-common.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-178) · [LMX adapter: document.lm2:5711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5711)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f23c0e829806d130).

  <a id="reading-method-capi_f23c0e829806d130"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\mpack_print_file_callback`](../../docs/core_catalog/bindings/document.lm2#L3486)

  **Call shape [`mpack_print_file_callback`](../../docs/core_catalog/bindings/document.lm2#L3486):**

  ```lm2
  document.binary\mpack\mpack_print_file_callback(input_context input_data input_count)
  ```

  **C implementation:** [mpack-common.c:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-745)

  Source: [mpack-common.h:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-736) · [LMX adapter: document.lm2:3478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3478)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fb9c78e4683bccee).

  <a id="reading-method-capi_fb9c78e4683bccee"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_print_flush`](../../docs/core_catalog/bindings/document.lm2#L6165)

  **Call shape [`mpack_print_flush`](../../docs/core_catalog/bindings/document.lm2#L6165):**

  ```lm2
  document.binary\mpack\mpack_print_flush(input_print)
  ```

  **C implementation:** [mpack-common.c:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-738)

  Source: [mpack-common.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-734) · [LMX adapter: document.lm2:6161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6161)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_fe2a7213dfc5307b).

  <a id="reading-method-capi_fe2a7213dfc5307b"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_str_check_no_null`](../../docs/core_catalog/bindings/document.lm2#L2978)

  Returns true if the given string has no null bytes.

  **Call shape [`mpack_str_check_no_null`](../../docs/core_catalog/bindings/document.lm2#L2978):**

  ```lm2
  document.binary\mpack\mpack_str_check_no_null(input_str input_bytes)
  ```

  **C implementation:** [mpack-common.c:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-699)

  Source: [mpack-common.h:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1174) · [LMX adapter: document.lm2:2970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2970) · [mpack-common.h:1177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1177) · [LMX adapter: document.lm2:2970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2970)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e929009c2c9d9af3).

  <a id="reading-method-capi_e929009c2c9d9af3"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\mpack_utf8_check`](../../docs/core_catalog/bindings/document.lm2#L2985)

  Returns true if the given UTF-8 string is valid.

  **Call shape [`mpack_utf8_check`](../../docs/core_catalog/bindings/document.lm2#L2985):**

  ```lm2
  document.binary\mpack\mpack_utf8_check(input_str input_bytes)
  ```

  **C implementation:** [mpack-common.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-691)

  Source: [mpack-common.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1164) · [LMX adapter: document.lm2:2970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2970) · [mpack-common.h:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1167) · [LMX adapter: document.lm2:2970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2970)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_bbbb000d8d92d23f).

  <a id="reading-method-capi_bbbb000d8d92d23f"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\mpack_utf8_check_no_null`](../../docs/core_catalog/bindings/document.lm2#L2992)

  Returns true if the given UTF-8 string is valid and contains no null characters.

  **Call shape [`mpack_utf8_check_no_null`](../../docs/core_catalog/bindings/document.lm2#L2992):**

  ```lm2
  document.binary\mpack\mpack_utf8_check_no_null(input_str input_bytes)
  ```

  **C implementation:** [mpack-common.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-695)

  Source: [mpack-common.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1169) · [LMX adapter: document.lm2:2970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2970) · [mpack-common.h:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1172) · [LMX adapter: document.lm2:2970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2970)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cb79da0415c2c689).

  <a id="reading-method-capi_cb79da0415c2c689"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\pb_default_field_callback`](../../docs/core_catalog/bindings/document.lm2#L8065)

  **Call shape [`pb_default_field_callback`](../../docs/core_catalog/bindings/document.lm2#L8065):**

  ```lm2
  document.binary\nanopb\pb_default_field_callback(input_istream input_ostream input_field)
  ```

  **C implementation:** [pb_common.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=en#line-300)

  Source: [pb.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb.h&lang=en#line-438) · [LMX adapter: document.lm2:8056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8056)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_3eab66be499737ff).

  <a id="reading-method-capi_3eab66be499737ff"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\pb_validate_utf8`](../../docs/core_catalog/bindings/document.lm2#L7797)

  Validate UTF-8 text string

  **Call shape [`pb_validate_utf8`](../../docs/core_catalog/bindings/document.lm2#L7797):**

  ```lm2
  document.binary\nanopb\pb_validate_utf8(input_s)
  ```

  <a id="worked-capi_a91b7bd7b30e865e"></a>
  **LMX example · `pb_validate_utf8`**

  Record the answer from `pb_validate_utf8` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool document.binary\nanopb\pb_validate_utf8(s)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [pb_common.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=en#line-334)

  Source: [pb_common.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-40) · [LMX adapter: document.lm2:7791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7791) · [pb_common.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-41) · [LMX adapter: document.lm2:7791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7791)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_a91b7bd7b30e865e).

  <a id="reading-method-capi_a91b7bd7b30e865e"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\qcbor_err_to_str`](../../docs/core_catalog/bindings/document.lm2#L8660)

  Get string describing an error code.

  **Result:** NULL-terminated string describing error or "Unidentified
  error" if the error is not known.

  This is not thread-safe because it uses a static buffer
  for formatting, but this is only a diagnostic and the only
  consequence is the wrong description.

  **Call shape [`qcbor_err_to_str`](../../docs/core_catalog/bindings/document.lm2#L8660):**

  ```lm2
  document.binary\qcbor\qcbor_err_to_str(input_uErr)
  ```

  **C implementation:** [qcbor_err_to_str.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_err_to_str.c&lang=en#line-22)

  Source: [qcbor_common.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_common.h&lang=en#line-570) · [LMX adapter: document.lm2:8651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8651) · [qcbor_common.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_common.h&lang=en#line-583) · [LMX adapter: document.lm2:8651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8651)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_613a46034d7a217c).

  <a id="reading-method-capi_613a46034d7a217c"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

<a id="example-capi_08f8746b69de6589"></a>
### LMX example · `cmp_mp_version`

A peer uses revision 5 of the MessagePack format. Check which revision CMP supports.

```lm2
MessagePackRevision:
    return: uint32_t
    run:
        return: document.binary\cmp\cmp_mp_version()
```

The function returns 5. This is the format revision. CMP releases have their own numbering.

[`cmp_mp_version`](../../docs/core_catalog/bindings/help/archives_cmp.md#method-capi_08f8746b69de6589) · [Reference inputs](../../docs/core_catalog/bindings/archives_cmp.help.lm2#L41) · [Call check](../../docs/core_catalog/bindings/archives_cmp.help.lm2#L53)

**Practical examples**

- [Write and read a MessagePack array](../../docs/core_catalog/bindings/help/archives_cmp.md#scenario-more_data_cmp_messagepack)

<a id="purpose-trees"></a>
## Trees and traversal

MPack can parse a message into a tree and expose its root for traversal. The tree owns its state; retain source bytes as required by the chosen loading method.

| Arguments | Meaning and use |
| --- | --- |
| `tree`, `iter`, `pUOutBuf` | Encoding/decoding context, reader/writer or traversal position. Continue each object with operations for the format in which it was created. |
| `data`, `length`, `max_bytes`, `max_message_size`, `max_message_nodes`, `node_pool`, `node_pool_count` | Input/output storage with its length; MPack limits bound message size and node count, while node_pool supplies preallocated nodes. |
| `context`, `error`, `filename`, `read`, `read_fn`, `error_fn`, `teardown`, `stdfile` | I/O, error and teardown callbacks with user context; close_when_done controls closure of the supplied file stream. |

- [`document.binary\UsefulOutBuf_Advance`](../../docs/core_catalog/bindings/document.lm2#L13721)

  Advance the amount output assuming it was written by the caller.

  **Call shape [`UsefulOutBuf_Advance`](../../docs/core_catalog/bindings/document.lm2#L13721):**

  ```lm2
  document.binary\qcbor\UsefulOutBuf_Advance(input_pUOutBuf input_uAmount)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public function for advancing data length. See qcbor/UsefulBuf.h

  </details>

  **C implementation:** [UsefulBuf.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-329)

  Source: [UsefulBuf.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=en#line-326) · [UsefulBuf.h:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=en#line-1343) · [LMX adapter: document.lm2:13712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-13712)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_qcbor.md#method-capi_158568affc2b0550).

  <a id="reading-method-capi_158568affc2b0550"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_track_peek_element`](../../docs/core_catalog/bindings/document.lm2#L4889)

  **Call shape [`mpack_track_peek_element`](../../docs/core_catalog/bindings/document.lm2#L4889):**

  ```lm2
  document.binary\mpack\mpack_track_peek_element(input_track input_read)
  ```

  **C implementation:** [mpack-common.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-483)

  Source: [mpack-common.h:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1145) · [LMX adapter: document.lm2:4876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4876)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_85e623e5fbcb75d3).

  <a id="reading-method-capi_85e623e5fbcb75d3"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_tree_context`](../../docs/core_catalog/bindings/document.lm2#L6645)

  Returns the custom context for tree callbacks.

  **Call shape [`mpack_tree_context`](../../docs/core_catalog/bindings/document.lm2#L6645):**

  ```lm2
  document.binary\mpack\mpack_tree_context(input_tree)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: mpack_tree_set_context
  see: mpack_tree_init_stream

  </details>

  **Implementation in header:** [mpack-node.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-549) · [LMX adapter: document.lm2:6639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6639)

  Source: [mpack-node.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-543) · [LMX adapter: document.lm2:6639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6639) · [mpack-node.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-549) · [LMX adapter: document.lm2:6639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6639)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ea234ce4878c7653).

  <a id="reading-method-capi_ea234ce4878c7653"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\mpack_tree_destroy`](../../docs/core_catalog/bindings/document.lm2#L6599)

  Destroys the tree.

  **Call shape [`mpack_tree_destroy`](../../docs/core_catalog/bindings/document.lm2#L6599):**

  ```lm2
  document.binary\mpack\mpack_tree_destroy(input_tree)
  ```

  **C implementation:** [mpack-node.c:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1218)

  Source: [mpack-node.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-526) · [LMX adapter: document.lm2:6593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6593) · [mpack-node.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-529) · [LMX adapter: document.lm2:6593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6593)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d82bd3f9b9389285).

  <a id="reading-method-capi_d82bd3f9b9389285"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\mpack_tree_error`](../../docs/core_catalog/bindings/document.lm2#L6605)

  Returns the error state of the tree.

  **Call shape [`mpack_tree_error`](../../docs/core_catalog/bindings/document.lm2#L6605):**

  ```lm2
  document.binary\mpack\mpack_tree_error(input_tree)
  ```

  **Implementation in header:** [mpack-node.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-508) · [LMX adapter: document.lm2:6593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6593)

  Source: [mpack-node.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-505) · [LMX adapter: document.lm2:6593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6593) · [mpack-node.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-508) · [LMX adapter: document.lm2:6593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6593)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4ff9db1471756334).

  <a id="reading-method-capi_4ff9db1471756334"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_tree_flag_error`](../../docs/core_catalog/bindings/document.lm2#L4984)

  Places the tree in the given error state, calling the error callback if one is set.

  **Call shape [`mpack_tree_flag_error`](../../docs/core_catalog/bindings/document.lm2#L4984):**

  ```lm2
  document.binary\mpack\mpack_tree_flag_error(input_tree input_error)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This allows you to externally flag errors, for example if you are validating
  data as you read it.

  If the tree is already in an error state, this call is ignored and no
  error callback is called.

  </details>

  **C implementation:** [mpack-node.c:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1233)

  Source: [mpack-node.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-583) · [LMX adapter: document.lm2:4977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4977) · [mpack-node.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-593) · [LMX adapter: document.lm2:4977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4977)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_8e68a095e8fb8e30).

  <a id="reading-method-capi_8e68a095e8fb8e30"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_tree_init`](../../docs/core_catalog/bindings/document.lm2#L4924)

  Deprecated.

  **Call shape [`mpack_tree_init`](../../docs/core_catalog/bindings/document.lm2#L4924):**

  ```lm2
  document.binary\mpack\mpack_tree_init(input_tree input_data input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Renamed to mpack_tree_init_data().

  </details>

  **Implementation in header:** [mpack-node.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-325) · [LMX adapter: document.lm2:4915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4915)

  Source: [mpack-node.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-320) · [LMX adapter: document.lm2:4915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4915) · [mpack-node.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-325) · [LMX adapter: document.lm2:4915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4915)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b5f4785bd744c09f).

  <a id="reading-method-capi_b5f4785bd744c09f"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_tree_init_data`](../../docs/core_catalog/bindings/document.lm2#L4932)

  Initializes a tree parser with the given data.

  **Call shape [`mpack_tree_init_data`](../../docs/core_catalog/bindings/document.lm2#L4932):**

  ```lm2
  document.binary\mpack\mpack_tree_init_data(input_tree input_data input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Configure the tree if desired, then call mpack_tree_parse() to parse it. The
  tree will allocate pages of nodes as needed and will free them when
  destroyed.

  The tree must be destroyed with mpack_tree_destroy().

  Any string or blob data types reference the original data, so the given data
  pointer must remain valid until after the tree is destroyed.

  </details>

  **C implementation:** [mpack-node.c:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1019)

  Source: [mpack-node.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-306) · [LMX adapter: document.lm2:4915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4915) · [mpack-node.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-318) · [LMX adapter: document.lm2:4915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4915)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b9db04ab02eec767).

  <a id="reading-method-capi_b9db04ab02eec767"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_tree_init_error`](../../docs/core_catalog/bindings/document.lm2#L4992)

  Initializes an MPack tree directly into an error state. Use this if you are writing a wrapper to another <tt>mpack_tree_init*()</tt> function which can fail its setup.

  **Call shape [`mpack_tree_init_error`](../../docs/core_catalog/bindings/document.lm2#L4992):**

  ```lm2
  document.binary\mpack\mpack_tree_init_error(input_tree input_error)
  ```

  **C implementation:** [mpack-node.c:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1063)

  Source: [mpack-node.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-374) · [LMX adapter: document.lm2:4977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4977) · [mpack-node.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-379) · [LMX adapter: document.lm2:4977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4977)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_ed9fb60c06aea73e).

  <a id="reading-method-capi_ed9fb60c06aea73e"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_tree_init_file`](../../docs/core_catalog/bindings/document.lm2#L4945)

  Deprecated.

  **Call shape [`mpack_tree_init_file`](../../docs/core_catalog/bindings/document.lm2#L4945):**

  ```lm2
  document.binary\mpack\mpack_tree_init_file(input_tree input_filename input_max_bytes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Renamed to mpack_tree_init_filename().

  </details>

  **Implementation in header:** [mpack-node.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-400) · [LMX adapter: document.lm2:4936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4936)

  Source: [mpack-node.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-395) · [LMX adapter: document.lm2:4936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4936) · [mpack-node.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-400) · [LMX adapter: document.lm2:4936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4936)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_89b5ec8723c3ebc8).

  <a id="reading-method-capi_89b5ec8723c3ebc8"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_tree_init_filename`](../../docs/core_catalog/bindings/document.lm2#L4954)

  Initializes a tree to parse the given file. The tree must be destroyed with mpack_tree_destroy(), even if parsing fails.

  **Call shape [`mpack_tree_init_filename`](../../docs/core_catalog/bindings/document.lm2#L4954):**

  ```lm2
  document.binary\mpack\mpack_tree_init_filename(input_tree input_filename input_max_bytes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The file is opened, loaded fully into memory, and closed before this call
  returns.

  </details>

  **C implementation:** [mpack-node.c:1203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1203)

  Source: [mpack-node.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-382) · [LMX adapter: document.lm2:4936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4936) · [mpack-node.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-393) · [LMX adapter: document.lm2:4936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4936)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_e000073b4aad11ac).

  <a id="reading-method-capi_e000073b4aad11ac"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_tree_init_pool`](../../docs/core_catalog/bindings/document.lm2#L4972)

  Initializes a tree parser with the given data, using the given node data pool to store the results.

  **Call shape [`mpack_tree_init_pool`](../../docs/core_catalog/bindings/document.lm2#L4972):**

  ```lm2
  document.binary\mpack\mpack_tree_init_pool(input_tree input_data input_length input_node_pool input_node_pool_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Configure the tree if desired, then call mpack_tree_parse() to parse it.

  If the data does not fit in the pool, `mpack_error_too_big` will be flagged
  on the tree.

  The tree must be destroyed with mpack_tree_destroy(), even if parsing fails.

  </details>

  **C implementation:** [mpack-node.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1039)

  Source: [mpack-node.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-360) · [LMX adapter: document.lm2:4959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4959) · [mpack-node.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-371) · [LMX adapter: document.lm2:4959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4959)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_93e2e3aadc3dcf0d).

  <a id="reading-method-capi_93e2e3aadc3dcf0d"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_tree_init_stdfile`](../../docs/core_catalog/bindings/document.lm2#L5063)

  Initializes a tree to parse the given libc FILE. This can be used to read from stdin, or from a file opened separately.

  **Call shape [`mpack_tree_init_stdfile`](../../docs/core_catalog/bindings/document.lm2#L5063):**

  ```lm2
  document.binary\mpack\mpack_tree_init_stdfile(input_tree input_stdfile input_max_bytes input_close_when_done)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The tree must be destroyed with mpack_tree_destroy(), even if parsing fails.

  The FILE is fully loaded fully into memory (and closed if requested) before
  this call returns.

  warning: The tree will read all data in the FILE before parsing it. If this
  is used on stdin, the parser will block until it is closed, even if
  a complete message has been written to it!

  </details>

  **C implementation:** [mpack-node.c:1193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1193)

  Source: [mpack-node.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-404) · [LMX adapter: document.lm2:5050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5050) · [mpack-node.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-424) · [LMX adapter: document.lm2:5050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5050)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_4e18b47ce8fa9e08).

  <a id="reading-method-capi_4e18b47ce8fa9e08"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_tree_init_stream`](../../docs/core_catalog/bindings/document.lm2#L5021)

  Initializes a tree parser from an unbounded stream, or a stream of unknown length.

  **Call shape [`mpack_tree_init_stream`](../../docs/core_catalog/bindings/document.lm2#L5021):**

  ```lm2
  document.binary\mpack\mpack_tree_init_stream(input_tree input_read_fn input_context input_max_message_size input_max_message_nodes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The parser can be used to read a single message from a stream of unknown
  length, or multiple messages from an unbounded stream, allowing it to
  be used for RPC communication. Call `mpack_tree_parse`() to parse
  a message from a blocking stream, or `mpack_tree_try_parse`() for a
  non-blocking stream.

  The stream will use a growable internal buffer to store the most recent
  message, as well as allocated pages of nodes for the parse tree.

  Maximum allowances for message size and node count must be specified in this
  function (since the stream is unbounded.) They can be changed later with
  mpack_tree_set_limits().

  mpack_node_data_t for the size of nodes.

  see: mpack_tree_read_t
  see: mpack_reader_context()

  </details>

  **C implementation:** [mpack-node.c:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1072)

  Source: [mpack-node.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-329) · [LMX adapter: document.lm2:5009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5009) · [mpack-node.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-356) · [LMX adapter: document.lm2:5009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5009)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_2428ea94225aa229).

  <a id="reading-method-capi_2428ea94225aa229"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\mpack_tree_parse`](../../docs/core_catalog/bindings/document.lm2#L6664)

  Parses a MessagePack message into a tree of immutable nodes.

  **Call shape [`mpack_tree_parse`](../../docs/core_catalog/bindings/document.lm2#L6664):**

  ```lm2
  document.binary\mpack\mpack_tree_parse(input_tree)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If successful, the root node will be available under `mpack_tree_root`().
  If not, an appropriate error will be flagged.

  This can be called repeatedly to parse a series of messages from a data
  source. When this is called, all previous nodes from this tree and their
  contents (including the root node) are invalidated.

  If this is called with a stream (see `mpack_tree_init_stream`()), the
  stream must block until data is available. (Otherwise, if this is called on
  a non-blocking stream, parsing will fail with `mpack_error_io` when the
  fill function returns 0.)

  There is no way to recover a tree in an error state. It must be destroyed.

  </details>

  **C implementation:** [mpack-node.c:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-939)

  Source: [mpack-node.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-453) · [LMX adapter: document.lm2:6659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6659) · [mpack-node.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-470) · [LMX adapter: document.lm2:6659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6659)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_eef4ec5a7dc3f07d).

  <a id="reading-method-capi_eef4ec5a7dc3f07d"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_tree_root`](../../docs/core_catalog/bindings/document.lm2#L6625)

  Returns the root node of the tree, if the tree is not in an error state. Returns a nil node otherwise.

  **Call shape [`mpack_tree_root`](../../docs/core_catalog/bindings/document.lm2#L6625):**

  ```lm2
  document.binary\mpack\mpack_tree_root(input_tree)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mpack_tree_parse() was never called, the tree will assert.

  Tree functions

  warning: You must call mpack_tree_parse() before calling this. If

  </details>

  **C implementation:** [mpack-node.c:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-993)

  Source: [mpack-node.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-989) · [mpack-node.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-496) · [LMX adapter: document.lm2:6609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6609)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_f8e99d1f938a5226).

  <a id="reading-method-capi_f8e99d1f938a5226"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_tree_set_context`](../../docs/core_catalog/bindings/document.lm2#L5045)

  Sets the custom pointer to pass to the tree callbacks, such as teardown.

  **Call shape [`mpack_tree_set_context`](../../docs/core_catalog/bindings/document.lm2#L5045):**

  ```lm2
  document.binary\mpack\mpack_tree_set_context(input_tree input_context)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: mpack_reader_context()

  </details>

  **Implementation in header:** [mpack-node.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-539) · [LMX adapter: document.lm2:5038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5038)

  Source: [mpack-node.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-531) · [LMX adapter: document.lm2:5038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5038) · [mpack-node.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-539) · [LMX adapter: document.lm2:5038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5038)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_c805ded352b63f2f).

  <a id="reading-method-capi_c805ded352b63f2f"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`document.binary\mpack_tree_set_error_handler`](../../docs/core_catalog/bindings/document.lm2#L5004)

  Sets the error function to call when an error is flagged on the tree.

  **Call shape [`mpack_tree_set_error_handler`](../../docs/core_catalog/bindings/document.lm2#L5004):**

  ```lm2
  document.binary\mpack\mpack_tree_set_error_handler(input_tree input_error_fn)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This should normally be used with mpack_tree_set_context() to register
  a custom pointer to pass to the error function.

  See the definition of mpack_tree_error_t for more information about
  what you can do from an error callback.

  see: mpack_tree_error_t

  </details>

  **Implementation in header:** [mpack-node.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-566) · [LMX adapter: document.lm2:4997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4997)

  Source: [mpack-node.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-553) · [LMX adapter: document.lm2:4997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4997) · [mpack-node.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-566) · [LMX adapter: document.lm2:4997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4997)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_7c545f350576b7e9).

  <a id="reading-method-capi_7c545f350576b7e9"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_tree_set_limits`](../../docs/core_catalog/bindings/document.lm2#L5090)

  Sets the maximum byte size and maximum number of nodes allowed per message.

  **Call shape [`mpack_tree_set_limits`](../../docs/core_catalog/bindings/document.lm2#L5090):**

  ```lm2
  document.binary\mpack\mpack_tree_set_limits(input_tree input_max_message_size input_max_message_nodes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The default is SIZE_MAX (no limit) unless `mpack_tree_init_stream`() is
  called (where maximums are required.)

  If a pool of nodes is used, the node limit is the lesser of this limit and
  the pool size.

  mpack_node_data_t for the size of nodes.

  </details>

  **C implementation:** [mpack-node.c:1089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1089)

  Source: [mpack-node.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-436) · [LMX adapter: document.lm2:5082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5082) · [mpack-node.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-450) · [LMX adapter: document.lm2:5082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5082)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_cffb990a5e1d2993).

  <a id="reading-method-capi_cffb990a5e1d2993"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_tree_set_teardown`](../../docs/core_catalog/bindings/document.lm2#L5033)

  Sets the teardown function to call when the tree is destroyed.

  **Call shape [`mpack_tree_set_teardown`](../../docs/core_catalog/bindings/document.lm2#L5033):**

  ```lm2
  document.binary\mpack\mpack_tree_set_teardown(input_tree input_teardown)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This should normally be used with mpack_tree_set_context() to register
  a custom pointer to pass to the teardown function.

  </details>

  **Implementation in header:** [mpack-node.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-579) · [LMX adapter: document.lm2:5026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5026)

  Source: [mpack-node.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-570) · [LMX adapter: document.lm2:5026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5026) · [mpack-node.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-579) · [LMX adapter: document.lm2:5026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5026)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_c2bc267336e27c1a).

  <a id="reading-method-capi_c2bc267336e27c1a"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_tree_size`](../../docs/core_catalog/bindings/document.lm2#L6655)

  Returns the size in bytes of the current parsed message.

  **Call shape [`mpack_tree_size`](../../docs/core_catalog/bindings/document.lm2#L6655):**

  ```lm2
  document.binary\mpack\mpack_tree_size(input_tree)
  ```

  <a id="worked-capi_a5ac14d4475c244a"></a>
  **LMX example · `mpack_tree_size`**

  Compare the result of `mpack_tree_size` with a threshold of 16, including the boundary.

  ```lm2
  measured :size_t document.binary\mpack\mpack_tree_size(tree)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  If there is something in the buffer after the MessagePack object, this can
  be used to find it.

  This is zero if an error occurred during tree parsing (since the
  portion of the data that the first complete object occupies cannot
  be determined if the data is invalid or corrupted.)

  </details>

  **Implementation in header:** [mpack-node.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-522) · [LMX adapter: document.lm2:6649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6649)

  Source: [mpack-node.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-512) · [LMX adapter: document.lm2:6649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6649) · [mpack-node.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-522) · [LMX adapter: document.lm2:6649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6649)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_a5ac14d4475c244a).

  <a id="reading-method-capi_a5ac14d4475c244a"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\mpack_tree_try_parse`](../../docs/core_catalog/bindings/document.lm2#L6635)

  Attempts to parse a MessagePack message from a non-blocking stream into a tree of immutable nodes.

  **Call shape [`mpack_tree_try_parse`](../../docs/core_catalog/bindings/document.lm2#L6635):**

  ```lm2
  document.binary\mpack\mpack_tree_try_parse(input_tree)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A non-blocking read function must have been passed to the tree in
  mpack_tree_init_stream().

  If this returns true, a message is available under
  mpack_tree_root(). The tree nodes and data will be valid until
  the next time a parse is started.

  If this returns false, no message is available, because either not enough
  data is available yet or an error has occurred. You must check the tree for
  errors whenever this returns false. If there is no error, you should try
  again later when more data is available. (You will want to select()/poll()
  on the underlying socket or use some other asynchronous mechanism to
  determine when it has data.)

  There is no way to recover a tree in an error state. It must be destroyed.

  see: mpack_tree_init_stream()

  </details>

  **C implementation:** [mpack-node.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-970)

  Source: [mpack-node.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-472) · [LMX adapter: document.lm2:6629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6629) · [mpack-node.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-494) · [LMX adapter: document.lm2:6629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6629)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_b06c3d134583060c).

  <a id="reading-method-capi_b06c3d134583060c"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\pb_field_iter_begin`](../../docs/core_catalog/bindings/document.lm2#L7886)

  Initialize the field iterator structure to beginning. Returns false if the message type is empty.

  **Call shape [`pb_field_iter_begin`](../../docs/core_catalog/bindings/document.lm2#L7886):**

  ```lm2
  document.binary\nanopb\pb_field_iter_begin(input_iter input_desc input_message)
  ```

  **C implementation:** [pb_common.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=en#line-156)

  Source: [pb_common.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-14) · [LMX adapter: document.lm2:7875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7875) · [pb_common.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-16) · [LMX adapter: document.lm2:7875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7875)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_eb471c4867fb7323).

  <a id="reading-method-capi_eb471c4867fb7323"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\pb_field_iter_begin_const`](../../docs/core_catalog/bindings/document.lm2#L7870)

  Same as pb_field_iter_begin(), but for const message pointer. Note that the pointers in pb_field_iter_t will be non-const but shouldn't be written to when using these functions.

  **Call shape [`pb_field_iter_begin_const`](../../docs/core_catalog/bindings/document.lm2#L7870):**

  ```lm2
  document.binary\nanopb\pb_field_iter_begin_const(input_iter input_desc input_message)
  ```

  **C implementation:** [pb_common.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=en#line-290)

  Source: [pb_common.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-21) · [LMX adapter: document.lm2:7858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7858) · [pb_common.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-24) · [LMX adapter: document.lm2:7858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7858)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_b893e321c12cd883).

  <a id="reading-method-capi_b893e321c12cd883"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\pb_field_iter_begin_extension`](../../docs/core_catalog/bindings/document.lm2#L7901)

  Get a field iterator for extension field.

  **Call shape [`pb_field_iter_begin_extension`](../../docs/core_catalog/bindings/document.lm2#L7901):**

  ```lm2
  document.binary\nanopb\pb_field_iter_begin_extension(input_iter input_extension)
  ```

  **C implementation:** [pb_common.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=en#line-166)

  Source: [pb_common.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-18) · [LMX adapter: document.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7891) · [pb_common.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-19) · [LMX adapter: document.lm2:7891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7891)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_578b259e10b59f75).

  <a id="reading-method-capi_578b259e10b59f75"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\pb_field_iter_begin_extension_const`](../../docs/core_catalog/bindings/document.lm2#L7853)

  **Call shape [`pb_field_iter_begin_extension_const`](../../docs/core_catalog/bindings/document.lm2#L7853):**

  ```lm2
  document.binary\nanopb\pb_field_iter_begin_extension_const(input_iter input_extension)
  ```

  **C implementation:** [pb_common.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=en#line-295)

  Source: [pb_common.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-25) · [LMX adapter: document.lm2:7844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7844)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_3eb6e85baedeaa3d).

  <a id="reading-method-capi_3eb6e85baedeaa3d"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\pb_field_iter_find`](../../docs/core_catalog/bindings/document.lm2#L7915)

  Advance the iterator until it points at a field with the given tag. Returns false if no such field exists.

  **Call shape [`pb_field_iter_find`](../../docs/core_catalog/bindings/document.lm2#L7915):**

  ```lm2
  document.binary\nanopb\pb_field_iter_find(input_iter input_tag)
  ```

  **C implementation:** [pb_common.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=en#line-195)

  Source: [pb_common.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-31) · [LMX adapter: document.lm2:7906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7906) · [pb_common.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-33) · [LMX adapter: document.lm2:7906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7906)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_9b9ee467dc069452).

  <a id="reading-method-capi_9b9ee467dc069452"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\pb_field_iter_find_extension`](../../docs/core_catalog/bindings/document.lm2#L8323)

  Find a field with type PB_LTYPE_EXTENSION, or return false if not found. There can be only one extension range field per message.

  **Call shape [`pb_field_iter_find_extension`](../../docs/core_catalog/bindings/document.lm2#L8323):**

  ```lm2
  document.binary\nanopb\pb_field_iter_find_extension(input_iter)
  ```

  **C implementation:** [pb_common.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=en#line-246)

  Source: [pb_common.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-35) · [LMX adapter: document.lm2:8315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8315) · [pb_common.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-37) · [LMX adapter: document.lm2:8315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8315)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_0ce51e3e884ffe94).

  <a id="reading-method-capi_0ce51e3e884ffe94"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

- [`document.binary\pb_field_iter_next`](../../docs/core_catalog/bindings/document.lm2#L8330)

  Advance the iterator to the next field. Returns false when the iterator wraps back to the first field.

  **Call shape [`pb_field_iter_next`](../../docs/core_catalog/bindings/document.lm2#L8330):**

  ```lm2
  document.binary\nanopb\pb_field_iter_next(input_iter)
  ```

  **C implementation:** [pb_common.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.c&lang=en#line-188)

  Source: [pb_common.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-27) · [LMX adapter: document.lm2:8315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8315) · [pb_common.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanopb%2Fpb_common.h&lang=en#line-29) · [LMX adapter: document.lm2:8315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-8315)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_nanopb.md#method-capi_b1fbdf1349b110c0).

  <a id="reading-method-capi_b1fbdf1349b110c0"></a>

  [Explore: How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en)

[All operator groups](../operators.en.md)
