# archives:mpack — method reference

Pinned source version: `v1.1.1`. License: MIT.

<a id="example"></a>
## LMX example · `mpack_tag_array_count`

Read an array header from MessagePack. Once the tag is known to describe an array, use it to count items before reading their values.

```lm2
HasThreeItems:
    @document\binary\mpack\mpack_tag_t: arrayTag
    return: int
    run:
        uint32_t: count := document\binary\mpack\mpack_tag_array_count(arrayTag)
        return: count = 3
```

Three items satisfy the check regardless of their sizes. A string tag requires a different accessor.

[`mpack_tag_array_count`](#method-capi_16462462601c975c)

## Practical examples

- [Preserve a zero byte in a binary value](#scenario-data_mpack_binary)
- [Write and read a MessagePack record](#scenario-data_mpack_record)

## Function examples

[`mpack_expect_array_or_nil`](#worked-capi_1e82a50ef8dea3e4) · [`mpack_expect_bool`](#worked-capi_f7b8a7cc8e78cdb5) · [`mpack_expect_map_or_nil`](#worked-capi_e6daeed1dae0a129) · [`mpack_node_bin_size`](#worked-capi_af3c39b2306fc97e)

[`mpack_read_bytes_alloc`](#worked-capi_a1ec6f051041eb91) · [`mpack_tag_bytes`](#worked-capi_11dc1d7811d71460) · [`mpack_tree_size`](#worked-capi_a5ac14d4475c244a) · [`mpack_writer_buffer_size`](#worked-capi_c65c200fe1e86757)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_fc6b05a21c9a44cf"></a>
## `mpack_assert_fail`

Implement this and define `MPACK_CUSTOM_ASSERT` to use a custom assertion function.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `message` | `const: @char` | Diagnostic message explaining the failed assertion or debug break. † |

```c
void mpack_assert_fail ( const char * message )
```

**Native result:** `void`.

**Call shape [`mpack_assert_fail`](../document.lm2#L2771):**

```lm2
document\binary\mpack\mpack_assert_fail(input_message)
```

<details>
<summary>Details from the library documentation</summary>

This function should not return. If it does, MPack will `abort`().

If you use C++, make sure you include `mpack.h` where you define
this to get the correct linkage (or define it  extern "C" .)

Asserts are only used when `MPACK_DEBUG` is enabled, and can be
triggered by bugs in MPack or bugs due to incorrect usage of MPack.

</details>

**C implementation:** [mpack-platform.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-59)

Source: [mpack-platform.h:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=en#line-891) · [LMX adapter: document.lm2:2766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2766) · [mpack-platform.h:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=en#line-903) · [LMX adapter: document.lm2:2766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2766)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_259c0718e55d36e3"></a>
## `mpack_break_hit`

If we have a custom assert handler, break wraps it by default. This allows users of MPack to only implement mpack_assert_fail() without having to worry about the difference between assert and break.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `message` | `const: @char` | Diagnostic message explaining the failed assertion or debug break. † |

```c
void mpack_break_hit ( const char * message )
```

**Native result:** `void`.

**Call shape [`mpack_break_hit`](../document.lm2#L2778):**

```lm2
document\binary\mpack\mpack_break_hit(input_message)
```

<details>
<summary>Details from the library documentation</summary>

MPACK_CUSTOM_BREAK is available to define a separate break handler
(which is needed by the unit test suite), but this is not offered in
mpack-config.h for simplicity.

</details>

**C implementation — source variants:** [mpack-platform.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-112) · [mpack-platform.c:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-116)

Source: [mpack-platform.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-103) · [mpack-platform.h:1699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=en#line-1699) · [LMX adapter: document.lm2:2766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2766)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_dd858b6825ec94b2"></a>
## `mpack_break_hit_format`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `format` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
void mpack_break_hit_format ( const char * format , ... )
```

**Native result:** `void`.

**Call form `mpack_break_hit_format`:** variadic arguments require a finite typed specialization

**C implementation:** [mpack-platform.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-47)

Source: [mpack-platform.h:1701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=en#line-1701) · [LMX description: archives_mpack.lmx:100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=en#line-100)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_7f5fd06cbe309516"></a>
## `mpack_build_array`

Starts building an array.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@struct_mpack_writer_t` | MessagePack writer and its encoding state. † |

```c
void mpack_build_array ( struct mpack_writer_t * writer )
```

**Native result:** `void`.

**Call shape [`mpack_build_array`](../document.lm2#L7052):**

```lm2
document\binary\mpack\mpack_build_array(input_writer)
```

<details>
<summary>Details from the library documentation</summary>

Elements must follow, and mpack_complete_array() must be called when done. The
number of elements is determined automatically.

If you know ahead of time the number of elements in the array, it is more
efficient to call mpack_start_array() instead, even if you are already
within another open build.

Builder containers can be nested within normal (known size) containers and
vice versa. You can call mpack_build_array(), then mpack_start_array()
inside it, then mpack_build_array() inside that, and so forth.

see: mpack_complete_array() to complete this array
see: mpack_start_array() if you already know the size of the array
see: mpack_build_map() for implementation details

</details>

**C implementation:** [mpack-writer.c:1815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1815)

Source: [mpack-writer.h:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-763) · [LMX adapter: document.lm2:7047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7047) · [mpack-writer.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-781) · [LMX adapter: document.lm2:7047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7047)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_67770a2733cdbc24"></a>
## `mpack_build_map`

Starts building a map.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@struct_mpack_writer_t` | MessagePack writer and its encoding state. † |

```c
void mpack_build_map ( struct mpack_writer_t * writer )
```

**Native result:** `void`.

**Call shape [`mpack_build_map`](../document.lm2#L7058):**

```lm2
document\binary\mpack\mpack_build_map(input_writer)
```

<details>
<summary>Details from the library documentation</summary>

An even number of elements must follow, and mpack_complete_map() must be
called when done. The number of elements is determined automatically.

If you know ahead of time the number of elements in the map, it is more
efficient to call mpack_start_map() instead, even if you are already within
another open build.

Builder containers can be nested within normal (known size) containers and
vice versa. You can call mpack_build_map(), then mpack_start_map() inside
it, then mpack_build_map() inside that, and so forth.

A writer in build mode diverts writes to a builder buffer that allocates as
needed. Once the last map or array being built is completed, the deferred
message is composed with computed array and map sizes into the writer.
Builder maps and arrays are encoded exactly the same as ordinary maps and
arrays in the final message.

This indirect encoding is costly, as it incurs at least an extra copy of all
data written within a builder (but not additional copies for nested
builders.) Expect a speed penalty of half or more.

A good strategy is to use this during early development when your messages
are constantly changing, and then closer to release when your message
formats have stabilized, replace all your build calls with start calls with
pre-computed sizes. Or don't, if you find the builder has little impact on
performance, because even with builders MPack is extremely fast.

note: When an array or map starts being built, nothing will be flushed
until it is completed. If you are building a large message that
does not fit in the output stream, you won't get an error about it
until everything is written.

see: mpack_complete_map() to complete this map
see: mpack_start_map() if you already know the size of the map

</details>

**C implementation:** [mpack-writer.c:1811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1811)

Source: [mpack-writer.h:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-783) · [LMX adapter: document.lm2:7047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7047) · [mpack-writer.h:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-821) · [LMX adapter: document.lm2:7047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7047)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_bdc3b3e486d7cbc8"></a>
## `mpack_builder_compound_pop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

```c
MPACK_INLINE void mpack_builder_compound_pop ( mpack_writer_t * writer )
```

**Native result:** `void`.

**Call shape [`mpack_builder_compound_pop`](../document.lm2#L6983):**

```lm2
document\binary\mpack\mpack_builder_compound_pop(input_writer)
```

**Implementation in header:** [mpack-writer.h:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-719) · [LMX adapter: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6979)

Source: [mpack-writer.h:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-719) · [LMX adapter: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6979)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_733a67333bb950fd"></a>
## `mpack_builder_compound_push`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

```c
MPACK_INLINE void mpack_builder_compound_push ( mpack_writer_t * writer )
```

**Native result:** `void`.

**Call shape [`mpack_builder_compound_push`](../document.lm2#L6988):**

```lm2
document\binary\mpack\mpack_builder_compound_push(input_writer)
```

**Implementation in header:** [mpack-writer.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-708) · [LMX adapter: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6979)

Source: [mpack-writer.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-708) · [LMX adapter: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6979)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2f54a3195e816cc1"></a>
## `mpack_complete_array`

Completes an array being built.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@struct_mpack_writer_t` | MessagePack writer and its encoding state. † |

```c
void mpack_complete_array ( struct mpack_writer_t * writer )
```

**Native result:** `void`.

**Call shape [`mpack_complete_array`](../document.lm2#L7064):**

```lm2
document\binary\mpack\mpack_complete_array(input_writer)
```

<details>
<summary>Details from the library documentation</summary>

see: mpack_build_array()

</details>

**C implementation:** [mpack-writer.c:1823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1823)

Source: [mpack-writer.h:823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-823) · [LMX adapter: document.lm2:7047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7047) · [mpack-writer.h:828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-828) · [LMX adapter: document.lm2:7047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7047)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2e869dc675c38adb"></a>
## `mpack_complete_map`

Completes a map being built.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@struct_mpack_writer_t` | MessagePack writer and its encoding state. † |

```c
void mpack_complete_map ( struct mpack_writer_t * writer )
```

**Native result:** `void`.

**Call shape [`mpack_complete_map`](../document.lm2#L7070):**

```lm2
document\binary\mpack\mpack_complete_map(input_writer)
```

<details>
<summary>Details from the library documentation</summary>

see: mpack_build_map()

</details>

**C implementation:** [mpack-writer.c:1819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1819)

Source: [mpack-writer.h:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-830) · [LMX adapter: document.lm2:7047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7047) · [mpack-writer.h:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-835) · [LMX adapter: document.lm2:7047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7047)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_46747a9af8028c51"></a>
## `mpack_discard`

Reads and discards the next object. This will read and discard all contained data as well if it is a compound type.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

```c
void mpack_discard ( mpack_reader_t * reader )
```

**Native result:** `void`.

**Call shape [`mpack_discard`](../document.lm2#L6685):**

```lm2
document\binary\mpack\mpack_discard(input_reader)
```

**C implementation:** [mpack-reader.c:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-991)

Source: [mpack-reader.h:813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-813) · [LMX adapter: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679) · [mpack-reader.h:817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-817) · [LMX adapter: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_b5547c56cca24bd5"></a>
## `mpack_done_array`

Finishes reading an array.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

```c
MPACK_INLINE void mpack_done_array ( mpack_reader_t * reader )
```

**Native result:** `void`.

**Call shape [`mpack_done_array`](../document.lm2#L6691):**

```lm2
document\binary\mpack\mpack_done_array(input_reader)
```

<details>
<summary>Details from the library documentation</summary>

This will track reads to ensure that the correct number of elements are read.

</details>

**Implementation in header:** [mpack-reader.h:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-761) · [LMX adapter: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679)

Source: [mpack-reader.h:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-756) · [LMX adapter: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679) · [mpack-reader.h:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-761) · [LMX adapter: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_76e486aef97526b1"></a>
## `mpack_done_bin`

mpack_done_bin(mpack_reader_t* reader)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

```c
MPACK_INLINE void mpack_done_bin ( mpack_reader_t * reader )
```

**Native result:** `void`.

**Call shape [`mpack_done_bin`](../document.lm2#L6697):**

```lm2
document\binary\mpack\mpack_done_bin(input_reader)
```

<details>
<summary>Details from the library documentation</summary>

Finishes reading a binary data blob.

This will track reads to ensure that the correct number of bytes are read.

</details>

**Implementation in header:** [mpack-reader.h:794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-794) · [LMX adapter: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679)

Source: [mpack-reader.h:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-787) · [LMX adapter: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679) · [mpack-reader.h:794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-794) · [LMX adapter: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_d9269ae8662241ac"></a>
## `mpack_done_ext`

mpack_done_ext(mpack_reader_t* reader)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

```c
MPACK_INLINE void mpack_done_ext ( mpack_reader_t * reader )
```

**Native result:** `void`.

**Call shape [`mpack_done_ext`](../document.lm2#L6703):**

```lm2
document\binary\mpack\mpack_done_ext(input_reader)
```

<details>
<summary>Details from the library documentation</summary>

Finishes reading an extended type binary data blob.

This will track reads to ensure that the correct number of bytes are read.

note: This requires `MPACK_EXTENSIONS`.

</details>

**Implementation in header:** [mpack-reader.h:808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-808) · [LMX adapter: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679)

Source: [mpack-reader.h:799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-799) · [LMX adapter: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679) · [mpack-reader.h:808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-808) · [LMX adapter: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_aa81a29cab74ad25"></a>
## `mpack_done_map`

mpack_done_map(mpack_reader_t* reader)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

```c
MPACK_INLINE void mpack_done_map ( mpack_reader_t * reader )
```

**Native result:** `void`.

**Call shape [`mpack_done_map`](../document.lm2#L6709):**

```lm2
document\binary\mpack\mpack_done_map(input_reader)
```

<details>
<summary>Details from the library documentation</summary>

Finishes reading a map.

This will track reads to ensure that the correct number of elements are read.

</details>

**Implementation in header:** [mpack-reader.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-772) · [LMX adapter: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679)

Source: [mpack-reader.h:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-765) · [LMX adapter: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679) · [mpack-reader.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-772) · [LMX adapter: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_8d5c5547070ece5b"></a>
## `mpack_done_str`

mpack_done_str(mpack_reader_t* reader)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

```c
MPACK_INLINE void mpack_done_str ( mpack_reader_t * reader )
```

**Native result:** `void`.

**Call shape [`mpack_done_str`](../document.lm2#L6715):**

```lm2
document\binary\mpack\mpack_done_str(input_reader)
```

<details>
<summary>Details from the library documentation</summary>

Finishes reading a string.

This will track reads to ensure that the correct number of bytes are read.

</details>

**Implementation in header:** [mpack-reader.h:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-783) · [LMX adapter: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679)

Source: [mpack-reader.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-776) · [LMX adapter: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679) · [mpack-reader.h:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-783) · [LMX adapter: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_90826e0023519bcc"></a>
## `mpack_done_type`

Finishes reading the given type.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `type` | `mpack_type_t` | MessagePack container or payload type whose open/close state is tracked. † |

```c
void mpack_done_type ( mpack_reader_t * reader , mpack_type_t type )
```

**Native result:** `void`.

**Call shape [`mpack_done_type`](../document.lm2#L4074):**

```lm2
document\binary\mpack\mpack_done_type(input_reader input_type)
```

<details>
<summary>Details from the library documentation</summary>

This will track reads to ensure that the correct number of elements
or bytes are read.

</details>

**C implementation:** [mpack-reader.c:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-1082)

**Implementation in header:** [mpack-reader.h:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-750) · [LMX adapter: document.lm2:4067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4067)

Source: [mpack-reader.h:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-742) · [LMX adapter: document.lm2:4067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4067) · [mpack-reader.h:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-748) · [LMX adapter: document.lm2:4067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4067)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_f23c0e829806d130"></a>
## `mpack_error_to_string`

Converts an MPack error to a string. This function returns an empty string when MPACK_DEBUG is not set.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `error` | `mpack_error_t` | MPack error code to describe or record in the object's error state. † |

**LMX result type:** `const: @char`.

```c
const char * mpack_error_to_string ( mpack_error_t error )
```

**Native result:** `const char *`.

**Call shape [`mpack_error_to_string`](../document.lm2#L5753):**

```lm2
document\binary\mpack\mpack_error_to_string(input_error)
```

**C implementation:** [mpack-common.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-28)

Source: [mpack-common.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-174) · [LMX adapter: document.lm2:5747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5747) · [mpack-common.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-178) · [LMX adapter: document.lm2:5747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5747)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:178 (mpack: mpack_error_to_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-178) · [LMX adapter: document.lm2:5747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5747)


<a id="method-capi_9f6760b4349cb649"></a>
## `mpack_expect_array`

Reads the start of an array, returning its element count.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `uint32_t`.

```c
uint32_t mpack_expect_array ( mpack_reader_t * reader )
```

**Native result:** `uint32_t`.

**Call shape [`mpack_expect_array`](../document.lm2#L6619):**

```lm2
document\binary\mpack\mpack_expect_array(input_reader)
```

<details>
<summary>Details from the library documentation</summary>

A number of values follow equal to the element count of the array.
mpack_done_array() must be called once all elements have been read.

warning: This call is dangerous! It does not have a size limit, and it
does not have any way of checking whether there is enough data in the
message (since the data could be coming from a stream.) When looping
through the array's contents, you must check for errors on each iteration
of the loop. Otherwise an attacker could craft a message declaring an array
of a billion elements which would throw your parsing code into an
infinite loop! You should strongly consider using mpack_expect_array_max()
with a safe maximum size instead.

</details>

**C implementation:** [mpack-expect.c:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-411)

Source: [mpack-expect.h:758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-758) · [LMX adapter: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6613) · [mpack-expect.h:773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-773) · [LMX adapter: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6613)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:773 (mpack: mpack_expect_array)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-773) · [LMX adapter: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6613)


<a id="method-capi_7ef73a778685a783"></a>
## `mpack_expect_array_alloc_impl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `element_size` | `size_t` | Size in bytes of one C element in the allocated array. † |
| `max_count` | `uint32_t` | Largest accepted number of array elements. † |
| `out_count` | `@uint32_t` | Receives the decoded number of array elements; the nil variant reports no container contents. † |
| `allow_nil` | `native_bool` | Whether a MessagePack nil is accepted in place of an array. † |

**LMX result type:** `@`.

```c
void * mpack_expect_array_alloc_impl ( mpack_reader_t * reader , size_t element_size , uint32_t max_count , uint32_t * out_count , bool allow_nil )
```

**Native result:** `void *`.

**Call shape [`mpack_expect_array_alloc_impl`](../document.lm2#L4568):**

```lm2
document\binary\mpack\mpack_expect_array_alloc_impl(input_reader input_element_size input_max_count input_out_count input_allow_nil)
```

**C implementation:** [mpack-expect.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-454)

Source: [mpack-expect.h:912](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-912) · [LMX adapter: document.lm2:4554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4554) · [mpack-expect.h:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-914) · [LMX adapter: document.lm2:4554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4554)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:914 (mpack: mpack_expect_array_alloc_impl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-914) · [LMX adapter: document.lm2:4554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4554)


<a id="method-capi_d2dfe3f11d0f4cc4"></a>
## `mpack_expect_array_match`

Reads the start of an array of the exact size given.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `count` | `uint32_t` | Number of array elements declared or required for this MessagePack container. † |

```c
void mpack_expect_array_match ( mpack_reader_t * reader , uint32_t count )
```

**Native result:** `void`.

**Call shape [`mpack_expect_array_match`](../document.lm2#L4621):**

```lm2
document\binary\mpack\mpack_expect_array_match(input_reader input_count)
```

<details>
<summary>Details from the library documentation</summary>

A number of values follow equal to the element count of the array.
mpack_done_array() must be called once all elements have been read.

mpack_error_type if the value is not an array or if its size does
not match the given count.

</details>

**C implementation:** [mpack-expect.c:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-419)

Source: [mpack-expect.h:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-805) · [LMX adapter: document.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4614) · [mpack-expect.h:814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-814) · [LMX adapter: document.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4614)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:814 (mpack: mpack_expect_array_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-814) · [LMX adapter: document.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4614)


<a id="method-capi_6da1293e72cb83a7"></a>
## `mpack_expect_array_max`

Reads the start of an array with a number of elements at most `max_count`, returning its element count.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `max_count` | `uint32_t` | Largest accepted number of array elements. † |

**LMX result type:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_expect_array_max ( mpack_reader_t * reader , uint32_t max_count )
```

**Native result:** `uint32_t`.

**Call shape [`mpack_expect_array_max`](../document.lm2#L4655):**

```lm2
document\binary\mpack\mpack_expect_array_max(input_reader input_max_count)
```

<details>
<summary>Details from the library documentation</summary>

A number of values follow equal to the element count of the array.
mpack_done_array() must be called once all elements have been read.

Zero is returned if an error occurs.

mpack_error_type if the value is not an array or if its size is
greater than max_count.

</details>

**Implementation in header:** [mpack-expect.h:801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-801) · [LMX adapter: document.lm2:4647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4647)

Source: [mpack-expect.h:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-789) · [LMX adapter: document.lm2:4647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4647) · [mpack-expect.h:801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-801) · [LMX adapter: document.lm2:4647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4647)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:801 (mpack: mpack_expect_array_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-801) · [LMX adapter: document.lm2:4647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4647)


<a id="method-capi_fb47e23f4183e06d"></a>
## `mpack_expect_array_max_or_nil`

Reads a nil node or the start of an array with a number of elements at most max_count, returning whether an array was read and placing its number of key/value pairs in count.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `max_count` | `uint32_t` | Largest accepted number of array elements. † |
| `count` | `@uint32_t` | Receives the decoded number of array elements; the nil variant reports no container contents. † |

**LMX result type:** `native_bool`.

```c
bool mpack_expect_array_max_or_nil ( mpack_reader_t * reader , uint32_t max_count , uint32_t * count )
```

**Result:** `true` if an array was read successfully; `false` if nil was read
or an error occurred.

**Call shape [`mpack_expect_array_max_or_nil`](../document.lm2#L4714):**

```lm2
document\binary\mpack\mpack_expect_array_max_or_nil(input_reader input_max_count input_count)
```

<details>
<summary>Details from the library documentation</summary>

If an array was read, a number of values follow equal to the element count
of the array. `mpack_done_array`() should also be called once all elements
have been read (only if an array was read.)

mpack_error_type if the value is not a nil or array.

</details>

**C implementation:** [mpack-expect.c:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-441)

Source: [mpack-expect.h:839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-839) · [LMX adapter: document.lm2:4701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4701) · [mpack-expect.h:852](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-852) · [LMX adapter: document.lm2:4701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4701)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:852 (mpack: mpack_expect_array_max_or_nil)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-852) · [LMX adapter: document.lm2:4701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4701)


<a id="method-capi_1e82a50ef8dea3e4"></a>
## `mpack_expect_array_or_nil`

Reads a nil node or the start of an array, returning whether an array was read and placing its number of elements in count.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `count` | `@uint32_t` | Receives the decoded number of array elements; the nil variant reports no container contents. † |

**LMX result type:** `native_bool`.

```c
bool mpack_expect_array_or_nil ( mpack_reader_t * reader , uint32_t * count )
```

**Result:** `true` if an array was read successfully; `false` if nil was read
or an error occurred.

**Call shape [`mpack_expect_array_or_nil`](../document.lm2#L4380):**

```lm2
document\binary\mpack\mpack_expect_array_or_nil(input_reader input_count)
```

<a id="worked-capi_1e82a50ef8dea3e4"></a>
**LMX example · `mpack_expect_array_or_nil`**

Record the answer from `mpack_expect_array_or_nil` and count true results.

```lm2
int: matches := 0
native_bool: flag := document\binary\mpack\mpack_expect_array_or_nil(reader count)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

<details>
<summary>Details from the library documentation</summary>

If an array was read, a number of values follow equal to the element count
of the array. `mpack_done_array`() should also be called once all elements
have been read (only if an array was read.)

mpack_error_type if the value is not a nil or array.

warning: This call is dangerous! It does not have a size limit, and it
does not have any way of checking whether there is enough data in the
message (since the data could be coming from a stream.) When looping
through the array's contents, you must check for errors on each iteration
of the loop. Otherwise an attacker could craft a message declaring an array
of a billion elements which would throw your parsing code into an
infinite loop! You should strongly consider using mpack_expect_array_max_or_nil()
with a safe maximum size instead.

</details>

**C implementation:** [mpack-expect.c:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-424)

Source: [mpack-expect.h:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-816) · [LMX adapter: document.lm2:4369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4369) · [mpack-expect.h:837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-837) · [LMX adapter: document.lm2:4369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4369)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:837 (mpack: mpack_expect_array_or_nil)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-837) · [LMX adapter: document.lm2:4369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4369)


<a id="method-capi_5c3868ed453f38fb"></a>
## `mpack_expect_array_range`

Reads the start of an array with a number of elements in the given range, returning its element count.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `min_count` | `uint32_t` | Smallest accepted number of array elements. † |
| `max_count` | `uint32_t` | Largest accepted number of array elements. † |

**LMX result type:** `uint32_t`.

```c
uint32_t mpack_expect_array_range ( mpack_reader_t * reader , uint32_t min_count , uint32_t max_count )
```

**Native result:** `uint32_t`.

**Call shape [`mpack_expect_array_range`](../document.lm2#L4740):**

```lm2
document\binary\mpack\mpack_expect_array_range(input_reader input_min_count input_max_count)
```

<details>
<summary>Details from the library documentation</summary>

A number of values follow equal to the element count of the array.
mpack_done_array() must be called once all elements have been read.

min_count is returned if an error occurs.

mpack_error_type if the value is not an array or if its size does
not fall within the given range.

</details>

**C implementation:** [mpack-expect.c:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-304)

Source: [mpack-expect.h:775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-775) · [LMX adapter: document.lm2:4730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4730) · [mpack-expect.h:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-787) · [LMX adapter: document.lm2:4730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4730)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:787 (mpack: mpack_expect_array_range)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-787) · [LMX adapter: document.lm2:4730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4730)


<a id="method-capi_61ba915b28277fbb"></a>
## `mpack_expect_bin`

Reads the start of a binary blob, returning its size in bytes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `uint32_t`.

```c
uint32_t mpack_expect_bin ( mpack_reader_t * reader )
```

**Native result:** `uint32_t`.

**Call shape [`mpack_expect_bin`](../document.lm2#L6625):**

```lm2
document\binary\mpack\mpack_expect_bin(input_reader)
```

<details>
<summary>Details from the library documentation</summary>

The bytes follow and must be read separately with mpack_read_bytes()
or mpack_read_bytes_inplace(). `mpack_done_bin`() must be called
once all bytes have been read.

mpack_error_type is raised if the value is not a binary blob.

</details>

**C implementation:** [mpack-expect.c:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-555)

Source: [mpack-expect.h:1093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1093) · [LMX adapter: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6613) · [mpack-expect.h:1102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1102) · [LMX adapter: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6613)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1102 (mpack: mpack_expect_bin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1102) · [LMX adapter: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6613)


<a id="method-capi_4bec8d8708d6a29a"></a>
## `mpack_expect_bin_alloc`

Reads a binary blob with the given total maximum size, allocating storage for it.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `maxsize` | `size_t` | Maximum permitted payload or allocated string size in bytes; C-string allocation includes the terminating zero. † |
| `size` | `@size_t` | Receives the decoded payload length in bytes. † |

**LMX result type:** `@char`.

```c
char * mpack_expect_bin_alloc ( mpack_reader_t * reader , size_t maxsize , size_t * size )
```

**Native result:** `char *`.

**Call shape [`mpack_expect_bin_alloc`](../document.lm2#L4549):**

```lm2
document\binary\mpack\mpack_expect_bin_alloc(input_reader input_maxsize input_size)
```

**C implementation:** [mpack-expect.c:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-717)

Source: [mpack-expect.h:1161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1161) · [LMX adapter: document.lm2:4538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4538) · [mpack-expect.h:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1164) · [LMX adapter: document.lm2:4538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4538)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1164 (mpack: mpack_expect_bin_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1164) · [LMX adapter: document.lm2:4538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4538)


<a id="method-capi_80f6b11f7740e8a4"></a>
## `mpack_expect_bin_buf`

Reads a binary blob into the given buffer, returning its size in bytes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `buf` | `@char` | Destination for decoded payload bytes; C-string variants append a terminating zero. † |
| `size` | `size_t` | Capacity of the destination buffer in bytes; C-string variants reserve room for the terminating zero. † |

**LMX result type:** `size_t`.

```c
size_t mpack_expect_bin_buf ( mpack_reader_t * reader , char * buf , size_t size )
```

**Native result:** `size_t`.

**Call shape [`mpack_expect_bin_buf`](../document.lm2#L4156):**

```lm2
document\binary\mpack\mpack_expect_bin_buf(input_reader input_buf input_size)
```

<details>
<summary>Details from the library documentation</summary>

For compatibility, this will accept if the underlying type is string or
binary (since in MessagePack 1.0, strings and binary data were combined
under the "raw" type which became string in 1.1.)

</details>

**C implementation:** [mpack-expect.c:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-563)

Source: [mpack-expect.h:1140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1140) · [LMX adapter: document.lm2:4145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4145) · [mpack-expect.h:1147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1147) · [LMX adapter: document.lm2:4145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4145)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1147 (mpack: mpack_expect_bin_buf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1147) · [LMX adapter: document.lm2:4145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4145)


<a id="method-capi_9df0f8b5a44253a4"></a>
## `mpack_expect_bin_max`

Reads the start of a binary blob, raising an error if its length is not at most the given number of bytes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `maxsize` | `uint32_t` | Maximum permitted payload or allocated string size in bytes; C-string allocation includes the terminating zero. † |

**LMX result type:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_expect_bin_max ( mpack_reader_t * reader , uint32_t maxsize )
```

**Native result:** `uint32_t`.

**Call shape [`mpack_expect_bin_max`](../document.lm2#L4687):**

```lm2
document\binary\mpack\mpack_expect_bin_max(input_reader input_maxsize)
```

<details>
<summary>Details from the library documentation</summary>

The bytes follow and must be read separately with mpack_read_bytes()
or mpack_read_bytes_inplace(). `mpack_done_bin`() must be called
once all bytes have been read.

mpack_error_type is raised if the value is not a binary blob or if its
length does not match.

</details>

**Implementation in header:** [mpack-expect.h:1115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1115) · [LMX adapter: document.lm2:4678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4678)

Source: [mpack-expect.h:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1104) · [LMX adapter: document.lm2:4678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4678) · [mpack-expect.h:1115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1115) · [LMX adapter: document.lm2:4678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4678)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1115 (mpack: mpack_expect_bin_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1115) · [LMX adapter: document.lm2:4678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4678)


<a id="method-capi_cda85440eb3820c2"></a>
## `mpack_expect_bin_size`

Reads the start of a binary blob, raising an error if its length is not exactly the given number of bytes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `count` | `uint32_t` | Required exact payload length in bytes. † |

```c
MPACK_INLINE void mpack_expect_bin_size ( mpack_reader_t * reader , uint32_t count )
```

**Native result:** `void`.

**Call shape [`mpack_expect_bin_size`](../document.lm2#L4628):**

```lm2
document\binary\mpack\mpack_expect_bin_size(input_reader input_count)
```

<details>
<summary>Details from the library documentation</summary>

The bytes follow and must be read separately with mpack_read_bytes()
or mpack_read_bytes_inplace(). `mpack_done_bin`() must be called
once all bytes have been read.

mpack_error_type if the value is not a binary blob or if its size
does not match.

</details>

**Implementation in header:** [mpack-expect.h:1135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1135) · [LMX adapter: document.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4614)

Source: [mpack-expect.h:1124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1124) · [LMX adapter: document.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4614) · [mpack-expect.h:1135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1135) · [LMX adapter: document.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4614)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1135 (mpack: mpack_expect_bin_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1135) · [LMX adapter: document.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4614)


<a id="method-capi_0d3fce4a8d03949e"></a>
## `mpack_expect_bin_size_buf`

Reads a binary blob with the exact given size into the given buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `buf` | `@char` | Destination for decoded payload bytes; C-string variants append a terminating zero. † |
| `size` | `uint32_t` | Required exact length of the binary payload, in bytes, also the number of bytes written to buf. † |

```c
void mpack_expect_bin_size_buf ( mpack_reader_t * reader , char * buf , uint32_t size )
```

**Native result:** `void`.

**Call shape [`mpack_expect_bin_size_buf`](../document.lm2#L4283):**

```lm2
document\binary\mpack\mpack_expect_bin_size_buf(input_reader input_buf input_size)
```

<details>
<summary>Details from the library documentation</summary>

For compatibility, this will accept if the underlying type is string or
binary (since in MessagePack 1.0, strings and binary data were combined
under the "raw" type which became string in 1.1.)

mpack_error_type if the value is not a binary blob or if its size
does not match.

</details>

**C implementation:** [mpack-expect.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-580)

Source: [mpack-expect.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1149) · [LMX adapter: document.lm2:4273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4273) · [mpack-expect.h:1159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1159) · [LMX adapter: document.lm2:4273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4273)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1159 (mpack: mpack_expect_bin_size_buf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1159) · [LMX adapter: document.lm2:4273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4273)


<a id="method-capi_f7b8a7cc8e78cdb5"></a>
## `mpack_expect_bool`

Reads a boolean.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `native_bool`.

```c
bool mpack_expect_bool ( mpack_reader_t * reader )
```

**Native result:** `bool`.

**Call shape [`mpack_expect_bool`](../document.lm2#L6579):**

```lm2
document\binary\mpack\mpack_expect_bool(input_reader)
```

<a id="worked-capi_f7b8a7cc8e78cdb5"></a>
**LMX example · `mpack_expect_bool`**

Record the answer from `mpack_expect_bool` and count true results.

```lm2
int: matches := 0
native_bool: flag := document\binary\mpack\mpack_expect_bool(reader)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

<details>
<summary>Details from the library documentation</summary>

note: Integers will raise mpack_error_type; the value must be strictly a boolean.

</details>

**C implementation:** [mpack-expect.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-327)

Source: [mpack-expect.h:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-580) · [LMX adapter: document.lm2:6573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6573) · [mpack-expect.h:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-585) · [LMX adapter: document.lm2:6573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6573)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:585 (mpack: mpack_expect_bool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-585) · [LMX adapter: document.lm2:6573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6573)


<a id="method-capi_091135d7919d9047"></a>
## `mpack_expect_cstr`

Reads a string into the given buffer, ensures it has no null bytes, and adds a null-terminator at the end.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `buf` | `@char` | Destination for decoded payload bytes; C-string variants append a terminating zero. † |
| `size` | `size_t` | Capacity of the destination buffer in bytes; C-string variants reserve room for the terminating zero. † |

```c
void mpack_expect_cstr ( mpack_reader_t * reader , char * buf , size_t size )
```

**Native result:** `void`.

**Call shape [`mpack_expect_cstr`](../document.lm2#L4170):**

```lm2
document\binary\mpack\mpack_expect_cstr(input_reader input_buf input_size)
```

<details>
<summary>Details from the library documentation</summary>

Raises mpack_error_too_big if there is not enough room for the string and null-terminator.
Raises mpack_error_type if the value is not a string or contains a null byte.

</details>

**C implementation:** [mpack-expect.c:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-620)

Source: [mpack-expect.h:1010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1010) · [LMX adapter: document.lm2:4160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4160) · [mpack-expect.h:1017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1017) · [LMX adapter: document.lm2:4160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4160)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1017 (mpack: mpack_expect_cstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1017) · [LMX adapter: document.lm2:4160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4160)


<a id="method-capi_41830da222113804"></a>
## `mpack_expect_cstr_alloc`

Reads a string with the given total maximum size (including space for a null-terminator), allocates storage for it, ensures it has no null-bytes, and adds a null-terminator at the end. You assume ownership of the returned pointer if reading succeeds.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `maxsize` | `size_t` | Maximum permitted payload or allocated string size in bytes; C-string allocation includes the terminating zero. † |

**LMX result type:** `@char`.

```c
char * mpack_expect_cstr_alloc ( mpack_reader_t * reader , size_t maxsize )
```

**Native result:** `char *`.

**Call shape [`mpack_expect_cstr_alloc`](../document.lm2#L4495):**

```lm2
document\binary\mpack\mpack_expect_cstr_alloc(input_reader input_maxsize)
```

<details>
<summary>Details from the library documentation</summary>

The allocated string must be freed with MPACK_FREE() (or simply free()
if MPack's allocator hasn't been customized.)

mpack_error_too_big If the string plus null-terminator is larger than the given maxsize.
mpack_error_type If the value is not a string or contains a null byte.

</details>

**C implementation:** [mpack-expect.c:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-661)

Source: [mpack-expect.h:1033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1033) · [LMX adapter: document.lm2:4484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4484) · [mpack-expect.h:1045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1045) · [LMX adapter: document.lm2:4484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4484)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1045 (mpack: mpack_expect_cstr_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1045) · [LMX adapter: document.lm2:4484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4484)


<a id="method-capi_0bd03dc4b30e7eec"></a>
## `mpack_expect_cstr_match`

Reads a string, ensuring it exactly matches the given null-terminated string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `cstr` | `const: @char` | Character data processed by this text operation. † |

```c
MPACK_INLINE void mpack_expect_cstr_match ( mpack_reader_t * reader , const char * cstr )
```

**Native result:** `void`.

**Call shape [`mpack_expect_cstr_match`](../document.lm2#L3682):**

```lm2
document\binary\mpack\mpack_expect_cstr_match(input_reader input_cstr)
```

<details>
<summary>Details from the library documentation</summary>

Remember that maps are unordered in JSON. Don't use this for map keys
unless the map has only a single key!

</details>

**Implementation in header:** [mpack-expect.h:1079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1079) · [LMX adapter: document.lm2:3675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3675)

Source: [mpack-expect.h:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1072) · [LMX adapter: document.lm2:3675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3675) · [mpack-expect.h:1079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1079) · [LMX adapter: document.lm2:3675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3675)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1079 (mpack: mpack_expect_cstr_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1079) · [LMX adapter: document.lm2:3675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3675)


<a id="method-capi_0c1f15de022dd6ca"></a>
## `mpack_expect_double`

Reads a number, returning the value as a double. The underlying value can be an integer, float or double; the value is converted to a double.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `double`.

```c
double mpack_expect_double ( mpack_reader_t * reader )
```

**Native result:** `double`.

**Call shape [`mpack_expect_double`](../document.lm2#L6435):**

```lm2
document\binary\mpack\mpack_expect_double(input_reader)
```

<details>
<summary>Details from the library documentation</summary>

mpack_error_type if the underlying value is not a float, double or integer.

note: Reading a very large integer with this function can incur a
loss of precision.

</details>

**C implementation:** [mpack-expect.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-202)

Source: [mpack-expect.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-163) · [LMX adapter: document.lm2:6428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6428) · [mpack-expect.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-172) · [LMX adapter: document.lm2:6428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6428)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:172 (mpack: mpack_expect_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-172) · [LMX adapter: document.lm2:6428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6428)


<a id="method-capi_014fbbff67a8ec84"></a>
## `mpack_expect_double_range`

Reads a number, ensuring that it falls within the given range and returning the value as a double. The underlying value can be an integer, float or double; the value is converted to a double.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `min_value` | `double` | Lower bound accepted for the MessagePack numeric value. † |
| `max_value` | `double` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `double`.

```c
double mpack_expect_double_range ( mpack_reader_t * reader , double min_value , double max_value )
```

**Native result:** `double`.

**Call shape [`mpack_expect_double_range`](../document.lm2#L3802):**

```lm2
document\binary\mpack\mpack_expect_double_range(input_reader input_min_value input_max_value)
```

<details>
<summary>Details from the library documentation</summary>

mpack_error_type if the underlying value is not a float, double or integer.

note: Reading a very large integer with this function can incur a
loss of precision.

</details>

**C implementation:** [mpack-expect.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-300)

Source: [mpack-expect.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-475) · [LMX adapter: document.lm2:3791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3791) · [mpack-expect.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-485) · [LMX adapter: document.lm2:3791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3791)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:485 (mpack: mpack_expect_double_range)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-485) · [LMX adapter: document.lm2:3791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3791)


<a id="method-capi_3d75b5d0d87914cc"></a>
## `mpack_expect_double_strict`

Reads a double. The underlying value must be a float or double, not an integer. This ensures no loss of precision can occur.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `double`.

```c
double mpack_expect_double_strict ( mpack_reader_t * reader )
```

**Native result:** `double`.

**Call shape [`mpack_expect_double_strict`](../document.lm2#L6442):**

```lm2
document\binary\mpack\mpack_expect_double_strict(input_reader)
```

<details>
<summary>Details from the library documentation</summary>

mpack_error_type if the underlying value is not a float or double.

</details>

**C implementation:** [mpack-expect.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-228)

Source: [mpack-expect.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-186) · [LMX adapter: document.lm2:6428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6428) · [mpack-expect.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-192) · [LMX adapter: document.lm2:6428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6428)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:192 (mpack: mpack_expect_double_strict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-192) · [LMX adapter: document.lm2:6428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6428)


<a id="method-capi_a7aff0bee924c185"></a>
## `mpack_expect_enum`

Expects a string matching one of the strings in the given array, returning its array index.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | The reader |
| `strings` | `const: @[]@char` | An array of expected strings of length count |
| `count` | `size_t` | The number of strings |

**LMX result type:** `size_t`.

```c
size_t mpack_expect_enum ( mpack_reader_t * reader , const char * strings [ ] , size_t count )
```

**Result:** The index of the matched string, or `count` in case of error

**Upstream example:**

```c
typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
const char* fruits[] = {"apple", "banana", "orange"};

fruit_t fruit = (fruit_t)mpack_expect_enum(reader, fruits, COUNT);
```

**Call shape [`mpack_expect_enum`](../document.lm2#L3734):**

```lm2
document\binary\mpack\mpack_expect_enum(input_reader input_strings input_count)
```

<details>
<summary>Details from the library documentation</summary>

If the value does not match any of the given strings,
mpack_error_type is flagged. Use mpack_expect_enum_optional()
if you want to allow other values than the given strings.

If any error occurs or the reader is in an error state, `count`
is returned.

This can be used to quickly parse a string into an enum when the
enum values range from 0 to `count`-1. If the last value in the
enum is a special "count" value, it can be passed as the count,
and the return value can be cast directly to the enum type.

See `docs`/expect.md for more examples.

The maximum string length is the size of the buffer (strings are read in-place.)

</details>

**C implementation:** [mpack-expect.c:771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-771)

Source: [mpack-expect.h:1349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1349) · [LMX adapter: document.lm2:3723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3723) · [mpack-expect.h:1381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1381) · [LMX adapter: document.lm2:3723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3723)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1381 (mpack: mpack_expect_enum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1381) · [LMX adapter: document.lm2:3723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3723)


<a id="method-capi_d666452d7ad60b87"></a>
## `mpack_expect_enum_optional`

Expects a string matching one of the strings in the given array returning its array index, or `count` if no strings match.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | The reader |
| `strings` | `const: @[]@char` | An array of expected strings of length count |
| `count` | `size_t` | The number of strings |

**LMX result type:** `size_t`.

```c
size_t mpack_expect_enum_optional ( mpack_reader_t * reader , const char * strings [ ] , size_t count )
```

**Result:** The index of the matched string, or `count` if it does not
match or an error occurs

**Upstream example:**

```c
typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
const char* fruits[] = {"apple", "banana", "orange"};

fruit_t fruit = (fruit_t)mpack_expect_enum_optional(reader, fruits, COUNT);
```

**Call shape [`mpack_expect_enum_optional`](../document.lm2#L3744):**

```lm2
document\binary\mpack\mpack_expect_enum_optional(input_reader input_strings input_count)
```

<details>
<summary>Details from the library documentation</summary>

If the value is not a string, or it does not match any of the
given strings, `count` is returned and no error is flagged.

If any error occurs or the reader is in an error state, `count`
is returned.

This can be used to quickly parse a string into an enum when the
enum values range from 0 to `count`-1. If the last value in the
enum is a special "count" value, it can be passed as the count,
and the return value can be cast directly to the enum type.

See `docs`/expect.md for more examples.

The maximum string length is the size of the buffer (strings are read in-place.)

</details>

**C implementation:** [mpack-expect.c:794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-794)

Source: [mpack-expect.h:1383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1383) · [LMX adapter: document.lm2:3723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3723) · [mpack-expect.h:1416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1416) · [LMX adapter: document.lm2:3723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3723)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1416 (mpack: mpack_expect_enum_optional)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1416) · [LMX adapter: document.lm2:3723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3723)


<a id="method-capi_a8726fbcbe222ffa"></a>
## `mpack_expect_ext`

Reads the start of an extension blob, returning its size in bytes and placing the type into `type.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `type` | `@int8_t` | Receives the signed MessagePack extension type identifier. † |

**LMX result type:** `uint32_t`.

```c
uint32_t mpack_expect_ext ( mpack_reader_t * reader , int8_t * type )
```

**Native result:** `uint32_t`.

**Call shape [`mpack_expect_ext`](../document.lm2#L4296):**

```lm2
document\binary\mpack\mpack_expect_ext(input_reader input_type)
```

<details>
<summary>Details from the library documentation</summary>

The bytes follow and must be read separately with mpack_read_bytes()
or mpack_read_bytes_inplace(). `mpack_done_ext`() must be called
once all bytes have been read.

type will be a user-defined type in the range [0,127] or a reserved type
in the range [-128,-2].

mpack_error_type is raised if the value is not an extension blob. The @p
type value is zero if an error occurs.

note: This cannot be used to match a timestamp. `mpack_error_type` will
be flagged if the value is a timestamp. Use mpack_expect_timestamp() or
mpack_expect_timestamp_truncate() instead.

note: This requires `MPACK_EXTENSIONS`.

warning: Be careful when using reserved types. They may no longer be ext
types in the future, and previously valid data containing reserved types may
become invalid in the future.

</details>

**C implementation:** [mpack-expect.c:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-588)

Source: [mpack-expect.h:1176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1176) · [LMX adapter: document.lm2:4288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4288) · [mpack-expect.h:1200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1200) · [LMX adapter: document.lm2:4288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4288)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1200 (mpack: mpack_expect_ext)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1200) · [LMX adapter: document.lm2:4288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4288)


<a id="method-capi_4361cac24b2e205b"></a>
## `mpack_expect_ext_alloc`

Reads an extension blob with the given total maximum size, allocating storage for it, and placing the type into `type.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `type` | `@int8_t` | Receives the signed MessagePack extension type identifier. † |
| `maxsize` | `size_t` | Maximum permitted payload or allocated string size in bytes; C-string allocation includes the terminating zero. † |
| `size` | `@size_t` | Receives the decoded payload length in bytes. † |

**LMX result type:** `@char`.

```c
char * mpack_expect_ext_alloc ( mpack_reader_t * reader , int8_t * type , size_t maxsize , size_t * size )
```

**Native result:** `char *`.

**Call shape [`mpack_expect_ext_alloc`](../document.lm2#L4333):**

```lm2
document\binary\mpack\mpack_expect_ext_alloc(input_reader input_type input_maxsize input_size)
```

<details>
<summary>Details from the library documentation</summary>

mpack_error_type is raised if the value is not an extension blob or if its
length does not match. The `type` value is zero if an error is raised.

type will be a user-defined type in the range [0,127] or a reserved type
in the range [-128,-2].

note: This cannot be used to match a timestamp. `mpack_error_type` will
be flagged if the value is a timestamp. Use mpack_expect_timestamp() or
mpack_expect_timestamp_truncate() instead.

warning: Be careful when using reserved types. They may no longer be ext
types in the future, and previously valid data containing reserved types may
become invalid in the future.

note: This requires `MPACK_EXTENSIONS` and `MPACK_MALLOC`.

see: mpack_expect_ext()

</details>

**C implementation:** [mpack-expect.c:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-743)

Source: [mpack-expect.h:1296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1296) · [LMX adapter: document.lm2:4319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4319) · [mpack-expect.h:1318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1318) · [LMX adapter: document.lm2:4319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4319)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1318 (mpack: mpack_expect_ext_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1318) · [LMX adapter: document.lm2:4319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4319)


<a id="method-capi_fc65c45bc0a16276"></a>
## `mpack_expect_ext_buf`

Reads an extension blob into the given buffer, returning its size in bytes and placing the type into `type.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `type` | `@int8_t` | Receives the signed MessagePack extension type identifier. † |
| `buf` | `@char` | Destination for decoded payload bytes; C-string variants append a terminating zero. † |
| `size` | `size_t` | Capacity of the destination buffer in bytes; C-string variants reserve room for the terminating zero. † |

**LMX result type:** `size_t`.

```c
size_t mpack_expect_ext_buf ( mpack_reader_t * reader , int8_t * type , char * buf , size_t size )
```

**Native result:** `size_t`.

**Call shape [`mpack_expect_ext_buf`](../document.lm2#L4314):**

```lm2
document\binary\mpack\mpack_expect_ext_buf(input_reader input_type input_buf input_size)
```

<details>
<summary>Details from the library documentation</summary>

mpack_error_type is raised if the value is not an extension blob or if its
length does not match. The `type` value is zero if an error is raised.

type will be a user-defined type in the range [0,127] or a reserved type
in the range [-128,-2].

note: This cannot be used to match a timestamp. `mpack_error_type` will
be flagged if the value is a timestamp. Use mpack_expect_timestamp() or
mpack_expect_timestamp_truncate() instead.

warning: Be careful when using reserved types. They may no longer be ext
types in the future, and previously valid data containing reserved types may
become invalid in the future.

note: This requires `MPACK_EXTENSIONS`.

see: mpack_expect_ext()

</details>

**C implementation:** [mpack-expect.c:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-599)

Source: [mpack-expect.h:1270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1270) · [LMX adapter: document.lm2:4301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4301) · [mpack-expect.h:1292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1292) · [LMX adapter: document.lm2:4301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4301)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1292 (mpack: mpack_expect_ext_buf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1292) · [LMX adapter: document.lm2:4301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4301)


<a id="method-capi_48979184e1fc201f"></a>
## `mpack_expect_ext_max`

Reads the start of an extension blob, raising an error if its length is not at most the given number of bytes and placing the type into `type.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `type` | `@int8_t` | Receives the signed MessagePack extension type identifier. † |
| `maxsize` | `uint32_t` | Maximum permitted payload or allocated string size in bytes; C-string allocation includes the terminating zero. † |

**LMX result type:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_expect_ext_max ( mpack_reader_t * reader , int8_t * type , uint32_t maxsize )
```

**Native result:** `uint32_t`.

**Call shape [`mpack_expect_ext_max`](../document.lm2#L4364):**

```lm2
document\binary\mpack\mpack_expect_ext_max(input_reader input_type input_maxsize)
```

<details>
<summary>Details from the library documentation</summary>

The bytes follow and must be read separately with mpack_read_bytes()
or mpack_read_bytes_inplace(). `mpack_done_ext`() must be called
once all bytes have been read.

mpack_error_type is raised if the value is not an extension blob or if its
length does not match. The `type` value is zero if an error is raised.

type will be a user-defined type in the range [0,127] or a reserved type
in the range [-128,-2].

note: This cannot be used to match a timestamp. `mpack_error_type` will
be flagged if the value is a timestamp. Use mpack_expect_timestamp() or
mpack_expect_timestamp_truncate() instead.

note: This requires `MPACK_EXTENSIONS`.

warning: Be careful when using reserved types. They may no longer be ext
types in the future, and previously valid data containing reserved types may
become invalid in the future.

see: mpack_expect_ext()

</details>

**Implementation in header:** [mpack-expect.h:1228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1228) · [LMX adapter: document.lm2:4352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4352)

Source: [mpack-expect.h:1202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1202) · [LMX adapter: document.lm2:4352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4352) · [mpack-expect.h:1228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1228) · [LMX adapter: document.lm2:4352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4352)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1228 (mpack: mpack_expect_ext_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1228) · [LMX adapter: document.lm2:4352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4352)


<a id="method-capi_35c52940cbb864c7"></a>
## `mpack_expect_ext_size`

Reads the start of an extension blob, raising an error if its length is not exactly the given number of bytes and placing the type into `type.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `type` | `@int8_t` | Receives the signed MessagePack extension type identifier. † |
| `count` | `uint32_t` | Required exact payload length in bytes. † |

```c
MPACK_INLINE void mpack_expect_ext_size ( mpack_reader_t * reader , int8_t * type , uint32_t count )
```

**Native result:** `void`.

**Call shape [`mpack_expect_ext_size`](../document.lm2#L4348):**

```lm2
document\binary\mpack\mpack_expect_ext_size(input_reader input_type input_count)
```

<details>
<summary>Details from the library documentation</summary>

The bytes follow and must be read separately with mpack_read_bytes()
or mpack_read_bytes_inplace(). `mpack_done_ext`() must be called
once all bytes have been read.

mpack_error_type is raised if the value is not an extension blob or if its
length does not match. The `type` value is zero if an error is raised.

type will be a user-defined type in the range [0,127] or a reserved type
in the range [-128,-2].

note: This cannot be used to match a timestamp. `mpack_error_type` will
be flagged if the value is a timestamp. Use mpack_expect_timestamp() or
mpack_expect_timestamp_truncate() instead.

note: This requires `MPACK_EXTENSIONS`.

warning: Be careful when using reserved types. They may no longer be ext
types in the future, and previously valid data containing reserved types may
become invalid in the future.

see: mpack_expect_ext()

</details>

**Implementation in header:** [mpack-expect.h:1263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1263) · [LMX adapter: document.lm2:4338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4338)

Source: [mpack-expect.h:1237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1237) · [LMX adapter: document.lm2:4338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4338) · [mpack-expect.h:1263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1263) · [LMX adapter: document.lm2:4338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4338)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1263 (mpack: mpack_expect_ext_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1263) · [LMX adapter: document.lm2:4338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4338)


<a id="method-capi_1463c23e7fbfb69b"></a>
## `mpack_expect_false`

Reads a boolean, raising `mpack_error_type` if its value is not `false.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

```c
void mpack_expect_false ( mpack_reader_t * reader )
```

**Native result:** `void`.

**Call shape [`mpack_expect_false`](../document.lm2#L6721):**

```lm2
document\binary\mpack\mpack_expect_false(input_reader)
```

**C implementation:** [mpack-expect.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-339)

Source: [mpack-expect.h:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-592) · [LMX adapter: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679) · [mpack-expect.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-595) · [LMX adapter: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:595 (mpack: mpack_expect_false)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-595) · [LMX adapter: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679)


<a id="method-capi_5c7c5c8dc24cefdd"></a>
## `mpack_expect_float`

Reads a number, returning the value as a float. The underlying value can be an integer, float or double; the value is converted to a float.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `float`.

```c
float mpack_expect_float ( mpack_reader_t * reader )
```

**Native result:** `float`.

**Call shape [`mpack_expect_float`](../document.lm2#L6453):**

```lm2
document\binary\mpack\mpack_expect_float(input_reader)
```

<details>
<summary>Details from the library documentation</summary>

mpack_error_type if the underlying value is not a float, double or integer.

note: Reading a double or a large integer with this function can incur a
loss of precision.

</details>

**C implementation:** [mpack-expect.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-179)

Source: [mpack-expect.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-150) · [LMX adapter: document.lm2:6446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6446) · [mpack-expect.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-159) · [LMX adapter: document.lm2:6446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6446)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:159 (mpack: mpack_expect_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-159) · [LMX adapter: document.lm2:6446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6446)


<a id="method-capi_037a3434d1c147ad"></a>
## `mpack_expect_float_range`

Reads a number, ensuring that it falls within the given range and returning the value as a float. The underlying value can be an integer, float or double; the value is converted to a float.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `min_value` | `float` | Lower bound accepted for the MessagePack numeric value. † |
| `max_value` | `float` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `float`.

```c
float mpack_expect_float_range ( mpack_reader_t * reader , float min_value , float max_value )
```

**Native result:** `float`.

**Call shape [`mpack_expect_float_range`](../document.lm2#L3818):**

```lm2
document\binary\mpack\mpack_expect_float_range(input_reader input_min_value input_max_value)
```

<details>
<summary>Details from the library documentation</summary>

mpack_error_type if the underlying value is not a float, double or integer.

note: Reading a double or a large integer with this function can incur a
loss of precision.

</details>

**C implementation:** [mpack-expect.c:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-297)

Source: [mpack-expect.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-461) · [LMX adapter: document.lm2:3807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3807) · [mpack-expect.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-471) · [LMX adapter: document.lm2:3807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3807)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:471 (mpack: mpack_expect_float_range)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-471) · [LMX adapter: document.lm2:3807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3807)


<a id="method-capi_d4af8c0353aa4bdd"></a>
## `mpack_expect_float_strict`

Reads a float. The underlying value must be a float, not a double or an integer. This ensures no loss of precision can occur.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `float`.

```c
float mpack_expect_float_strict ( mpack_reader_t * reader )
```

**Native result:** `float`.

**Call shape [`mpack_expect_float_strict`](../document.lm2#L6460):**

```lm2
document\binary\mpack\mpack_expect_float_strict(input_reader)
```

<details>
<summary>Details from the library documentation</summary>

mpack_error_type if the underlying value is not a float.

</details>

**C implementation:** [mpack-expect.c:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-218)

Source: [mpack-expect.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-176) · [LMX adapter: document.lm2:6446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6446) · [mpack-expect.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-182) · [LMX adapter: document.lm2:6446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6446)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:182 (mpack: mpack_expect_float_strict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-182) · [LMX adapter: document.lm2:6446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6446)


<a id="method-capi_a3a6feee3452cf2c"></a>
## `mpack_expect_i16`

Reads a 16-bit signed integer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `int16_t`.

```c
int16_t mpack_expect_i16 ( mpack_reader_t * reader )
```

**Native result:** `int16_t`.

**Call shape [`mpack_expect_i16`](../document.lm2#L6480):**

```lm2
document\binary\mpack\mpack_expect_i16(input_reader)
```

<details>
<summary>Details from the library documentation</summary>

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 16-bit signed int.

Returns zero if an error occurs.

</details>

**C implementation:** [mpack-expect.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-140)

Source: [mpack-expect.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-119) · [LMX adapter: document.lm2:6474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6474) · [mpack-expect.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-127) · [LMX adapter: document.lm2:6474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6474)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:127 (mpack: mpack_expect_i16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-127) · [LMX adapter: document.lm2:6474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6474)


<a id="method-capi_87e689fb634e9887"></a>
## `mpack_expect_i16_max`

Reads a 16-bit signed integer, ensuring that it is at least zero and at most `max_value.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `max_value` | `int16_t` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `int16_t`.

```c
MPACK_INLINE int16_t mpack_expect_i16_max ( mpack_reader_t * reader , int16_t max_value )
```

**Native result:** `int16_t`.

**Call shape [`mpack_expect_i16_max`](../document.lm2#L3844):**

```lm2
document\binary\mpack\mpack_expect_i16_max(input_reader input_max_value)
```

<details>
<summary>Details from the library documentation</summary>

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 16-bit signed int.

Returns 0 if an error occurs.

</details>

**Implementation in header:** [mpack-expect.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-418) · [LMX adapter: document.lm2:3836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3836)

Source: [mpack-expect.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-409) · [LMX adapter: document.lm2:3836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3836) · [mpack-expect.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-418) · [LMX adapter: document.lm2:3836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3836)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:418 (mpack: mpack_expect_i16_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-418) · [LMX adapter: document.lm2:3836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3836)


<a id="method-capi_6047ed46ee3f45d2"></a>
## `mpack_expect_i16_range`

Reads a 16-bit signed integer, ensuring that it falls within the given range.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `min_value` | `int16_t` | Lower bound accepted for the MessagePack numeric value. † |
| `max_value` | `int16_t` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `int16_t`.

```c
int16_t mpack_expect_i16_range ( mpack_reader_t * reader , int16_t min_value , int16_t max_value )
```

**Native result:** `int16_t`.

**Call shape [`mpack_expect_i16_range`](../document.lm2#L3859):**

```lm2
document\binary\mpack\mpack_expect_i16_range(input_reader input_min_value input_max_value)
```

<details>
<summary>Details from the library documentation</summary>

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 16-bit signed int.

Returns min_value if an error occurs.

</details>

**C implementation:** [mpack-expect.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-292)

Source: [mpack-expect.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-350) · [LMX adapter: document.lm2:3849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3849) · [mpack-expect.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-358) · [LMX adapter: document.lm2:3849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3849)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:358 (mpack: mpack_expect_i16_range)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-358) · [LMX adapter: document.lm2:3849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3849)


<a id="method-capi_bb4ab89d1895a207"></a>
## `mpack_expect_i32`

Reads a 32-bit signed integer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `int32_t`.

```c
int32_t mpack_expect_i32 ( mpack_reader_t * reader )
```

**Native result:** `int32_t`.

**Call shape [`mpack_expect_i32`](../document.lm2#L6490):**

```lm2
document\binary\mpack\mpack_expect_i32(input_reader)
```

<details>
<summary>Details from the library documentation</summary>

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 32-bit signed int.

Returns zero if an error occurs.

</details>

**C implementation:** [mpack-expect.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-153)

Source: [mpack-expect.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-129) · [LMX adapter: document.lm2:6484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6484) · [mpack-expect.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-137) · [LMX adapter: document.lm2:6484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6484)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:137 (mpack: mpack_expect_i32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-137) · [LMX adapter: document.lm2:6484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6484)


<a id="method-capi_9d4a18b8308423c7"></a>
## `mpack_expect_i32_max`

Reads a 32-bit signed integer, ensuring that it is at least zero and at most `max_value.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `max_value` | `int32_t` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `int32_t`.

```c
MPACK_INLINE int32_t mpack_expect_i32_max ( mpack_reader_t * reader , int32_t max_value )
```

**Native result:** `int32_t`.

**Call shape [`mpack_expect_i32_max`](../document.lm2#L3872):**

```lm2
document\binary\mpack\mpack_expect_i32_max(input_reader input_max_value)
```

<details>
<summary>Details from the library documentation</summary>

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 32-bit signed int.

Returns 0 if an error occurs.

</details>

**Implementation in header:** [mpack-expect.h:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-431) · [LMX adapter: document.lm2:3864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3864)

Source: [mpack-expect.h:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-422) · [LMX adapter: document.lm2:3864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3864) · [mpack-expect.h:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-431) · [LMX adapter: document.lm2:3864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3864)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:431 (mpack: mpack_expect_i32_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-431) · [LMX adapter: document.lm2:3864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3864)


<a id="method-capi_667c1e9bbb335a78"></a>
## `mpack_expect_i32_range`

Reads a 32-bit signed integer, ensuring that it falls within the given range.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `min_value` | `int32_t` | Lower bound accepted for the MessagePack numeric value. † |
| `max_value` | `int32_t` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `int32_t`.

```c
int32_t mpack_expect_i32_range ( mpack_reader_t * reader , int32_t min_value , int32_t max_value )
```

**Native result:** `int32_t`.

**Call shape [`mpack_expect_i32_range`](../document.lm2#L3887):**

```lm2
document\binary\mpack\mpack_expect_i32_range(input_reader input_min_value input_max_value)
```

<details>
<summary>Details from the library documentation</summary>

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 32-bit signed int.

Returns min_value if an error occurs.

</details>

**C implementation:** [mpack-expect.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-293)

Source: [mpack-expect.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-360) · [LMX adapter: document.lm2:3877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3877) · [mpack-expect.h:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-368) · [LMX adapter: document.lm2:3877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3877)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:368 (mpack: mpack_expect_i32_range)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-368) · [LMX adapter: document.lm2:3877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3877)


<a id="method-capi_20876c501cd88a1d"></a>
## `mpack_expect_i64`

Reads a 64-bit signed integer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `int64_t`.

```c
int64_t mpack_expect_i64 ( mpack_reader_t * reader )
```

**Native result:** `int64_t`.

**Call shape [`mpack_expect_i64`](../document.lm2#L6500):**

```lm2
document\binary\mpack\mpack_expect_i64(input_reader)
```

<details>
<summary>Details from the library documentation</summary>

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 64-bit signed int.

Returns zero if an error occurs.

</details>

**C implementation:** [mpack-expect.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-166)

Source: [mpack-expect.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-139) · [LMX adapter: document.lm2:6494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6494) · [mpack-expect.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-147) · [LMX adapter: document.lm2:6494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6494)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:147 (mpack: mpack_expect_i64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-147) · [LMX adapter: document.lm2:6494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6494)


<a id="method-capi_1570642d089f3d89"></a>
## `mpack_expect_i64_max`

Reads a 64-bit signed integer, ensuring that it is at least zero and at most `max_value.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `max_value` | `int64_t` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `int64_t`.

```c
MPACK_INLINE int64_t mpack_expect_i64_max ( mpack_reader_t * reader , int64_t max_value )
```

**Native result:** `int64_t`.

**Call shape [`mpack_expect_i64_max`](../document.lm2#L3900):**

```lm2
document\binary\mpack\mpack_expect_i64_max(input_reader input_max_value)
```

<details>
<summary>Details from the library documentation</summary>

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 64-bit signed int.

Returns 0 if an error occurs.

</details>

**Implementation in header:** [mpack-expect.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-444) · [LMX adapter: document.lm2:3892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3892)

Source: [mpack-expect.h:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-435) · [LMX adapter: document.lm2:3892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3892) · [mpack-expect.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-444) · [LMX adapter: document.lm2:3892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3892)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:444 (mpack: mpack_expect_i64_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-444) · [LMX adapter: document.lm2:3892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3892)


<a id="method-capi_cb257899bf67ab6f"></a>
## `mpack_expect_i64_range`

Reads a 64-bit signed integer, ensuring that it falls within the given range.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `min_value` | `int64_t` | Lower bound accepted for the MessagePack numeric value. † |
| `max_value` | `int64_t` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `int64_t`.

```c
int64_t mpack_expect_i64_range ( mpack_reader_t * reader , int64_t min_value , int64_t max_value )
```

**Native result:** `int64_t`.

**Call shape [`mpack_expect_i64_range`](../document.lm2#L3926):**

```lm2
document\binary\mpack\mpack_expect_i64_range(input_reader input_min_value input_max_value)
```

<details>
<summary>Details from the library documentation</summary>

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 64-bit signed int.

Returns min_value if an error occurs.

</details>

**C implementation:** [mpack-expect.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-294)

Source: [mpack-expect.h:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-370) · [LMX adapter: document.lm2:3916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3916) · [mpack-expect.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-378) · [LMX adapter: document.lm2:3916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3916)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:378 (mpack: mpack_expect_i64_range)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-378) · [LMX adapter: document.lm2:3916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3916)


<a id="method-capi_506a0204980a8777"></a>
## `mpack_expect_i8`

Reads an 8-bit signed integer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `int8_t`.

```c
int8_t mpack_expect_i8 ( mpack_reader_t * reader )
```

**Native result:** `int8_t`.

**Call shape [`mpack_expect_i8`](../document.lm2#L6516):**

```lm2
document\binary\mpack\mpack_expect_i8(input_reader)
```

<details>
<summary>Details from the library documentation</summary>

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in an 8-bit signed int.

Returns zero if an error occurs.

</details>

**C implementation:** [mpack-expect.c:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-127)

Source: [mpack-expect.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-109) · [LMX adapter: document.lm2:6510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6510) · [mpack-expect.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-117) · [LMX adapter: document.lm2:6510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6510)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:117 (mpack: mpack_expect_i8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-117) · [LMX adapter: document.lm2:6510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6510)


<a id="method-capi_314b963af18503c1"></a>
## `mpack_expect_i8_max`

Reads an 8-bit signed integer, ensuring that it is at least zero and at most `max_value.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `max_value` | `int8_t` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `int8_t`.

```c
MPACK_INLINE int8_t mpack_expect_i8_max ( mpack_reader_t * reader , int8_t max_value )
```

**Native result:** `int8_t`.

**Call shape [`mpack_expect_i8_max`](../document.lm2#L3939):**

```lm2
document\binary\mpack\mpack_expect_i8_max(input_reader input_max_value)
```

<details>
<summary>Details from the library documentation</summary>

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in an 8-bit signed int.

Returns 0 if an error occurs.

</details>

**Implementation in header:** [mpack-expect.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-405) · [LMX adapter: document.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3931)

Source: [mpack-expect.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-396) · [LMX adapter: document.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3931) · [mpack-expect.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-405) · [LMX adapter: document.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3931)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:405 (mpack: mpack_expect_i8_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-405) · [LMX adapter: document.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3931)


<a id="method-capi_5a3e8af6a0752132"></a>
## `mpack_expect_i8_range`

Reads an 8-bit signed integer, ensuring that it falls within the given range.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `min_value` | `int8_t` | Lower bound accepted for the MessagePack numeric value. † |
| `max_value` | `int8_t` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `int8_t`.

```c
int8_t mpack_expect_i8_range ( mpack_reader_t * reader , int8_t min_value , int8_t max_value )
```

**Native result:** `int8_t`.

**Call shape [`mpack_expect_i8_range`](../document.lm2#L3954):**

```lm2
document\binary\mpack\mpack_expect_i8_range(input_reader input_min_value input_max_value)
```

<details>
<summary>Details from the library documentation</summary>

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in an 8-bit signed int.

Returns min_value if an error occurs.

</details>

**C implementation:** [mpack-expect.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-291)

Source: [mpack-expect.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-340) · [LMX adapter: document.lm2:3944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3944) · [mpack-expect.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-348) · [LMX adapter: document.lm2:3944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3944)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:348 (mpack: mpack_expect_i8_range)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-348) · [LMX adapter: document.lm2:3944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3944)


<a id="method-capi_f2bf8284f9403728"></a>
## `mpack_expect_int`

Reads a signed int.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `int`.

```c
MPACK_INLINE int mpack_expect_int ( mpack_reader_t * reader )
```

**Native result:** `int`.

**Call shape [`mpack_expect_int`](../document.lm2#L6470):**

```lm2
document\binary\mpack\mpack_expect_int(input_reader)
```

<details>
<summary>Details from the library documentation</summary>

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a signed int.

Returns zero if an error occurs.

</details>

**Implementation in header:** [mpack-expect.h:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-528) · [LMX adapter: document.lm2:6464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6464)

Source: [mpack-expect.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-520) · [LMX adapter: document.lm2:6464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6464) · [mpack-expect.h:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-528) · [LMX adapter: document.lm2:6464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6464)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:528 (mpack: mpack_expect_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-528) · [LMX adapter: document.lm2:6464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6464)


<a id="method-capi_a081dd9a25a06bbd"></a>
## `mpack_expect_int_match`

Reads a signed integer, ensuring that it exactly matches the given value.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `value` | `int64_t` | Scalar value encoded in the MessagePack output. † |

```c
void mpack_expect_int_match ( mpack_reader_t * reader , int64_t value )
```

**Native result:** `void`.

**Call shape [`mpack_expect_int_match`](../document.lm2#L3911):**

```lm2
document\binary\mpack\mpack_expect_int_match(input_reader input_value)
```

<details>
<summary>Details from the library documentation</summary>

mpack_error_type is raised if the value is not representable as a signed
integer or if it does not exactly match the given value.

</details>

**C implementation:** [mpack-expect.c:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-314)

Source: [mpack-expect.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-558) · [LMX adapter: document.lm2:3904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3904) · [mpack-expect.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-564) · [LMX adapter: document.lm2:3904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3904)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:564 (mpack: mpack_expect_int_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-564) · [LMX adapter: document.lm2:3904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3904)


<a id="method-capi_25ec711bdab9964b"></a>
## `mpack_expect_int_max`

Reads an int, ensuring that it is at least zero and at most `max_value.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `max_value` | `int` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `int`.

```c
MPACK_INLINE int mpack_expect_int_max ( mpack_reader_t * reader , int max_value )
```

**Native result:** `int`.

**Call shape [`mpack_expect_int_max`](../document.lm2#L3831):**

```lm2
document\binary\mpack\mpack_expect_int_max(input_reader input_max_value)
```

<details>
<summary>Details from the library documentation</summary>

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a signed int.

Returns 0 if an error occurs.

</details>

**Implementation in header:** [mpack-expect.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-456) · [LMX adapter: document.lm2:3823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3823)

Source: [mpack-expect.h:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-448) · [LMX adapter: document.lm2:3823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3823) · [mpack-expect.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-456) · [LMX adapter: document.lm2:3823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3823)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:456 (mpack: mpack_expect_int_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-456) · [LMX adapter: document.lm2:3823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3823)


<a id="method-capi_00ca852fbe767f76"></a>
## `mpack_expect_int_range`

Reads a signed integer, ensuring that it falls within the given range.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `min_value` | `int` | Lower bound accepted for the MessagePack numeric value. † |
| `max_value` | `int` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `int`.

```c
MPACK_INLINE int mpack_expect_int_range ( mpack_reader_t * reader , int min_value , int max_value )
```

**Native result:** `int`.

**Call shape [`mpack_expect_int_range`](../document.lm2#L3969):**

```lm2
document\binary\mpack\mpack_expect_int_range(input_reader input_min_value input_max_value)
```

<details>
<summary>Details from the library documentation</summary>

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a signed int.

Returns min_value if an error occurs.

</details>

**Implementation in header:** [mpack-expect.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-388) · [LMX adapter: document.lm2:3959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3959)

Source: [mpack-expect.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-380) · [LMX adapter: document.lm2:3959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3959) · [mpack-expect.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-388) · [LMX adapter: document.lm2:3959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3959)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:388 (mpack: mpack_expect_int_range)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-388) · [LMX adapter: document.lm2:3959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3959)


<a id="method-capi_728bef234dd6cd2e"></a>
## `mpack_expect_key_cstr`

Expects a string map key matching one of the strings in the given key list, marking it as found in the given bool array and returning its index.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | The reader |
| `keys` | `const: @[]@char` | An array of expected string keys of length count |
| `found` | `@[]native_bool` | An array of bool flags of length count |
| `count` | `size_t` | The number of values in the keys and found arrays |

**LMX result type:** `size_t`.

```c
size_t mpack_expect_key_cstr ( mpack_reader_t * reader , const char * keys [ ] , bool found [ ] , size_t count )
```

**Native result:** `size_t`.

**Call shape [`mpack_expect_key_cstr`](../document.lm2#L3718):**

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

**C implementation:** [mpack-expect.c:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-863)

Source: [mpack-expect.h:1445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1445) · [LMX adapter: document.lm2:3705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3705) · [mpack-expect.h:1471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1471) · [LMX adapter: document.lm2:3705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3705)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1471 (mpack: mpack_expect_key_cstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1471) · [LMX adapter: document.lm2:3705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3705)


<a id="method-capi_ffe428eb0d09b6d3"></a>
## `mpack_expect_key_uint`

Expects an unsigned integer map key between 0 and count-1, marking it as found in the given bool array and returning it.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | The reader |
| `found` | `@[]native_bool` | An array of bool flags of length count |
| `count` | `size_t` | The number of values in the found array, and one more than the maximum allowed key |

**LMX result type:** `size_t`.

```c
size_t mpack_expect_key_uint ( mpack_reader_t * reader , bool found [ ] , size_t count )
```

**Native result:** `size_t`.

**Call shape [`mpack_expect_key_uint`](../document.lm2#L4090):**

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

**C implementation:** [mpack-expect.c:827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-827)

Source: [mpack-expect.h:1418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1418) · [LMX adapter: document.lm2:4079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4079) · [mpack-expect.h:1443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1443) · [LMX adapter: document.lm2:4079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4079)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1443 (mpack: mpack_expect_key_uint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1443) · [LMX adapter: document.lm2:4079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4079)


<a id="method-capi_2695176d71d17b37"></a>
## `mpack_expect_map`

Reads the start of a map, returning its element count.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `uint32_t`.

```c
uint32_t mpack_expect_map ( mpack_reader_t * reader )
```

**Native result:** `uint32_t`.

**Call shape [`mpack_expect_map`](../document.lm2#L6631):**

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

**C implementation:** [mpack-expect.c:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-369)

Source: [mpack-expect.c:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-367) · [mpack-expect.h:631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-631) · [LMX adapter: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6613) · [mpack-expect.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-653) · [LMX adapter: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6613)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:653 (mpack: mpack_expect_map)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-653) · [LMX adapter: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6613)


<a id="method-capi_ebcda0a4de06fc59"></a>
## `mpack_expect_map_match`

Reads the start of a map of the exact size given.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `count` | `uint32_t` | Number of key/value pairs declared or required for this MessagePack container. † |

```c
void mpack_expect_map_match ( mpack_reader_t * reader , uint32_t count )
```

**Native result:** `void`.

**Call shape [`mpack_expect_map_match`](../document.lm2#L4635):**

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

**C implementation:** [mpack-expect.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-377)

Source: [mpack-expect.h:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-695) · [LMX adapter: document.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4614) · [mpack-expect.h:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-709) · [LMX adapter: document.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4614)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:709 (mpack: mpack_expect_map_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-709) · [LMX adapter: document.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4614)


<a id="method-capi_a9c8835183203dd0"></a>
## `mpack_expect_map_max`

Reads the start of a map with a number of elements at most `max_count`, returning its element count.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `max_count` | `uint32_t` | Largest accepted number of key/value pairs. † |

**LMX result type:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_expect_map_max ( mpack_reader_t * reader , uint32_t max_count )
```

**Native result:** `uint32_t`.

**Call shape [`mpack_expect_map_max`](../document.lm2#L4662):**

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

**Implementation in header:** [mpack-expect.h:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-691) · [LMX adapter: document.lm2:4647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4647)

Source: [mpack-expect.h:674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-674) · [LMX adapter: document.lm2:4647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4647) · [mpack-expect.h:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-691) · [LMX adapter: document.lm2:4647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4647)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:691 (mpack: mpack_expect_map_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-691) · [LMX adapter: document.lm2:4647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4647)


<a id="method-capi_83f1122d9b0e9f9f"></a>
## `mpack_expect_map_max_or_nil`

Reads a nil node or the start of a map with a number of elements at most max_count, returning whether a map was read and placing its number of key/value pairs in count.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `max_count` | `uint32_t` | Largest accepted number of key/value pairs. † |
| `count` | `@uint32_t` | Receives the decoded number of key/value pairs; the nil variant reports no container contents. † |

**LMX result type:** `native_bool`.

```c
bool mpack_expect_map_max_or_nil ( mpack_reader_t * reader , uint32_t max_count , uint32_t * count )
```

**Result:** `true` if a map was read successfully; `false` if nil was read
or an error occurred.

**Call shape [`mpack_expect_map_max_or_nil`](../document.lm2#L4725):**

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

**C implementation:** [mpack-expect.c:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-399)

Source: [mpack-expect.h:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-738) · [LMX adapter: document.lm2:4701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4701) · [mpack-expect.h:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-756) · [LMX adapter: document.lm2:4701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4701)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:756 (mpack: mpack_expect_map_max_or_nil)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-756) · [LMX adapter: document.lm2:4701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4701)


<a id="method-capi_e6daeed1dae0a129"></a>
## `mpack_expect_map_or_nil`

Reads a nil node or the start of a map, returning whether a map was read and placing its number of key/value pairs in count.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `count` | `@uint32_t` | Receives the decoded number of key/value pairs; the nil variant reports no container contents. † |

**LMX result type:** `native_bool`.

```c
bool mpack_expect_map_or_nil ( mpack_reader_t * reader , uint32_t * count )
```

**Result:** `true` if a map was read successfully; `false` if nil was read
or an error occurred.

**Call shape [`mpack_expect_map_or_nil`](../document.lm2#L4390):**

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

**C implementation:** [mpack-expect.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-382)

Source: [mpack-expect.h:711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-711) · [LMX adapter: document.lm2:4369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4369) · [mpack-expect.h:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-736) · [LMX adapter: document.lm2:4369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4369)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:736 (mpack: mpack_expect_map_or_nil)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-736) · [LMX adapter: document.lm2:4369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4369)


<a id="method-capi_fe34f26774ae497e"></a>
## `mpack_expect_map_range`

Reads the start of a map with a number of elements in the given range, returning its element count.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `min_count` | `uint32_t` | Smallest accepted number of key/value pairs. † |
| `max_count` | `uint32_t` | Largest accepted number of key/value pairs. † |

**LMX result type:** `uint32_t`.

```c
uint32_t mpack_expect_map_range ( mpack_reader_t * reader , uint32_t min_count , uint32_t max_count )
```

**Native result:** `uint32_t`.

**Call shape [`mpack_expect_map_range`](../document.lm2#L4748):**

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

**C implementation:** [mpack-expect.c:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-303)

Source: [mpack-expect.h:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-655) · [LMX adapter: document.lm2:4730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4730) · [mpack-expect.h:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-672) · [LMX adapter: document.lm2:4730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4730)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:672 (mpack: mpack_expect_map_range)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-672) · [LMX adapter: document.lm2:4730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4730)


<a id="method-capi_8e8b572be8ba15ca"></a>
## `mpack_expect_nil`

Reads a nil, raising `mpack_error_type` if the value is not nil.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

```c
void mpack_expect_nil ( mpack_reader_t * reader )
```

**Native result:** `void`.

**Call shape [`mpack_expect_nil`](../document.lm2#L6727):**

```lm2
document\binary\mpack\mpack_expect_nil(input_reader)
```

<details>
<summary>Details from the library documentation</summary>

Other Basic Types

</details>

**C implementation:** [mpack-expect.c:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-322)

Source: [mpack-expect.c:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-320) · [mpack-expect.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-575) · [LMX adapter: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679) · [mpack-expect.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-578) · [LMX adapter: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:578 (mpack: mpack_expect_nil)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-578) · [LMX adapter: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679)


<a id="method-capi_2d6645d0c452875a"></a>
## `mpack_expect_raw_double`

Reads a double as a raw uint64_t. The underlying value must be a double, not a float or an integer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `uint64_t`.

```c
uint64_t mpack_expect_raw_double ( mpack_reader_t * reader )
```

**Native result:** `uint64_t`.

**Call shape [`mpack_expect_raw_double`](../document.lm2#L6659):**

```lm2
document\binary\mpack\mpack_expect_raw_double(input_reader)
```

<details>
<summary>Details from the library documentation</summary>

mpack_error_type if the underlying value is not a double.

</details>

**C implementation:** [mpack-expect.c:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-250)

Source: [mpack-expect.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-206) · [LMX adapter: document.lm2:6653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6653) · [mpack-expect.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-212) · [LMX adapter: document.lm2:6653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6653)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:212 (mpack: mpack_expect_raw_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-212) · [LMX adapter: document.lm2:6653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6653)


<a id="method-capi_a4c9af48cacde3dd"></a>
## `mpack_expect_raw_float`

Reads a float as a raw uint32_t. The underlying value must be a float, not a double or an integer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `uint32_t`.

```c
uint32_t mpack_expect_raw_float ( mpack_reader_t * reader )
```

**Native result:** `uint32_t`.

**Call shape [`mpack_expect_raw_float`](../document.lm2#L6637):**

```lm2
document\binary\mpack\mpack_expect_raw_float(input_reader)
```

<details>
<summary>Details from the library documentation</summary>

mpack_error_type if the underlying value is not a float.

</details>

**C implementation:** [mpack-expect.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-240)

Source: [mpack-expect.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-196) · [LMX adapter: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6613) · [mpack-expect.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-202) · [LMX adapter: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6613)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:202 (mpack: mpack_expect_raw_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-202) · [LMX adapter: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6613)


<a id="method-capi_53a88264dfa354b5"></a>
## `mpack_expect_str`

Reads the start of a string, returning its size in bytes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `uint32_t`.

```c
uint32_t mpack_expect_str ( mpack_reader_t * reader )
```

**Native result:** `uint32_t`.

**Call shape [`mpack_expect_str`](../document.lm2#L6643):**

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

**C implementation:** [mpack-expect.c:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-491)

Source: [mpack-expect.c:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-489) · [mpack-expect.h:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-925) · [LMX adapter: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6613) · [mpack-expect.h:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-936) · [LMX adapter: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6613)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:936 (mpack: mpack_expect_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-936) · [LMX adapter: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6613)


<a id="method-capi_af21388162d283a7"></a>
## `mpack_expect_str_buf`

Reads a string of at most the given size, writing it into the given buffer and returning its size in bytes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `buf` | `@char` | Destination for decoded payload bytes; C-string variants append a terminating zero. † |
| `bufsize` | `size_t` | Length or extent of the data referenced by `buf`. † |

**LMX result type:** `size_t`.

```c
size_t mpack_expect_str_buf ( mpack_reader_t * reader , char * buf , size_t bufsize )
```

**Native result:** `size_t`.

**Call shape [`mpack_expect_str_buf`](../document.lm2#L4133):**

```lm2
document\binary\mpack\mpack_expect_str_buf(input_reader input_buf input_bufsize)
```

<details>
<summary>Details from the library documentation</summary>

This does not add a null-terminator! Use mpack_expect_cstr() to
add a null-terminator.

NUL bytes are allowed in the string, and no encoding checks are done.

</details>

**C implementation:** [mpack-expect.c:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-522)

Source: [mpack-expect.h:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-938) · [LMX adapter: document.lm2:4123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4123) · [mpack-expect.h:947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-947) · [LMX adapter: document.lm2:4123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4123)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:947 (mpack: mpack_expect_str_buf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-947) · [LMX adapter: document.lm2:4123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4123)


<a id="method-capi_b74af754eae42b81"></a>
## `mpack_expect_str_length`

Reads the start of a string, raising an error if its length is not exactly the given number of bytes (not including any null-terminator.)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `count` | `uint32_t` | Required exact payload length in bytes. † |

```c
MPACK_INLINE void mpack_expect_str_length ( mpack_reader_t * reader , uint32_t count )
```

**Native result:** `void`.

**Call shape [`mpack_expect_str_length`](../document.lm2#L4643):**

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

**Implementation in header:** [mpack-expect.h:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-997) · [LMX adapter: document.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4614)

Source: [mpack-expect.h:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-986) · [LMX adapter: document.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4614) · [mpack-expect.h:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-997) · [LMX adapter: document.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4614)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:997 (mpack: mpack_expect_str_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-997) · [LMX adapter: document.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4614)


<a id="method-capi_bae4a17def543ac5"></a>
## `mpack_expect_str_match`

Reads a string, ensuring it exactly matches the given string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `str` | `const: @char` | Character data processed by this text operation. † |
| `length` | `size_t` | Length of the payload or compared string in bytes, excluding any C-string terminator. † |

```c
void mpack_expect_str_match ( mpack_reader_t * reader , const char * str , size_t length )
```

**Native result:** `void`.

**Call shape [`mpack_expect_str_match`](../document.lm2#L3786):**

```lm2
document\binary\mpack\mpack_expect_str_match(input_reader input_str input_length)
```

<details>
<summary>Details from the library documentation</summary>

Remember that maps are unordered in JSON. Don't use this for map keys
unless the map has only a single key!

</details>

**C implementation:** [mpack-expect.c:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-688)

Source: [mpack-expect.h:1002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1002) · [LMX adapter: document.lm2:3777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3777) · [mpack-expect.h:1008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1008) · [LMX adapter: document.lm2:3777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3777)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1008 (mpack: mpack_expect_str_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1008) · [LMX adapter: document.lm2:3777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3777)


<a id="method-capi_566153917c9bf9ac"></a>
## `mpack_expect_str_max`

Reads the start of a string, raising an error if its length is not at most the given number of bytes (not including any null-terminator.)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `maxsize` | `uint32_t` | Maximum permitted payload or allocated string size in bytes; C-string allocation includes the terminating zero. † |

**LMX result type:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_expect_str_max ( mpack_reader_t * reader , uint32_t maxsize )
```

**Native result:** `uint32_t`.

**Call shape [`mpack_expect_str_max`](../document.lm2#L4696):**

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

**Implementation in header:** [mpack-expect.h:977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-977) · [LMX adapter: document.lm2:4678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4678)

Source: [mpack-expect.h:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-966) · [LMX adapter: document.lm2:4678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4678) · [mpack-expect.h:977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-977) · [LMX adapter: document.lm2:4678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4678)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:977 (mpack: mpack_expect_str_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-977) · [LMX adapter: document.lm2:4678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4678)


<a id="method-capi_5fa7a2d8d2b5f434"></a>
## `mpack_expect_tag`

Reads a MessagePack object header (an MPack tag), expecting it to exactly match the given tag.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `tag` | `mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

```c
void mpack_expect_tag ( mpack_reader_t * reader , mpack_tag_t tag )
```

**Native result:** `void`.

**Call shape [`mpack_expect_tag`](../document.lm2#L4062):**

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

**C implementation:** [mpack-expect.c:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-710)

Source: [mpack-expect.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1330) · [LMX adapter: document.lm2:4055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4055) · [mpack-expect.h:1347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1347) · [LMX adapter: document.lm2:4055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4055)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1347 (mpack: mpack_expect_tag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1347) · [LMX adapter: document.lm2:4055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4055)


<a id="method-capi_e1b2d28b4599b0a6"></a>
## `mpack_expect_timestamp`

Reads a timestamp.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `mpack_timestamp_t`.

```c
mpack_timestamp_t mpack_expect_timestamp ( mpack_reader_t * reader )
```

**Native result:** `mpack_timestamp_t`.

**Call shape [`mpack_expect_timestamp`](../document.lm2#L6569):**

```lm2
document\binary\mpack\mpack_expect_timestamp(input_reader)
```

<details>
<summary>Details from the library documentation</summary>

note: This requires `MPACK_EXTENSIONS`.

</details>

**C implementation:** [mpack-expect.c:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-345)

Source: [mpack-expect.h:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-607) · [LMX adapter: document.lm2:6563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6563) · [mpack-expect.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-612) · [LMX adapter: document.lm2:6563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6563)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:612 (mpack: mpack_expect_timestamp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-612) · [LMX adapter: document.lm2:6563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6563)


<a id="method-capi_3fc710510143c7a5"></a>
## `mpack_expect_timestamp_truncate`

Reads a timestamp in seconds, truncating the nanoseconds (if any).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `int64_t`.

```c
int64_t mpack_expect_timestamp_truncate ( mpack_reader_t * reader )
```

**Native result:** `int64_t`.

**Call shape [`mpack_expect_timestamp_truncate`](../document.lm2#L6506):**

```lm2
document\binary\mpack\mpack_expect_timestamp_truncate(input_reader)
```

<details>
<summary>Details from the library documentation</summary>

note: This requires `MPACK_EXTENSIONS`.

</details>

**C implementation:** [mpack-expect.c:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-361)

Source: [mpack-expect.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-614) · [LMX adapter: document.lm2:6494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6494) · [mpack-expect.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-619) · [LMX adapter: document.lm2:6494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6494)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:619 (mpack: mpack_expect_timestamp_truncate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-619) · [LMX adapter: document.lm2:6494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6494)


<a id="method-capi_79f2e7587c7af157"></a>
## `mpack_expect_true`

Reads a boolean, raising `mpack_error_type` if its value is not `true.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

```c
void mpack_expect_true ( mpack_reader_t * reader )
```

**Native result:** `void`.

**Call shape [`mpack_expect_true`](../document.lm2#L6733):**

```lm2
document\binary\mpack\mpack_expect_true(input_reader)
```

**C implementation:** [mpack-expect.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-334)

Source: [mpack-expect.h:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-587) · [LMX adapter: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679) · [mpack-expect.h:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-590) · [LMX adapter: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:590 (mpack: mpack_expect_true)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-590) · [LMX adapter: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6679)


<a id="method-capi_09bab1f53ec43ac3"></a>
## `mpack_expect_u16`

Reads a 16-bit unsigned integer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `uint16_t`.

```c
uint16_t mpack_expect_u16 ( mpack_reader_t * reader )
```

**Native result:** `uint16_t`.

**Call shape [`mpack_expect_u16`](../document.lm2#L6609):**

```lm2
document\binary\mpack\mpack_expect_u16(input_reader)
```

<details>
<summary>Details from the library documentation</summary>

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 16-bit unsigned int.

Returns zero if an error occurs.

</details>

**C implementation:** [mpack-expect.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-89)

Source: [mpack-expect.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-79) · [LMX adapter: document.lm2:6603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6603) · [mpack-expect.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-87) · [LMX adapter: document.lm2:6603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6603)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:87 (mpack: mpack_expect_u16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-87) · [LMX adapter: document.lm2:6603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6603)


<a id="method-capi_47fd46011a639476"></a>
## `mpack_expect_u16_max`

Reads a 16-bit unsigned integer, ensuring that it is at most `max_value.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `max_value` | `uint16_t` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `uint16_t`.

```c
MPACK_INLINE uint16_t mpack_expect_u16_max ( mpack_reader_t * reader , uint16_t max_value )
```

**Native result:** `uint16_t`.

**Call shape [`mpack_expect_u16_max`](../document.lm2#L4594):**

```lm2
document\binary\mpack\mpack_expect_u16_max(input_reader input_max_value)
```

<details>
<summary>Details from the library documentation</summary>

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 16-bit unsigned int.

Returns 0 if an error occurs.

</details>

**Implementation in header:** [mpack-expect.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-300) · [LMX adapter: document.lm2:4586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4586)

Source: [mpack-expect.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-292) · [LMX adapter: document.lm2:4586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4586) · [mpack-expect.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-300) · [LMX adapter: document.lm2:4586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4586)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:300 (mpack: mpack_expect_u16_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-300) · [LMX adapter: document.lm2:4586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4586)


<a id="method-capi_4bac13dc6229960b"></a>
## `mpack_expect_u16_range`

Reads a 16-bit unsigned integer, ensuring that it falls within the given range.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `min_value` | `uint16_t` | Lower bound accepted for the MessagePack numeric value. † |
| `max_value` | `uint16_t` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `uint16_t`.

```c
uint16_t mpack_expect_u16_range ( mpack_reader_t * reader , uint16_t min_value , uint16_t max_value )
```

**Native result:** `uint16_t`.

**Call shape [`mpack_expect_u16_range`](../document.lm2#L4609):**

```lm2
document\binary\mpack\mpack_expect_u16_range(input_reader input_min_value input_max_value)
```

<details>
<summary>Details from the library documentation</summary>

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 16-bit unsigned int.

Returns min_value if an error occurs.

</details>

**C implementation:** [mpack-expect.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-287)

Source: [mpack-expect.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-234) · [LMX adapter: document.lm2:4599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4599) · [mpack-expect.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-242) · [LMX adapter: document.lm2:4599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4599)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:242 (mpack: mpack_expect_u16_range)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-242) · [LMX adapter: document.lm2:4599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4599)


<a id="method-capi_75d3b006576e23e5"></a>
## `mpack_expect_u32`

Reads a 32-bit unsigned integer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `uint32_t`.

```c
uint32_t mpack_expect_u32 ( mpack_reader_t * reader )
```

**Native result:** `uint32_t`.

**Call shape [`mpack_expect_u32`](../document.lm2#L6649):**

```lm2
document\binary\mpack\mpack_expect_u32(input_reader)
```

<details>
<summary>Details from the library documentation</summary>

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 32-bit unsigned int.

Returns zero if an error occurs.

</details>

**C implementation:** [mpack-expect.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-102)

Source: [mpack-expect.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-89) · [LMX adapter: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6613) · [mpack-expect.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-97) · [LMX adapter: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6613)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:97 (mpack: mpack_expect_u32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-97) · [LMX adapter: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6613)


<a id="method-capi_84737ce81f332b69"></a>
## `mpack_expect_u32_max`

Reads a 32-bit unsigned integer, ensuring that it is at most `max_value.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `max_value` | `uint32_t` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_expect_u32_max ( mpack_reader_t * reader , uint32_t max_value )
```

**Native result:** `uint32_t`.

**Call shape [`mpack_expect_u32_max`](../document.lm2#L4674):**

```lm2
document\binary\mpack\mpack_expect_u32_max(input_reader input_max_value)
```

<details>
<summary>Details from the library documentation</summary>

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 32-bit unsigned int.

Returns 0 if an error occurs.

</details>

**Implementation in header:** [mpack-expect.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-312) · [LMX adapter: document.lm2:4666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4666)

Source: [mpack-expect.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-304) · [LMX adapter: document.lm2:4666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4666) · [mpack-expect.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-312) · [LMX adapter: document.lm2:4666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4666)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:312 (mpack: mpack_expect_u32_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-312) · [LMX adapter: document.lm2:4666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4666)


<a id="method-capi_f72275830625a29c"></a>
## `mpack_expect_u32_range`

Reads a 32-bit unsigned integer, ensuring that it falls within the given range.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `min_value` | `uint32_t` | Lower bound accepted for the MessagePack numeric value. † |
| `max_value` | `uint32_t` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `uint32_t`.

```c
uint32_t mpack_expect_u32_range ( mpack_reader_t * reader , uint32_t min_value , uint32_t max_value )
```

**Native result:** `uint32_t`.

**Call shape [`mpack_expect_u32_range`](../document.lm2#L4762):**

```lm2
document\binary\mpack\mpack_expect_u32_range(input_reader input_min_value input_max_value)
```

<details>
<summary>Details from the library documentation</summary>

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 32-bit unsigned int.

Returns min_value if an error occurs.

</details>

**C implementation:** [mpack-expect.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-288)

Source: [mpack-expect.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-244) · [LMX adapter: document.lm2:4752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4752) · [mpack-expect.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-252) · [LMX adapter: document.lm2:4752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4752)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:252 (mpack: mpack_expect_u32_range)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-252) · [LMX adapter: document.lm2:4752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4752)


<a id="method-capi_a84ea7f7ebec7c62"></a>
## `mpack_expect_u64`

Reads a 64-bit unsigned integer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `uint64_t`.

```c
uint64_t mpack_expect_u64 ( mpack_reader_t * reader )
```

**Native result:** `uint64_t`.

**Call shape [`mpack_expect_u64`](../document.lm2#L6665):**

```lm2
document\binary\mpack\mpack_expect_u64(input_reader)
```

<details>
<summary>Details from the library documentation</summary>

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 64-bit unsigned int.

Returns zero if an error occurs.

</details>

**C implementation:** [mpack-expect.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-115)

Source: [mpack-expect.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-99) · [LMX adapter: document.lm2:6653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6653) · [mpack-expect.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-107) · [LMX adapter: document.lm2:6653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6653)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:107 (mpack: mpack_expect_u64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-107) · [LMX adapter: document.lm2:6653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6653)


<a id="method-capi_b750c55b3350c29e"></a>
## `mpack_expect_u64_max`

Reads a 64-bit unsigned integer, ensuring that it is at most `max_value.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `max_value` | `uint64_t` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `uint64_t`.

```c
MPACK_INLINE uint64_t mpack_expect_u64_max ( mpack_reader_t * reader , uint64_t max_value )
```

**Native result:** `uint64_t`.

**Call shape [`mpack_expect_u64_max`](../document.lm2#L4775):**

```lm2
document\binary\mpack\mpack_expect_u64_max(input_reader input_max_value)
```

<details>
<summary>Details from the library documentation</summary>

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 64-bit unsigned int.

Returns 0 if an error occurs.

</details>

**Implementation in header:** [mpack-expect.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-324) · [LMX adapter: document.lm2:4767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4767)

Source: [mpack-expect.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-316) · [LMX adapter: document.lm2:4767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4767) · [mpack-expect.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-324) · [LMX adapter: document.lm2:4767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4767)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:324 (mpack: mpack_expect_u64_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-324) · [LMX adapter: document.lm2:4767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4767)


<a id="method-capi_f7491fc550158fc5"></a>
## `mpack_expect_u64_range`

Reads a 64-bit unsigned integer, ensuring that it falls within the given range.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `min_value` | `uint64_t` | Lower bound accepted for the MessagePack numeric value. † |
| `max_value` | `uint64_t` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `uint64_t`.

```c
uint64_t mpack_expect_u64_range ( mpack_reader_t * reader , uint64_t min_value , uint64_t max_value )
```

**Native result:** `uint64_t`.

**Call shape [`mpack_expect_u64_range`](../document.lm2#L4801):**

```lm2
document\binary\mpack\mpack_expect_u64_range(input_reader input_min_value input_max_value)
```

<details>
<summary>Details from the library documentation</summary>

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 64-bit unsigned int.

Returns min_value if an error occurs.

</details>

**C implementation:** [mpack-expect.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-289)

Source: [mpack-expect.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-254) · [LMX adapter: document.lm2:4791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4791) · [mpack-expect.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-262) · [LMX adapter: document.lm2:4791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4791)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:262 (mpack: mpack_expect_u64_range)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-262) · [LMX adapter: document.lm2:4791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4791)


<a id="method-capi_d570d5884efe3c5d"></a>
## `mpack_expect_u8`

Reads an 8-bit unsigned integer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `uint8_t`.

```c
MPACK_SILENCE_WARNINGS_BEGIN MPACK_EXTERN_C_BEGIN uint8_t mpack_expect_u8 ( mpack_reader_t * reader )
```

**Native result:** `uint8_t`.

**Call shape [`mpack_expect_u8`](../document.lm2#L6675):**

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

**C implementation:** [mpack-expect.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-76)

Source: [mpack-expect.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-74) · [mpack-expect.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-69) · [LMX adapter: document.lm2:6669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6669) · [mpack-expect.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-77) · [LMX adapter: document.lm2:6669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6669)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:77 (mpack: mpack_expect_u8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-77) · [LMX adapter: document.lm2:6669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6669)


<a id="method-capi_6403a3d0fc9843b4"></a>
## `mpack_expect_u8_max`

Reads an 8-bit unsigned integer, ensuring that it is at most `max_value.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `max_value` | `uint8_t` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `uint8_t`.

```c
MPACK_INLINE uint8_t mpack_expect_u8_max ( mpack_reader_t * reader , uint8_t max_value )
```

**Native result:** `uint8_t`.

**Call shape [`mpack_expect_u8_max`](../document.lm2#L4814):**

```lm2
document\binary\mpack\mpack_expect_u8_max(input_reader input_max_value)
```

<details>
<summary>Details from the library documentation</summary>

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in an 8-bit unsigned int.

Returns 0 if an error occurs.

</details>

**Implementation in header:** [mpack-expect.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-288) · [LMX adapter: document.lm2:4806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4806)

Source: [mpack-expect.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-280) · [LMX adapter: document.lm2:4806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4806) · [mpack-expect.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-288) · [LMX adapter: document.lm2:4806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4806)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:288 (mpack: mpack_expect_u8_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-288) · [LMX adapter: document.lm2:4806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4806)


<a id="method-capi_9054a6c98d5921b6"></a>
## `mpack_expect_u8_range`

Reads an 8-bit unsigned integer, ensuring that it falls within the given range.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `min_value` | `uint8_t` | Lower bound accepted for the MessagePack numeric value. † |
| `max_value` | `uint8_t` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `uint8_t`.

```c
uint8_t mpack_expect_u8_range ( mpack_reader_t * reader , uint8_t min_value , uint8_t max_value )
```

**Native result:** `uint8_t`.

**Call shape [`mpack_expect_u8_range`](../document.lm2#L4829):**

```lm2
document\binary\mpack\mpack_expect_u8_range(input_reader input_min_value input_max_value)
```

<details>
<summary>Details from the library documentation</summary>

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in an 8-bit unsigned int.

Returns min_value if an error occurs.

</details>

**C implementation:** [mpack-expect.c:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-286)

Source: [mpack-expect.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-224) · [LMX adapter: document.lm2:4819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4819) · [mpack-expect.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-232) · [LMX adapter: document.lm2:4819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4819)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:232 (mpack: mpack_expect_u8_range)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-232) · [LMX adapter: document.lm2:4819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4819)


<a id="method-capi_fc299a26c547ba2b"></a>
## `mpack_expect_uint`

Reads an unsigned int.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `uint`.

```c
MPACK_INLINE unsigned int mpack_expect_uint ( mpack_reader_t * reader )
```

**Native result:** `unsigned int`.

**Call shape [`mpack_expect_uint`](../document.lm2#L6599):**

```lm2
document\binary\mpack\mpack_expect_uint(input_reader)
```

<details>
<summary>Details from the library documentation</summary>

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in an unsigned int.

Returns zero if an error occurs.

</details>

**Implementation in header:** [mpack-expect.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-509) · [LMX adapter: document.lm2:6593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6593)

Source: [mpack-expect.h:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-501) · [LMX adapter: document.lm2:6593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6593) · [mpack-expect.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-509) · [LMX adapter: document.lm2:6593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6593)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:509 (mpack: mpack_expect_uint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-509) · [LMX adapter: document.lm2:6593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6593)


<a id="method-capi_628b53b4d678f805"></a>
## `mpack_expect_uint_match`

Reads an unsigned integer, ensuring that it exactly matches the given value.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `value` | `uint64_t` | Scalar value encoded in the MessagePack output. † |

```c
void mpack_expect_uint_match ( mpack_reader_t * reader , uint64_t value )
```

**Native result:** `void`.

**Call shape [`mpack_expect_uint_match`](../document.lm2#L4786):**

```lm2
document\binary\mpack\mpack_expect_uint_match(input_reader input_value)
```

<details>
<summary>Details from the library documentation</summary>

mpack_error_type is raised if the value is not representable as an unsigned
integer or if it does not exactly match the given value.

Matching Number Functions

</details>

**C implementation:** [mpack-expect.c:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-309)

Source: [mpack-expect.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-307) · [mpack-expect.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-550) · [LMX adapter: document.lm2:4779](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4779) · [mpack-expect.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-556) · [LMX adapter: document.lm2:4779](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4779)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:556 (mpack: mpack_expect_uint_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-556) · [LMX adapter: document.lm2:4779](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4779)


<a id="method-capi_02a4967853584783"></a>
## `mpack_expect_uint_max`

Reads an unsigned integer, ensuring that it is at most `max_value.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `max_value` | `uint` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `uint`.

```c
MPACK_INLINE unsigned int mpack_expect_uint_max ( mpack_reader_t * reader , unsigned int max_value )
```

**Native result:** `unsigned int`.

**Call shape [`mpack_expect_uint_max`](../document.lm2#L4581):**

```lm2
document\binary\mpack\mpack_expect_uint_max(input_reader input_max_value)
```

<details>
<summary>Details from the library documentation</summary>

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in an unsigned int.

Returns 0 if an error occurs.

</details>

**Implementation in header:** [mpack-expect.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-336) · [LMX adapter: document.lm2:4573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4573)

Source: [mpack-expect.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-328) · [LMX adapter: document.lm2:4573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4573) · [mpack-expect.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-336) · [LMX adapter: document.lm2:4573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4573)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:336 (mpack: mpack_expect_uint_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-336) · [LMX adapter: document.lm2:4573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4573)


<a id="method-capi_9304db0c9d430523"></a>
## `mpack_expect_uint_range`

Reads an unsigned integer, ensuring that it falls within the given range.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `min_value` | `uint` | Lower bound accepted for the MessagePack numeric value. † |
| `max_value` | `uint` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `uint`.

```c
MPACK_INLINE unsigned int mpack_expect_uint_range ( mpack_reader_t * reader , unsigned int min_value , unsigned int max_value )
```

**Native result:** `unsigned int`.

**Call shape [`mpack_expect_uint_range`](../document.lm2#L4844):**

```lm2
document\binary\mpack\mpack_expect_uint_range(input_reader input_min_value input_max_value)
```

<details>
<summary>Details from the library documentation</summary>

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in an unsigned int.

Returns min_value if an error occurs.

</details>

**Implementation in header:** [mpack-expect.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-272) · [LMX adapter: document.lm2:4834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4834)

Source: [mpack-expect.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-264) · [LMX adapter: document.lm2:4834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4834) · [mpack-expect.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-272) · [LMX adapter: document.lm2:4834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4834)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:272 (mpack: mpack_expect_uint_range)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-272) · [LMX adapter: document.lm2:4834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4834)


<a id="method-capi_d6ca39c32a2b0212"></a>
## `mpack_expect_utf8`

Reads a string into the given buffer, ensuring it is a valid UTF-8 string and returning its size in bytes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `buf` | `@char` | Destination for decoded payload bytes; C-string variants append a terminating zero. † |
| `bufsize` | `size_t` | Length or extent of the data referenced by `buf`. † |

**LMX result type:** `size_t`.

```c
size_t mpack_expect_utf8 ( mpack_reader_t * reader , char * buf , size_t bufsize )
```

**Native result:** `size_t`.

**Call shape [`mpack_expect_utf8`](../document.lm2#L4141):**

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

**C implementation:** [mpack-expect.c:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-542)

Source: [mpack-expect.h:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-949) · [LMX adapter: document.lm2:4123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4123) · [mpack-expect.h:964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-964) · [LMX adapter: document.lm2:4123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4123)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:964 (mpack: mpack_expect_utf8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-964) · [LMX adapter: document.lm2:4123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4123)


<a id="method-capi_fe8a49510e768682"></a>
## `mpack_expect_utf8_cstr`

Reads a string into the given buffer, ensures it is a valid UTF-8 string without NUL characters, and adds a null-terminator at the end.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `buf` | `@char` | Destination for decoded payload bytes; C-string variants append a terminating zero. † |
| `size` | `size_t` | Capacity of the destination buffer in bytes; C-string variants reserve room for the terminating zero. † |

```c
void mpack_expect_utf8_cstr ( mpack_reader_t * reader , char * buf , size_t size )
```

**Native result:** `void`.

**Call shape [`mpack_expect_utf8_cstr`](../document.lm2#L4180):**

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

**C implementation:** [mpack-expect.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-626)

Source: [mpack-expect.h:1019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1019) · [LMX adapter: document.lm2:4160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4160) · [mpack-expect.h:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1030) · [LMX adapter: document.lm2:4160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4160)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1030 (mpack: mpack_expect_utf8_cstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1030) · [LMX adapter: document.lm2:4160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4160)


<a id="method-capi_56d5a1ef07d611bb"></a>
## `mpack_expect_utf8_cstr_alloc`

Reads a string with the given total maximum size (including space for a null-terminator), allocates storage for it, ensures it is valid UTF-8 with no null-bytes, and adds a null-terminator at the end. You assume ownership of the returned pointer if reading succeeds.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `maxsize` | `size_t` | Maximum permitted payload or allocated string size in bytes; C-string allocation includes the terminating zero. † |

**LMX result type:** `@char`.

```c
char * mpack_expect_utf8_cstr_alloc ( mpack_reader_t * reader , size_t maxsize )
```

**Native result:** `char *`.

**Call shape [`mpack_expect_utf8_cstr_alloc`](../document.lm2#L4505):**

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

**C implementation:** [mpack-expect.c:674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-674)

Source: [mpack-expect.h:1047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1047) · [LMX adapter: document.lm2:4484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4484) · [mpack-expect.h:1069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1069) · [LMX adapter: document.lm2:4484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4484)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-expect.h:1069 (mpack: mpack_expect_utf8_cstr_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1069) · [LMX adapter: document.lm2:4484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4484)


<a id="method-capi_d71cbb29de71125c"></a>
## `mpack_finish_array`

Finishes writing an array.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

```c
MPACK_INLINE void mpack_finish_array ( mpack_writer_t * writer )
```

**Native result:** `void`.

**Call shape [`mpack_finish_array`](../document.lm2#L6994):**

```lm2
document\binary\mpack\mpack_finish_array(input_writer)
```

<details>
<summary>Details from the library documentation</summary>

This should be called only after a corresponding call to mpack_start_array()
and after the array contents are written.

In debug mode (or if MPACK_WRITE_TRACKING is not 0), this will track writes
to ensure that the correct number of elements are written.

see: mpack_start_array()

</details>

**Implementation in header:** [mpack-writer.h:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-742) · [LMX adapter: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6979)

Source: [mpack-writer.h:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-731) · [LMX adapter: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6979) · [mpack-writer.h:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-742) · [LMX adapter: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6979)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_7ccd7367ff5cd067"></a>
## `mpack_finish_bin`

Finishes writing a binary blob.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

```c
MPACK_INLINE void mpack_finish_bin ( mpack_writer_t * writer )
```

**Native result:** `void`.

**Call shape [`mpack_finish_bin`](../document.lm2#L7000):**

```lm2
document\binary\mpack\mpack_finish_bin(input_writer)
```

<details>
<summary>Details from the library documentation</summary>

This should be called only after a corresponding call to mpack_start_bin()
and after the binary bytes are written with mpack_write_bytes().

This will track writes to ensure that the correct number of bytes are written.

see: mpack_start_bin()
see: mpack_write_bytes()

</details>

**Implementation in header:** [mpack-writer.h:1050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1050) · [LMX adapter: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6979)

Source: [mpack-writer.h:1039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1039) · [LMX adapter: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6979) · [mpack-writer.h:1050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1050) · [LMX adapter: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6979)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2a8809877d0dec24"></a>
## `mpack_finish_ext`

Finishes writing an extended type binary data blob.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

```c
MPACK_INLINE void mpack_finish_ext ( mpack_writer_t * writer )
```

**Native result:** `void`.

**Call shape [`mpack_finish_ext`](../document.lm2#L7006):**

```lm2
document\binary\mpack\mpack_finish_ext(input_writer)
```

<details>
<summary>Details from the library documentation</summary>

This should be called only after a corresponding call to mpack_start_bin()
and after the binary bytes are written with mpack_write_bytes().

This will track writes to ensure that the correct number of bytes are written.

note: This requires `MPACK_EXTENSIONS`.

see: mpack_start_ext()
see: mpack_write_bytes()

</details>

**Implementation in header:** [mpack-writer.h:1068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1068) · [LMX adapter: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6979)

Source: [mpack-writer.h:1055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1055) · [LMX adapter: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6979) · [mpack-writer.h:1068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1068) · [LMX adapter: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6979)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_9e61dcedef2fc997"></a>
## `mpack_finish_map`

Finishes writing a map.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

```c
MPACK_INLINE void mpack_finish_map ( mpack_writer_t * writer )
```

**Native result:** `void`.

**Call shape [`mpack_finish_map`](../document.lm2#L7012):**

```lm2
document\binary\mpack\mpack_finish_map(input_writer)
```

<details>
<summary>Details from the library documentation</summary>

This should be called only after a corresponding call to mpack_start_map()
and after the map contents are written.

In debug mode (or if MPACK_WRITE_TRACKING is not 0), this will track writes
to ensure that the correct number of elements are written.

see: mpack_start_map()

</details>

**Implementation in header:** [mpack-writer.h:758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-758) · [LMX adapter: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6979)

Source: [mpack-writer.h:747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-747) · [LMX adapter: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6979) · [mpack-writer.h:758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-758) · [LMX adapter: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6979)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_9b51951e7af6ef4c"></a>
## `mpack_finish_str`

Finishes writing a string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

```c
MPACK_INLINE void mpack_finish_str ( mpack_writer_t * writer )
```

**Native result:** `void`.

**Call shape [`mpack_finish_str`](../document.lm2#L7018):**

```lm2
document\binary\mpack\mpack_finish_str(input_writer)
```

<details>
<summary>Details from the library documentation</summary>

This should be called only after a corresponding call to mpack_start_str()
and after the string bytes are written with mpack_write_bytes().

This will track writes to ensure that the correct number of elements are written.

see: mpack_start_str()
see: mpack_write_bytes()

</details>

**Implementation in header:** [mpack-writer.h:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1035) · [LMX adapter: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6979)

Source: [mpack-writer.h:1024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1024) · [LMX adapter: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6979) · [mpack-writer.h:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1035) · [LMX adapter: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6979)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_614d576dd6da1bd1"></a>
## `mpack_finish_type`

Finishes writing the given compound type.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `type` | `mpack_type_t` | MessagePack container or payload type whose open/close state is tracked. † |

```c
MPACK_INLINE void mpack_finish_type ( mpack_writer_t * writer , mpack_type_t type )
```

**Native result:** `void`.

**Call shape [`mpack_finish_type`](../document.lm2#L5449):**

```lm2
document\binary\mpack\mpack_finish_type(input_writer input_type)
```

<details>
<summary>Details from the library documentation</summary>

This will track writes to ensure that the correct number of elements
or bytes are written.

This can be called with the appropriate type instead the corresponding
mpack_finish_*() function if you want to finish a dynamic type.

</details>

**Implementation in header:** [mpack-writer.h:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1082) · [LMX adapter: document.lm2:5442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5442)

Source: [mpack-writer.h:1073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1073) · [LMX adapter: document.lm2:5442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5442) · [mpack-writer.h:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1082) · [LMX adapter: document.lm2:5442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5442)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_ac084f2e86f8c33d"></a>
## `mpack_load_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @char` | Source bytes containing the MessagePack numeric representation to load. † |

**LMX result type:** `double`.

```c
MPACK_INLINE double mpack_load_double ( const char * p )
```

**Native result:** `double`.

**Call shape [`mpack_load_double`](../document.lm2#L2787):**

```lm2
document\binary\mpack\mpack_load_double(input_p)
```

**Implementation in header:** [mpack-common.h:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-961) · [LMX adapter: document.lm2:2782](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2782)

Source: [mpack-common.h:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-961) · [LMX adapter: document.lm2:2782](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2782)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:961 (mpack: mpack_load_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-961) · [LMX adapter: document.lm2:2782](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2782)


<a id="method-capi_d6ad5b8b18ae7ae7"></a>
## `mpack_load_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @char` | Source bytes containing the MessagePack numeric representation to load. † |

**LMX result type:** `float`.

```c
MPACK_INLINE float mpack_load_float ( const char * p )
```

**Native result:** `float`.

**Call shape [`mpack_load_float`](../document.lm2#L2796):**

```lm2
document\binary\mpack\mpack_load_float(input_p)
```

**Implementation in header:** [mpack-common.h:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-948) · [LMX adapter: document.lm2:2791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2791)

Source: [mpack-common.h:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-948) · [LMX adapter: document.lm2:2791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2791)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:948 (mpack: mpack_load_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-948) · [LMX adapter: document.lm2:2791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2791)


<a id="method-capi_ea1d35da5185199d"></a>
## `mpack_load_i16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @char` | Source bytes containing the MessagePack numeric representation to load. † |

**LMX result type:** `int16_t`.

```c
MPACK_INLINE int16_t mpack_load_i16 ( const char * p )
```

**Native result:** `int16_t`.

**Call shape [`mpack_load_i16`](../document.lm2#L2805):**

```lm2
document\binary\mpack\mpack_load_i16(input_p)
```

**Implementation in header:** [mpack-common.h:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-939) · [LMX adapter: document.lm2:2800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2800)

Source: [mpack-common.h:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-939) · [LMX adapter: document.lm2:2800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2800)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:939 (mpack: mpack_load_i16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-939) · [LMX adapter: document.lm2:2800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2800)


<a id="method-capi_81dc0dbe66d1c079"></a>
## `mpack_load_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @char` | Source bytes containing the MessagePack numeric representation to load. † |

**LMX result type:** `int32_t`.

```c
MPACK_INLINE int32_t mpack_load_i32 ( const char * p )
```

**Native result:** `int32_t`.

**Call shape [`mpack_load_i32`](../document.lm2#L2814):**

```lm2
document\binary\mpack\mpack_load_i32(input_p)
```

**Implementation in header:** [mpack-common.h:940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-940) · [LMX adapter: document.lm2:2809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2809)

Source: [mpack-common.h:940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-940) · [LMX adapter: document.lm2:2809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2809)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:940 (mpack: mpack_load_i32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-940) · [LMX adapter: document.lm2:2809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2809)


<a id="method-capi_807438a07dbf2212"></a>
## `mpack_load_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @char` | Source bytes containing the MessagePack numeric representation to load. † |

**LMX result type:** `int64_t`.

```c
MPACK_INLINE int64_t mpack_load_i64 ( const char * p )
```

**Native result:** `int64_t`.

**Call shape [`mpack_load_i64`](../document.lm2#L2823):**

```lm2
document\binary\mpack\mpack_load_i64(input_p)
```

**Implementation in header:** [mpack-common.h:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-941) · [LMX adapter: document.lm2:2818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2818)

Source: [mpack-common.h:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-941) · [LMX adapter: document.lm2:2818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2818)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:941 (mpack: mpack_load_i64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-941) · [LMX adapter: document.lm2:2818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2818)


<a id="method-capi_596d455ce88dd80c"></a>
## `mpack_load_i8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @char` | Source bytes containing the MessagePack numeric representation to load. † |

**LMX result type:** `int8_t`.

```c
MPACK_INLINE int8_t mpack_load_i8 ( const char * p )
```

**Native result:** `int8_t`.

**Call shape [`mpack_load_i8`](../document.lm2#L2832):**

```lm2
document\binary\mpack\mpack_load_i8(input_p)
```

**Implementation in header:** [mpack-common.h:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-938) · [LMX adapter: document.lm2:2827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2827)

Source: [mpack-common.h:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-938) · [LMX adapter: document.lm2:2827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2827)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:938 (mpack: mpack_load_i8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-938) · [LMX adapter: document.lm2:2827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2827)


<a id="method-capi_ee5b3617036a9f8a"></a>
## `mpack_load_u16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @char` | Source bytes containing the MessagePack numeric representation to load. † |

**LMX result type:** `uint16_t`.

```c
MPACK_INLINE uint16_t mpack_load_u16 ( const char * p )
```

**Native result:** `uint16_t`.

**Call shape [`mpack_load_u16`](../document.lm2#L2841):**

```lm2
document\binary\mpack\mpack_load_u16(input_p)
```

**Implementation in header:** [mpack-common.h:851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-851) · [LMX adapter: document.lm2:2836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2836)

Source: [mpack-common.h:851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-851) · [LMX adapter: document.lm2:2836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2836)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:851 (mpack: mpack_load_u16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-851) · [LMX adapter: document.lm2:2836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2836)


<a id="method-capi_fabc9d138d370636"></a>
## `mpack_load_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @char` | Source bytes containing the MessagePack numeric representation to load. † |

**LMX result type:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_load_u32 ( const char * p )
```

**Native result:** `uint32_t`.

**Call shape [`mpack_load_u32`](../document.lm2#L2850):**

```lm2
document\binary\mpack\mpack_load_u32(input_p)
```

**Implementation in header:** [mpack-common.h:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-862) · [LMX adapter: document.lm2:2845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2845)

Source: [mpack-common.h:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-862) · [LMX adapter: document.lm2:2845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2845)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:862 (mpack: mpack_load_u32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-862) · [LMX adapter: document.lm2:2845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2845)


<a id="method-capi_ea2de03725d4048e"></a>
## `mpack_load_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @char` | Source bytes containing the MessagePack numeric representation to load. † |

**LMX result type:** `uint64_t`.

```c
MPACK_INLINE uint64_t mpack_load_u64 ( const char * p )
```

**Native result:** `uint64_t`.

**Call shape [`mpack_load_u64`](../document.lm2#L2859):**

```lm2
document\binary\mpack\mpack_load_u64(input_p)
```

**Implementation in header:** [mpack-common.h:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-875) · [LMX adapter: document.lm2:2854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2854)

Source: [mpack-common.h:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-875) · [LMX adapter: document.lm2:2854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2854)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:875 (mpack: mpack_load_u64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-875) · [LMX adapter: document.lm2:2854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2854)


<a id="method-capi_64e6d84257f9a2fe"></a>
## `mpack_load_u8`

Helpers to perform unaligned network-endian loads and stores at arbitrary addresses. Byte-swapping builtins are used if they are available and if they improve performance.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @char` | Source bytes containing the MessagePack numeric representation to load. † |

**LMX result type:** `uint8_t`.

```c
MPACK_INLINE uint8_t mpack_load_u8 ( const char * p )
```

**Native result:** `uint8_t`.

**Call shape [`mpack_load_u8`](../document.lm2#L2870):**

```lm2
document\binary\mpack\mpack_load_u8(input_p)
```

<details>
<summary>Details from the library documentation</summary>

These will remain available in the public API so feel free to
use them for other purposes, but they are undocumented.

</details>

**Implementation in header:** [mpack-common.h:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-847) · [LMX adapter: document.lm2:2863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2863)

Source: [mpack-common.h:838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-838) · [LMX adapter: document.lm2:2863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2863) · [mpack-common.h:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-847) · [LMX adapter: document.lm2:2863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2863)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:847 (mpack: mpack_load_u8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-847) · [LMX adapter: document.lm2:2863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2863)


<a id="method-capi_7f3c487420302135"></a>
## `mpack_memcmp`

If we don't have these stdlib functions, we need to define them ourselves. Either way we give them a lowercase name to make the code a bit nicer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s1` | `const: @` | One of the two byte regions compared lexicographically. † |
| `s2` | `const: @` | One of the two byte regions compared lexicographically. † |
| `n` | `size_t` | Number of bytes to compare, copy, move, or fill. † |

**LMX result type:** `int`.

```c
int mpack_memcmp ( const void * s1 , const void * s2 , size_t n )
```

**Native result:** `int`.

**Call shape [`mpack_memcmp`](../document.lm2#L3063):**

```lm2
document\binary\mpack\mpack_memcmp(input_s1 input_s2 input_n)
```

<details>
<summary>Details from the library documentation</summary>

The below are adapted from the C wikibook:
https://en.wikibooks.org/wiki/C_Programming/Strings

</details>

**C implementation:** [mpack-platform.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-143)

Source: [mpack-platform.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-139) · [mpack-platform.h:1744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=en#line-1744) · [LMX adapter: document.lm2:3052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3052) · [mpack-platform.h:1750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=en#line-1750) · [LMX adapter: document.lm2:3052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3052)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_c28efe8fadb386c2"></a>
## `mpack_memcpy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s1` | `void_ptr_MPACK_RESTRICT` | Destination byte region. † |
| `s2` | `const_void_ptr_MPACK_RESTRICT` | Source byte region. † |
| `n` | `size_t` | Number of bytes to compare, copy, move, or fill. † |

**LMX result type:** `@`.

```c
void * mpack_memcpy ( void * MPACK_RESTRICT s1 , const void * MPACK_RESTRICT s2 , size_t n )
```

**Native result:** `void *`.

**Call shape [`mpack_memcpy`](../document.lm2#L5732):**

```lm2
document\binary\mpack\mpack_memcpy(input_s1 input_s2 input_n)
```

**C implementation:** [mpack-platform.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-157)

Source: [mpack-platform.h:1756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=en#line-1756) · [LMX adapter: document.lm2:5723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5723)

**Further reading:** [DevDocs: memcpy (related C operation)](https://devdocs.io/c/string/byte/memcpy) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2fcbb0bef9570f2f"></a>
## `mpack_memmove`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s1` | `@` | Destination byte region. † |
| `s2` | `const: @` | Source byte region. † |
| `n` | `size_t` | Number of bytes to compare, copy, move, or fill. † |

**LMX result type:** `@`.

```c
void * mpack_memmove ( void * s1 , const void * s2 , size_t n )
```

**Native result:** `void *`.

**Call shape [`mpack_memmove`](../document.lm2#L3508):**

```lm2
document\binary\mpack\mpack_memmove(input_s1 input_s2 input_n)
```

**C implementation:** [mpack-platform.c:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-167)

Source: [mpack-platform.h:1762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=en#line-1762) · [LMX adapter: document.lm2:3499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3499)

**Further reading:** [DevDocs: memmove (related C operation)](https://devdocs.io/c/string/byte/memmove) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_be280d428c24c804"></a>
## `mpack_memset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@` | Byte region to fill. † |
| `c` | `int` | Value converted to a byte and repeated throughout the region. † |
| `n` | `size_t` | Number of bytes to compare, copy, move, or fill. † |

**LMX result type:** `@`.

```c
void * mpack_memset ( void * s , int c , size_t n )
```

**Native result:** `void *`.

**Call shape [`mpack_memset`](../document.lm2#L3522):**

```lm2
document\binary\mpack\mpack_memset(input_s input_c input_n)
```

**C implementation:** [mpack-platform.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-183)

Source: [mpack-platform.h:1768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=en#line-1768) · [LMX adapter: document.lm2:3513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3513)

**Further reading:** [DevDocs: memset (related C operation)](https://devdocs.io/c/string/byte/memset) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_9ba97b3760a75dc0"></a>
## `mpack_node`

internal functions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | Parsed MessagePack tree containing the message and its nodes. † |
| `data` | `@mpack_node_data_t` | Parsed node data containing its MessagePack type and scalar value or child references. † |

**LMX result type:** `mpack_node_t`.

```c
MPACK_INLINE mpack_node_t mpack_node ( mpack_tree_t * tree , mpack_node_data_t * data )
```

**Native result:** `mpack_node_t`.

**Call shape [`mpack_node`](../document.lm2#L5102):**

```lm2
document\binary\mpack\mpack_node(input_tree input_data)
```

**Implementation in header:** [mpack-node.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-277) · [LMX adapter: document.lm2:5093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5093)

Source: [mpack-node.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-275) · [LMX adapter: document.lm2:5093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5093) · [mpack-node.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-277) · [LMX adapter: document.lm2:5093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5093)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:277 (mpack: mpack_node)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-277) · [LMX adapter: document.lm2:5093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5093)


<a id="method-capi_79df40cf6e596f3c"></a>
## `mpack_node_array_at`

Returns the node in the given array at the given index. If the node is not an array, `mpack_error_type` is raised and a nil node is returned. If the given index is out of bounds, `mpack_error_data` is raised and a nil node is returned.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `index` | `size_t` | Zero-based index of the array element to access. † |

**LMX result type:** `mpack_node_t`.

```c
mpack_node_t mpack_node_array_at ( mpack_node_t node , size_t index )
```

**Native result:** `mpack_node_t`.

**Call shape [`mpack_node_array_at`](../document.lm2#L3355):**

```lm2
document\binary\mpack\mpack_node_array_at(input_node input_index)
```

**C implementation:** [mpack-node.c:2347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2347)

Source: [mpack-node.h:1241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1241) · [LMX adapter: document.lm2:3345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3345) · [mpack-node.h:1247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1247) · [LMX adapter: document.lm2:3345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3345)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1247 (mpack: mpack_node_array_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1247) · [LMX adapter: document.lm2:3345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3345)


<a id="method-capi_7dae45329ca425ed"></a>
## `mpack_node_array_length`

Returns the length of the given array node. Raises mpack_error_type and returns 0 if the given node is not an array.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `size_t`.

```c
size_t mpack_node_array_length ( mpack_node_t node )
```

**Native result:** `size_t`.

**Call shape [`mpack_node_array_length`](../document.lm2#L5972):**

```lm2
document\binary\mpack\mpack_node_array_length(input_node)
```

**C implementation:** [mpack-node.c:2335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2335)

Source: [mpack-node.h:1235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1235) · [LMX adapter: document.lm2:5965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5965) · [mpack-node.h:1239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1239) · [LMX adapter: document.lm2:5965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5965)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1239 (mpack: mpack_node_array_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1239) · [LMX adapter: document.lm2:5965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5965)


<a id="method-capi_93f14c8e733b5d77"></a>
## `mpack_node_bin_data`

Returns a pointer to the data contained by this bin node.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `const: @char`.

```c
const char * mpack_node_bin_data ( mpack_node_t node )
```

**Native result:** `const char *`.

**Call shape [`mpack_node_bin_data`](../document.lm2#L5784):**

```lm2
document\binary\mpack\mpack_node_bin_data(input_node)
```

<details>
<summary>Details from the library documentation</summary>

The pointer is valid as long as the data backing the tree is valid.

If this node is not a bin, `mpack_error_type` is raised and `NULL` is
returned.

</details>

**C implementation:** [mpack-node.c:2313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2313)

Source: [mpack-node.h:1037](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1037) · [LMX adapter: document.lm2:5778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5778) · [mpack-node.h:1045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1045) · [LMX adapter: document.lm2:5778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5778)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1045 (mpack: mpack_node_bin_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1045) · [LMX adapter: document.lm2:5778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5778)


<a id="method-capi_af3c39b2306fc97e"></a>
## `mpack_node_bin_size`

Returns the number of bytes in the given bin node.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `size_t`.

```c
size_t mpack_node_bin_size ( mpack_node_t node )
```

**Native result:** `size_t`.

**Call shape [`mpack_node_bin_size`](../document.lm2#L5978):**

```lm2
document\binary\mpack\mpack_node_bin_size(input_node)
```

<a id="worked-capi_af3c39b2306fc97e"></a>
**LMX example · `mpack_node_bin_size`**

Compare the result of `mpack_node_bin_size` with a threshold of 16, including the boundary.

```lm2
size_t: measured := document\binary\mpack\mpack_node_bin_size(givenNode)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

<details>
<summary>Details from the library documentation</summary>

This returns zero if the tree is in an error state.

If this node is not a bin, `mpack_error_type` is raised and zero is returned.

</details>

**C implementation:** [mpack-node.c:2324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2324)

Source: [mpack-node.h:974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-974) · [LMX adapter: document.lm2:5965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5965) · [mpack-node.h:981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-981) · [LMX adapter: document.lm2:5965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5965)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:981 (mpack: mpack_node_bin_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-981) · [LMX adapter: document.lm2:5965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5965)


<a id="method-capi_ce02b7a2c86b3c41"></a>
## `mpack_node_bool`

Returns the bool value of the node. If this node is not of the correct type, false is returned and mpack_error_type is raised.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `native_bool`.

```c
bool mpack_node_bool ( mpack_node_t node )
```

**Native result:** `bool`.

**Call shape [`mpack_node_bool`](../document.lm2#L5949):**

```lm2
document\binary\mpack\mpack_node_bool(input_node)
```

**C implementation:** [mpack-node.c:1970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1970)

Source: [mpack-node.h:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-733) · [LMX adapter: document.lm2:5942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5942) · [mpack-node.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-737) · [LMX adapter: document.lm2:5942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5942)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:737 (mpack: mpack_node_bool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-737) · [LMX adapter: document.lm2:5942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5942)


<a id="method-capi_b2b9103f80b2e8fb"></a>
## `mpack_node_check_utf8`

Checks that the given node contains a valid UTF-8 string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | The string node to test |

```c
void mpack_node_check_utf8 ( mpack_node_t node )
```

**Native result:** `void`.

**Call shape [`mpack_node_check_utf8`](../document.lm2#L6081):**

```lm2
document\binary\mpack\mpack_node_check_utf8(input_node)
```

<details>
<summary>Details from the library documentation</summary>

If the string is invalid, this flags an error, which would cause subsequent calls
to mpack_node_str() to return NULL and mpack_node_strlen() to return zero. So you
can check the node for error immediately after calling this, or you can call those
functions to use the data anyway and check for errors later.

mpack_error_type If this node is not a string or does not contain valid UTF-8.

Node Data Functions

see: mpack_node_str()
see: mpack_node_strlen()

</details>

**C implementation:** [mpack-node.c:1488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1488)

Source: [mpack-node.c:1484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1484) · [mpack-node.h:923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-923) · [LMX adapter: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6076) · [mpack-node.h:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-938) · [LMX adapter: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6076)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:938 (mpack: mpack_node_check_utf8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-938) · [LMX adapter: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6076)


<a id="method-capi_cb484e513fece29f"></a>
## `mpack_node_check_utf8_cstr`

Checks that the given node contains a valid UTF-8 string with no NUL bytes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | The string node to test |

```c
void mpack_node_check_utf8_cstr ( mpack_node_t node )
```

**Native result:** `void`.

**Call shape [`mpack_node_check_utf8_cstr`](../document.lm2#L6087):**

```lm2
document\binary\mpack\mpack_node_check_utf8_cstr(input_node)
```

<details>
<summary>Details from the library documentation</summary>

This does not check that the string has a null-terminator! It only checks whether
the string could safely be represented as a C-string by appending a null-terminator.
(If the string does already contain a null-terminator, this will flag an error.)

This is performed automatically by other UTF-8 cstr helper functions. Only
call this if you will do something else with the data directly, but you still
want to ensure it will be valid as a UTF-8 C-string.

mpack_error_type If this node is not a string, does not contain valid UTF-8,
or contains a NUL byte.

see: mpack_node_str()
see: mpack_node_strlen()
see: mpack_node_copy_utf8_cstr()
see: mpack_node_utf8_cstr_alloc()

</details>

**C implementation:** [mpack-node.c:1496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1496)

Source: [mpack-node.h:940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-940) · [LMX adapter: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6076) · [mpack-node.h:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-961) · [LMX adapter: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6076)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:961 (mpack: mpack_node_check_utf8_cstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-961) · [LMX adapter: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6076)


<a id="method-capi_00d8b877bd248087"></a>
## `mpack_node_child`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `child` | `size_t` | Offset of the child node in the parent node's child data. † |

**LMX result type:** `@mpack_node_data_t`.

```c
MPACK_INLINE mpack_node_data_t * mpack_node_child ( mpack_node_t node , size_t child )
```

**Native result:** `mpack_node_data_t *`.

**Call shape [`mpack_node_child`](../document.lm2#L3341):**

```lm2
document\binary\mpack\mpack_node_child(input_node input_child)
```

**Implementation in header:** [mpack-node.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-284) · [LMX adapter: document.lm2:3334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3334)

Source: [mpack-node.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-284) · [LMX adapter: document.lm2:3334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3334)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:284 (mpack: mpack_node_child)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-284) · [LMX adapter: document.lm2:3334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3334)


<a id="method-capi_ffdfde5972b41143"></a>
## `mpack_node_copy_cstr`

Checks that the given node contains a string with no NUL bytes, copies the string into the given buffer, and adds a null terminator.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | The string node from which to copy data |
| `buffer` | `@char` | A buffer in which to copy the node's string |
| `size` | `size_t` | The size of the given buffer |

```c
void mpack_node_copy_cstr ( mpack_node_t node , char * buffer , size_t size )
```

**Native result:** `void`.

**Call shape [`mpack_node_copy_cstr`](../document.lm2#L3320):**

```lm2
document\binary\mpack\mpack_node_copy_cstr(input_node input_buffer input_size)
```

<details>
<summary>Details from the library documentation</summary>

If this node is not of a string type, `mpack_error_type` is raised. If the string
does not fit, `mpack_error_data` is raised.

If any error occurs, the buffer will contain an empty null-terminated string.

</details>

**C implementation:** [mpack-node.c:1555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1555)

Source: [mpack-node.h:1077](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1077) · [LMX adapter: document.lm2:3310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3310) · [mpack-node.h:1090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1090) · [LMX adapter: document.lm2:3310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3310)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1090 (mpack: mpack_node_copy_cstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1090) · [LMX adapter: document.lm2:3310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3310)


<a id="method-capi_c8a4f37271c30ed7"></a>
## `mpack_node_copy_data`

Copies the bytes contained by this node into the given buffer, returning the number of bytes in the node.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | The string node from which to copy data |
| `buffer` | `@char` | A buffer in which to copy the node's bytes |
| `bufsize` | `size_t` | The size of the given buffer |

**LMX result type:** `size_t`.

```c
size_t mpack_node_copy_data ( mpack_node_t node , char * buffer , size_t bufsize )
```

**Result:** The number of bytes in the node, or zero if an error occurs.

**Call shape [`mpack_node_copy_data`](../document.lm2#L3296):**

```lm2
document\binary\mpack\mpack_node_copy_data(input_node input_buffer input_bufsize)
```

<details>
<summary>Details from the library documentation</summary>

mpack_error_type If this node is not a str, bin or ext type
mpack_error_too_big If the string does not fit in the given buffer

</details>

**C implementation:** [mpack-node.c:1504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1504)

Source: [mpack-node.h:1047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1047) · [LMX adapter: document.lm2:3285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3285) · [mpack-node.h:1060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1060) · [LMX adapter: document.lm2:3285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3285)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1060 (mpack: mpack_node_copy_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1060) · [LMX adapter: document.lm2:3285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3285)


<a id="method-capi_8f9c982eb98e40a3"></a>
## `mpack_node_copy_utf8`

Checks that the given node contains a valid UTF-8 string and copies the string into the given buffer, returning the number of bytes in the string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | The string node from which to copy data |
| `buffer` | `@char` | A buffer in which to copy the node's bytes |
| `bufsize` | `size_t` | The size of the given buffer |

**LMX result type:** `size_t`.

```c
size_t mpack_node_copy_utf8 ( mpack_node_t node , char * buffer , size_t bufsize )
```

**Result:** The number of bytes in the node, or zero if an error occurs.

**Call shape [`mpack_node_copy_utf8`](../document.lm2#L3306):**

```lm2
document\binary\mpack\mpack_node_copy_utf8(input_node input_buffer input_bufsize)
```

<details>
<summary>Details from the library documentation</summary>

mpack_error_type If this node is not a string
mpack_error_too_big If the string does not fit in the given buffer

</details>

**C implementation:** [mpack-node.c:1529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1529)

Source: [mpack-node.h:1062](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1062) · [LMX adapter: document.lm2:3285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3285) · [mpack-node.h:1075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1075) · [LMX adapter: document.lm2:3285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3285)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1075 (mpack: mpack_node_copy_utf8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1075) · [LMX adapter: document.lm2:3285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3285)


<a id="method-capi_480aa80db5d7062f"></a>
## `mpack_node_copy_utf8_cstr`

Checks that the given node contains a valid UTF-8 string with no NUL bytes, copies the string into the given buffer, and adds a null terminator.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | The string node from which to copy data |
| `buffer` | `@char` | A buffer in which to copy the node's string |
| `size` | `size_t` | The size of the given buffer |

```c
void mpack_node_copy_utf8_cstr ( mpack_node_t node , char * buffer , size_t size )
```

**Native result:** `void`.

**Call shape [`mpack_node_copy_utf8_cstr`](../document.lm2#L3329):**

```lm2
document\binary\mpack\mpack_node_copy_utf8_cstr(input_node input_buffer input_size)
```

<details>
<summary>Details from the library documentation</summary>

If this node is not of a string type, `mpack_error_type` is raised. If the string
does not fit, `mpack_error_data` is raised.

If any error occurs, the buffer will contain an empty null-terminated string.

</details>

**C implementation:** [mpack-node.c:1589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1589)

Source: [mpack-node.h:1092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1092) · [LMX adapter: document.lm2:3310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3310) · [mpack-node.h:1105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1105) · [LMX adapter: document.lm2:3310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3310)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1105 (mpack: mpack_node_copy_utf8_cstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1105) · [LMX adapter: document.lm2:3310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3310)


<a id="method-capi_8d0c2fe08085358d"></a>
## `mpack_node_cstr_alloc`

Allocates a new null-terminated string using MPACK_MALLOC() with the string contained by this node.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | The node from which to allocate and copy string data |
| `maxsize` | `size_t` | The maximum size to allocate, including the null-terminator |

**LMX result type:** `@char`.

```c
char * mpack_node_cstr_alloc ( mpack_node_t node , size_t maxsize )
```

**Result:** The allocated string, or NULL if any error occurs.

**Call shape [`mpack_node_cstr_alloc`](../document.lm2#L3382):**

```lm2
document\binary\mpack\mpack_node_cstr_alloc(input_node input_maxsize)
```

<details>
<summary>Details from the library documentation</summary>

The allocated string must be freed with MPACK_FREE() (or simply free()
if MPack's allocator hasn't been customized.)

mpack_error_type If this node is not a string or contains NUL bytes
mpack_error_too_big If the size of the string plus null-terminator
is larger than the given maximum size
mpack_error_memory If an allocation failure occurs

</details>

**C implementation:** [mpack-node.c:1654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1654)

Source: [mpack-node.h:1127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1127) · [LMX adapter: document.lm2:3373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3373) · [mpack-node.h:1144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1144) · [LMX adapter: document.lm2:3373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3373)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1144 (mpack: mpack_node_cstr_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1144) · [LMX adapter: document.lm2:3373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3373)


<a id="method-capi_f4196c915908a2a7"></a>
## `mpack_node_data`

Returns a pointer to the data contained by this node.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `const: @char`.

```c
const char * mpack_node_data ( mpack_node_t node )
```

**Native result:** `const char *`.

**Call shape [`mpack_node_data`](../document.lm2#L5790):**

```lm2
document\binary\mpack\mpack_node_data(input_node)
```

<details>
<summary>Details from the library documentation</summary>

NULL is returned.

note: Strings are not null-terminated! Use one of the cstr functions
to get a null-terminated string.

The pointer is valid as long as the data backing the tree is valid.

If this node is not of a str, bin or ext, `mpack_error_type` is raised, and
see: mpack_node_copy_cstr()
see: mpack_node_cstr_alloc()
see: mpack_node_utf8_cstr_alloc()

</details>

**C implementation:** [mpack-node.c:2297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2297)

Source: [mpack-node.h:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1020) · [LMX adapter: document.lm2:5778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5778) · [mpack-node.h:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1035) · [LMX adapter: document.lm2:5778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5778)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1035 (mpack: mpack_node_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1035) · [LMX adapter: document.lm2:5778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5778)


<a id="method-capi_ccd7288e2051b7f7"></a>
## `mpack_node_data_alloc`

Allocates a new chunk of data using MPACK_MALLOC() with the bytes contained by this node.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | The node from which to allocate and copy data |
| `maxsize` | `size_t` | The maximum size to allocate |

**LMX result type:** `@char`.

```c
char * mpack_node_data_alloc ( mpack_node_t node , size_t maxsize )
```

**Result:** The allocated data, or NULL if any error occurs.

**Call shape [`mpack_node_data_alloc`](../document.lm2#L3390):**

```lm2
document\binary\mpack\mpack_node_data_alloc(input_node input_maxsize)
```

<details>
<summary>Details from the library documentation</summary>

The allocated data must be freed with MPACK_FREE() (or simply free()
if MPack's allocator hasn't been customized.)

mpack_error_type If this node is not a str, bin or ext type
mpack_error_too_big If the size of the data is larger than the
given maximum size
mpack_error_memory If an allocation failure occurs

</details>

**C implementation:** [mpack-node.c:1624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1624)

Source: [mpack-node.h:1108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1108) · [LMX adapter: document.lm2:3373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3373) · [mpack-node.h:1125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1125) · [LMX adapter: document.lm2:3373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3373)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1125 (mpack: mpack_node_data_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1125) · [LMX adapter: document.lm2:3373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3373)


<a id="method-capi_20f98a896add7a56"></a>
## `mpack_node_data_len`

Returns the length of the given str, bin or ext node.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `uint32_t`.

```c
uint32_t mpack_node_data_len ( mpack_node_t node )
```

**Native result:** `uint32_t`.

**Call shape [`mpack_node_data_len`](../document.lm2#L6022):**

```lm2
document\binary\mpack\mpack_node_data_len(input_node)
```

<details>
<summary>Details from the library documentation</summary>

This returns zero if the tree is in an error state.

If this node is not a str, bin or ext, `mpack_error_type` is raised and zero
is returned.

</details>

**C implementation:** [mpack-node.c:2258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2258)

Source: [mpack-node.h:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-983) · [LMX adapter: document.lm2:6016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6016) · [mpack-node.h:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-991) · [LMX adapter: document.lm2:6016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6016)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:991 (mpack: mpack_node_data_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-991) · [LMX adapter: document.lm2:6016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6016)


<a id="method-capi_6aac51c75d0f5278"></a>
## `mpack_node_double`

Returns the double value of the node. The underlying value can be an integer, float or double; the value is converted to a double.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `double`.

```c
double mpack_node_double ( mpack_node_t node )
```

**Native result:** `double`.

**Call shape [`mpack_node_double`](../document.lm2#L5807):**

```lm2
document\binary\mpack\mpack_node_double(input_node)
```

<details>
<summary>Details from the library documentation</summary>

mpack_error_type if the underlying value is not a float, double or integer.

note: Reading a very large integer with this function can incur a
loss of precision.

</details>

**C implementation:** [mpack-node.c:2173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2173)

Source: [mpack-node.h:831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-831) · [LMX adapter: document.lm2:5800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5800) · [mpack-node.h:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-840) · [LMX adapter: document.lm2:5800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5800)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:840 (mpack: mpack_node_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-840) · [LMX adapter: document.lm2:5800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5800)


<a id="method-capi_6bb53feff265e377"></a>
## `mpack_node_double_strict`

Returns the double value of the node. The underlying value must be a float or double, not an integer. This ensures no loss of precision can occur.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `double`.

```c
double mpack_node_double_strict ( mpack_node_t node )
```

**Native result:** `double`.

**Call shape [`mpack_node_double_strict`](../document.lm2#L5814):**

```lm2
document\binary\mpack\mpack_node_double_strict(input_node)
```

<details>
<summary>Details from the library documentation</summary>

mpack_error_type if the underlying value is not a float or double.

</details>

**C implementation:** [mpack-node.c:2205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2205)

Source: [mpack-node.h:854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-854) · [LMX adapter: document.lm2:5800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5800) · [mpack-node.h:860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-860) · [LMX adapter: document.lm2:5800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5800)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:860 (mpack: mpack_node_double_strict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-860) · [LMX adapter: document.lm2:5800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5800)


<a id="method-capi_16ca5f6cda78d682"></a>
## `mpack_node_enum`

Searches the given string array for a string matching the given node and returns its index.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | The node |
| `strings` | `const: @[]@char` | An array of expected strings of length count |
| `count` | `size_t` | The number of strings |

**LMX result type:** `size_t`.

```c
size_t mpack_node_enum ( mpack_node_t node , const char * strings [ ] , size_t count )
```

**Result:** The index of the matched string, or `count` in case of error

**Upstream example:**

```c
typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
const char* fruits[] = {"apple", "banana", "orange"};

fruit_t fruit = (fruit_t)mpack_node_enum(node, fruits, COUNT);
```

**Call shape [`mpack_node_enum`](../document.lm2#L3140):**

```lm2
document\binary\mpack\mpack_node_enum(input_node input_strings input_count)
```

<details>
<summary>Details from the library documentation</summary>

If the node does not match any of the given strings,
mpack_error_type is flagged. Use mpack_node_enum_optional()
if you want to allow values other than the given strings.

If any error occurs or if the tree is in an error state, `count`
is returned.

This can be used to quickly parse a string into an enum when the
enum values range from 0 to `count`-1. If the last value in the
enum is a special "count" value, it can be passed as the count,
and the return value can be cast directly to the enum type.

</details>

**C implementation:** [mpack-node.c:1927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1927)

Source: [mpack-node.h:1167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1167) · [LMX adapter: document.lm2:3129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3129) · [mpack-node.h:1195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1195) · [LMX adapter: document.lm2:3129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3129)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1195 (mpack: mpack_node_enum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1195) · [LMX adapter: document.lm2:3129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3129)


<a id="method-capi_6f94fe316114a355"></a>
## `mpack_node_enum_optional`

Searches the given string array for a string matching the given node, returning its index or `count` if no strings match.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | The node |
| `strings` | `const: @[]@char` | An array of expected strings of length count |
| `count` | `size_t` | The number of strings |

**LMX result type:** `size_t`.

```c
size_t mpack_node_enum_optional ( mpack_node_t node , const char * strings [ ] , size_t count )
```

**Result:** The index of the matched string, or `count` in case of error

**Upstream example:**

```c
typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
const char* fruits[] = {"apple", "banana", "orange"};

fruit_t fruit = (fruit_t)mpack_node_enum_optional(node, fruits, COUNT);
```

**Call shape [`mpack_node_enum_optional`](../document.lm2#L3150):**

```lm2
document\binary\mpack\mpack_node_enum_optional(input_node input_strings input_count)
```

<details>
<summary>Details from the library documentation</summary>

If the value is not a string, or it does not match any of the
given strings, `count` is returned and no error is flagged.

If any error occurs or if the tree is in an error state, `count`
is returned.

This can be used to quickly parse a string into an enum when the
enum values range from 0 to `count`-1. If the last value in the
enum is a special "count" value, it can be passed as the count,
and the return value can be cast directly to the enum type.

</details>

**C implementation:** [mpack-node.c:1901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1901)

Source: [mpack-node.h:1197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1197) · [LMX adapter: document.lm2:3129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3129) · [mpack-node.h:1224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1224) · [LMX adapter: document.lm2:3129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3129)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1224 (mpack: mpack_node_enum_optional)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1224) · [LMX adapter: document.lm2:3129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3129)


<a id="method-capi_530e32f60811d25b"></a>
## `mpack_node_error`

Returns the error state of the node's tree.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `mpack_error_t`.

```c
MPACK_INLINE mpack_error_t mpack_node_error ( mpack_node_t node )
```

**Native result:** `mpack_error_t`.

**Call shape [`mpack_node_error`](../document.lm2#L5908):**

```lm2
document\binary\mpack\mpack_node_error(input_node)
```

**Implementation in header:** [mpack-node.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-619) · [LMX adapter: document.lm2:5902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5902)

Source: [mpack-node.h:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-616) · [LMX adapter: document.lm2:5902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5902) · [mpack-node.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-619) · [LMX adapter: document.lm2:5902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5902)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:619 (mpack: mpack_node_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-619) · [LMX adapter: document.lm2:5902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5902)


<a id="method-capi_16da897cde454de5"></a>
## `mpack_node_exttype`

Returns the extension type of the given ext node.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `int8_t`.

```c
int8_t mpack_node_exttype ( mpack_node_t node )
```

**Native result:** `int8_t`.

**Call shape [`mpack_node_exttype`](../document.lm2#L5891):**

```lm2
document\binary\mpack\mpack_node_exttype(input_node)
```

<details>
<summary>Details from the library documentation</summary>

This returns zero if the tree is in an error state.

note: This requires `MPACK_EXTENSIONS`.

</details>

**C implementation:** [mpack-node.c:2246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2246)

Source: [mpack-node.h:964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-964) · [LMX adapter: document.lm2:5885](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5885) · [mpack-node.h:971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-971) · [LMX adapter: document.lm2:5885](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5885)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:971 (mpack: mpack_node_exttype)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-971) · [LMX adapter: document.lm2:5885](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5885)


<a id="method-capi_164f4814c9a716d7"></a>
## `mpack_node_false`

Checks if the given node is of bool type with value false, raising mpack_error_type otherwise.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

```c
void mpack_node_false ( mpack_node_t node )
```

**Native result:** `void`.

**Call shape [`mpack_node_false`](../document.lm2#L6093):**

```lm2
document\binary\mpack\mpack_node_false(input_node)
```

**C implementation:** [mpack-node.c:1986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1986)

Source: [mpack-node.h:745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-745) · [LMX adapter: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6076) · [mpack-node.h:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-749) · [LMX adapter: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6076)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:749 (mpack: mpack_node_false)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-749) · [LMX adapter: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6076)


<a id="method-capi_287311ae38ac5d6a"></a>
## `mpack_node_flag_error`

Places the node's tree in the given error state, calling the error callback if one is set.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `error` | `mpack_error_t` | MPack error code to describe or record in the object's error state. † |

```c
void mpack_node_flag_error ( mpack_node_t node , mpack_error_t error )
```

**Native result:** `void`.

**Call shape [`mpack_node_flag_error`](../document.lm2#L3239):**

```lm2
document\binary\mpack\mpack_node_flag_error(input_node input_error)
```

<details>
<summary>Details from the library documentation</summary>

This allows you to externally flag errors, for example if you are validating
data as you read it.

If the tree is already in an error state, this call is ignored and no
error callback is called.

Node misc functions

</details>

**C implementation:** [mpack-node.c:1249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1249)

Source: [mpack-node.c:1245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1245) · [mpack-node.h:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-604) · [LMX adapter: document.lm2:3232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3232) · [mpack-node.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-614) · [LMX adapter: document.lm2:3232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3232)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:614 (mpack: mpack_node_flag_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-614) · [LMX adapter: document.lm2:3232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3232)


<a id="method-capi_af0b15b7790bbe91"></a>
## `mpack_node_float`

Returns the float value of the node. The underlying value can be an integer, float or double; the value is converted to a float.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `float`.

```c
float mpack_node_float ( mpack_node_t node )
```

**Native result:** `float`.

**Call shape [`mpack_node_float`](../document.lm2#L5825):**

```lm2
document\binary\mpack\mpack_node_float(input_node)
```

<details>
<summary>Details from the library documentation</summary>

mpack_error_type if the underlying value is not a float, double or integer.

note: Reading a double or a large integer with this function can incur a
loss of precision.

</details>

**C implementation:** [mpack-node.c:2148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2148)

Source: [mpack-node.h:818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-818) · [LMX adapter: document.lm2:5818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5818) · [mpack-node.h:827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-827) · [LMX adapter: document.lm2:5818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5818)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:827 (mpack: mpack_node_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-827) · [LMX adapter: document.lm2:5818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5818)


<a id="method-capi_4b04ad0b331df716"></a>
## `mpack_node_float_strict`

Returns the float value of the node. The underlying value must be a float, not a double or an integer. This ensures no loss of precision can occur.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `float`.

```c
float mpack_node_float_strict ( mpack_node_t node )
```

**Native result:** `float`.

**Call shape [`mpack_node_float_strict`](../document.lm2#L5832):**

```lm2
document\binary\mpack\mpack_node_float_strict(input_node)
```

<details>
<summary>Details from the library documentation</summary>

mpack_error_type if the underlying value is not a float.

</details>

**C implementation:** [mpack-node.c:2192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2192)

Source: [mpack-node.h:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-844) · [LMX adapter: document.lm2:5818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5818) · [mpack-node.h:850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-850) · [LMX adapter: document.lm2:5818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5818)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:850 (mpack: mpack_node_float_strict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-850) · [LMX adapter: document.lm2:5818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5818)


<a id="method-capi_a7ed9dadfaab1940"></a>
## `mpack_node_i16`

Returns the 16-bit signed value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `int16_t`.

```c
int16_t mpack_node_i16 ( mpack_node_t node )
```

**Native result:** `int16_t`.

**Call shape [`mpack_node_i16`](../document.lm2#L5853):**

```lm2
document\binary\mpack\mpack_node_i16(input_node)
```

**C implementation:** [mpack-node.c:2039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2039)

Source: [mpack-node.h:769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-769) · [LMX adapter: document.lm2:5846](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5846) · [mpack-node.h:773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-773) · [LMX adapter: document.lm2:5846](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5846)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:773 (mpack: mpack_node_i16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-773) · [LMX adapter: document.lm2:5846](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5846)


<a id="method-capi_7630c3d72d5f80c0"></a>
## `mpack_node_i32`

Returns the 32-bit signed value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `int32_t`.

```c
int32_t mpack_node_i32 ( mpack_node_t node )
```

**Native result:** `int32_t`.

**Call shape [`mpack_node_i32`](../document.lm2#L5864):**

```lm2
document\binary\mpack\mpack_node_i32(input_node)
```

**C implementation:** [mpack-node.c:2071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2071)

Source: [mpack-node.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-781) · [LMX adapter: document.lm2:5857](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5857) · [mpack-node.h:785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-785) · [LMX adapter: document.lm2:5857](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5857)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:785 (mpack: mpack_node_i32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-785) · [LMX adapter: document.lm2:5857](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5857)


<a id="method-capi_12a442d19496eb1d"></a>
## `mpack_node_i64`

Returns the 64-bit signed value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `int64_t`.

```c
int64_t mpack_node_i64 ( mpack_node_t node )
```

**Native result:** `int64_t`.

**Call shape [`mpack_node_i64`](../document.lm2#L5875):**

```lm2
document\binary\mpack\mpack_node_i64(input_node)
```

**C implementation:** [mpack-node.c:2102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2102)

Source: [mpack-node.h:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-793) · [LMX adapter: document.lm2:5868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5868) · [mpack-node.h:797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-797) · [LMX adapter: document.lm2:5868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5868)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:797 (mpack: mpack_node_i64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-797) · [LMX adapter: document.lm2:5868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5868)


<a id="method-capi_ae4c26f8b0f7656c"></a>
## `mpack_node_i8`

Returns the 8-bit signed value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `int8_t`.

```c
int8_t mpack_node_i8 ( mpack_node_t node )
```

**Native result:** `int8_t`.

**Call shape [`mpack_node_i8`](../document.lm2#L5898):**

```lm2
document\binary\mpack\mpack_node_i8(input_node)
```

**C implementation:** [mpack-node.c:2007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2007)

Source: [mpack-node.h:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-757) · [LMX adapter: document.lm2:5885](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5885) · [mpack-node.h:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-761) · [LMX adapter: document.lm2:5885](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5885)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:761 (mpack: mpack_node_i8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-761) · [LMX adapter: document.lm2:5885](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5885)


<a id="method-capi_cd7a806da6e72490"></a>
## `mpack_node_int`

Returns the int value of the node.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `int`.

```c
int mpack_node_int ( mpack_node_t node )
```

**Native result:** `int`.

**Call shape [`mpack_node_int`](../document.lm2#L5842):**

```lm2
document\binary\mpack\mpack_node_int(input_node)
```

<details>
<summary>Details from the library documentation</summary>

Returns zero if an error occurs.

mpack_error_type If the node is not an integer type or does not fit in the range of an int

</details>

**C implementation:** [mpack-node.c:2132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2132)

Source: [mpack-node.h:808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-808) · [LMX adapter: document.lm2:5836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5836) · [mpack-node.h:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-815) · [LMX adapter: document.lm2:5836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5836)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:815 (mpack: mpack_node_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-815) · [LMX adapter: document.lm2:5836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5836)


<a id="method-capi_80aa5a21cf072030"></a>
## `mpack_node_is_missing`

Returns true if the given node handle indicates a missing node; false otherwise.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `native_bool`.

```c
bool mpack_node_is_missing ( mpack_node_t node )
```

**Native result:** `bool`.

**Call shape [`mpack_node_is_missing`](../document.lm2#L5955):**

```lm2
document\binary\mpack\mpack_node_is_missing(input_node)
```

<details>
<summary>Details from the library documentation</summary>

To ensure that a node is missing and flag an error otherwise, use
mpack_node_missing().

</details>

**C implementation:** [mpack-node.c:1948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1948)

Source: [mpack-node.h:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-709) · [LMX adapter: document.lm2:5942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5942) · [mpack-node.h:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-715) · [LMX adapter: document.lm2:5942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5942)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:715 (mpack: mpack_node_is_missing)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-715) · [LMX adapter: document.lm2:5942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5942)


<a id="method-capi_e215a315c702297c"></a>
## `mpack_node_is_nil`

Returns true if the given node is a nil node; false otherwise.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `native_bool`.

```c
bool mpack_node_is_nil ( mpack_node_t node )
```

**Native result:** `bool`.

**Call shape [`mpack_node_is_nil`](../document.lm2#L5961):**

```lm2
document\binary\mpack\mpack_node_is_nil(input_node)
```

<details>
<summary>Details from the library documentation</summary>

To ensure that a node is nil and flag an error otherwise, use
mpack_node_nil().

</details>

**C implementation:** [mpack-node.c:1940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1940)

Source: [mpack-node.h:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-701) · [LMX adapter: document.lm2:5942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5942) · [mpack-node.h:707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-707) · [LMX adapter: document.lm2:5942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5942)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:707 (mpack: mpack_node_is_nil)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-707) · [LMX adapter: document.lm2:5942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5942)


<a id="method-capi_7aee2ef055431f3a"></a>
## `mpack_node_map_contains_cstr`

Returns true if the given node map contains exactly one entry with the given null-terminated string key.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `cstr` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
bool mpack_node_map_contains_cstr ( mpack_node_t node , const char * cstr )
```

**Native result:** `bool`.

**Call shape [`mpack_node_map_contains_cstr`](../document.lm2#L3124):**

```lm2
document\binary\mpack\mpack_node_map_contains_cstr(input_node input_cstr)
```

<details>
<summary>Details from the library documentation</summary>

The key must be unique. An error is flagged if the node has multiple
entries with the given key.

mpack_error_type If the node is not a map
mpack_error_data If the node contains more than one entry with the given key

</details>

**C implementation:** [mpack-node.c:1896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1896)

Source: [mpack-node.h:1444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1444) · [LMX adapter: document.lm2:3116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3116) · [mpack-node.h:1454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1454) · [LMX adapter: document.lm2:3116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3116)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1454 (mpack: mpack_node_map_contains_cstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1454) · [LMX adapter: document.lm2:3116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3116)


<a id="method-capi_49d24221fa5ea29c"></a>
## `mpack_node_map_contains_int`

Returns true if the given node map contains exactly one entry with the given integer key.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `num` | `int64_t` | Integer map key to look up. † |

**LMX result type:** `native_bool`.

```c
bool mpack_node_map_contains_int ( mpack_node_t node , int64_t num )
```

**Native result:** `bool`.

**Call shape [`mpack_node_map_contains_int`](../document.lm2#L3227):**

```lm2
document\binary\mpack\mpack_node_map_contains_int(input_node input_num)
```

<details>
<summary>Details from the library documentation</summary>

The key must be unique. An error is flagged if the node has multiple
entries with the given key.

mpack_error_type If the node is not a map
mpack_error_data If the node contains more than one entry with the given key

</details>

**C implementation:** [mpack-node.c:1884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1884)

Source: [mpack-node.h:1408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1408) · [LMX adapter: document.lm2:3219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3219) · [mpack-node.h:1418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1418) · [LMX adapter: document.lm2:3219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3219)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1418 (mpack: mpack_node_map_contains_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1418) · [LMX adapter: document.lm2:3219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3219)


<a id="method-capi_9b48f7ccf16fea57"></a>
## `mpack_node_map_contains_str`

Returns true if the given node map contains exactly one entry with the given string key.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `str` | `const: @char` | Character data processed by this text operation. † |
| `length` | `size_t` | Byte length of the string key, excluding a C-string terminator. † |

**LMX result type:** `native_bool`.

```c
bool mpack_node_map_contains_str ( mpack_node_t node , const char * str , size_t length )
```

**Native result:** `bool`.

**Call shape [`mpack_node_map_contains_str`](../document.lm2#L3191):**

```lm2
document\binary\mpack\mpack_node_map_contains_str(input_node input_str input_length)
```

<details>
<summary>Details from the library documentation</summary>

The key must be unique. An error is flagged if the node has multiple
entries with the given key.

mpack_error_type If the node is not a map
mpack_error_data If the node contains more than one entry with the given key

</details>

**C implementation:** [mpack-node.c:1892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1892)

Source: [mpack-node.h:1432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1432) · [LMX adapter: document.lm2:3181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3181) · [mpack-node.h:1442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1442) · [LMX adapter: document.lm2:3181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3181)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1442 (mpack: mpack_node_map_contains_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1442) · [LMX adapter: document.lm2:3181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3181)


<a id="method-capi_cc8771a224cf82b3"></a>
## `mpack_node_map_contains_uint`

Returns true if the given node map contains exactly one entry with the given unsigned integer key.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `num` | `uint64_t` | Integer map key to look up. † |

**LMX result type:** `native_bool`.

```c
bool mpack_node_map_contains_uint ( mpack_node_t node , uint64_t num )
```

**Native result:** `bool`.

**Call shape [`mpack_node_map_contains_uint`](../document.lm2#L3434):**

```lm2
document\binary\mpack\mpack_node_map_contains_uint(input_node input_num)
```

<details>
<summary>Details from the library documentation</summary>

The key must be unique. An error is flagged if the node has multiple
entries with the given key.

mpack_error_type If the node is not a map
mpack_error_data If the node contains more than one entry with the given key

</details>

**C implementation:** [mpack-node.c:1888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1888)

Source: [mpack-node.h:1420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1420) · [LMX adapter: document.lm2:3426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3426) · [mpack-node.h:1430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1430) · [LMX adapter: document.lm2:3426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3426)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1430 (mpack: mpack_node_map_contains_uint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1430) · [LMX adapter: document.lm2:3426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3426)


<a id="method-capi_e1688af0beb96e2f"></a>
## `mpack_node_map_count`

Returns the number of key/value pairs in the given map node. Raises mpack_error_type and returns 0 if the given node is not a map.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `size_t`.

```c
size_t mpack_node_map_count ( mpack_node_t node )
```

**Native result:** `size_t`.

**Call shape [`mpack_node_map_count`](../document.lm2#L5985):**

```lm2
document\binary\mpack\mpack_node_map_count(input_node)
```

**C implementation:** [mpack-node.c:2364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2364)

Source: [mpack-node.h:1249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1249) · [LMX adapter: document.lm2:5965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5965) · [mpack-node.h:1253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1253) · [LMX adapter: document.lm2:5965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5965)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1253 (mpack: mpack_node_map_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1253) · [LMX adapter: document.lm2:5965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5965)


<a id="method-capi_62e5d3015c2fde2a"></a>
## `mpack_node_map_cstr`

Returns the value node in the given map for the given null-terminated string key.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `cstr` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_cstr ( mpack_node_t node , const char * cstr )
```

**Result:** The value node for the given key, or a nil node in case of error

**Call shape [`mpack_node_map_cstr`](../document.lm2#L3102):**

```lm2
document\binary\mpack\mpack_node_map_cstr(input_node input_cstr)
```

<details>
<summary>Details from the library documentation</summary>

The key must exist within the map. Use mpack_node_map_cstr_optional() to
check for optional keys.

The key must be unique. An error is flagged if the node has multiple
entries with the given key.

mpack_error_type If the node is not a map
mpack_error_data If the node does not contain exactly one entry with the given key

</details>

**C implementation:** [mpack-node.c:1874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1874)

Source: [mpack-node.h:1374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1374) · [LMX adapter: document.lm2:3093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3093) · [mpack-node.h:1389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1389) · [LMX adapter: document.lm2:3093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3093)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1389 (mpack: mpack_node_map_cstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1389) · [LMX adapter: document.lm2:3093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3093)

<a id="scenario-data_mpack_record"></a>
**Write and read a MessagePack record**

Encode a name and retry count as a MessagePack map. Finish writing, parse the binary buffer into a tree and retrieve the values by their string keys.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/document.lm2"
include: "../bindings/extensions/mpack.lm2"

MpackRecord:
    return: int
    run:
        []char: nameKey := "name\0"
        []char: personName := "Ada\0"
        []char: retriesKey := "retries\0"
        document\binary\mpack\mpack_writer_t: writer
        document\binary\mpack\mpack_tree_t: tree
        @char: data := 0
        size_t: bytes := 0
        document\binary\mpack_writer_init_growable(@writer, @data, @bytes)
        document\binary\mpack_start_map(@writer, 2)
        document\binary\mpack_write_cstr(@writer, @nameKey[0])
        document\binary\mpack_write_cstr(@writer, @personName[0])
        document\binary\mpack_write_cstr(@writer, @retriesKey[0])
        document\binary\mpack_write_u32(@writer, 4)
        document\binary\mpack_finish_map(@writer)
        Standard\assert(document\binary\mpack_writer_destroy(@writer) = MpackNative\mpack_ok())
        Standard\assert(data != 0 && bytes > 0)
        document\binary\mpack_tree_init_data(@tree, data, bytes)
        document\binary\mpack_tree_parse(@tree)
        Standard\assert(document\binary\mpack_tree_error(@tree) = MpackNative\mpack_ok())
        document\binary\mpack\mpack_node_t: root := document\binary\mpack_tree_root(@tree)
        document\binary\mpack\mpack_node_t: name := document\binary\mpack_node_map_cstr(root, @nameKey[0])
        Standard\assert(document\binary\mpack_node_strlen(name) = 3)
        Standard\assert(Standard\memcmp(document\binary\mpack_node_str(name), "Ada", 3) = 0)
        Standard\assert(document\binary\mpack_node_u32(document\binary\mpack_node_map_cstr(root, @retriesKey[0])) = 4)
        Standard\assert(document\binary\mpack_tree_destroy(@tree) = MpackNative\mpack_ok())
        Standard\free(data)
        Standard\puts("record: Ada, retries: 4")
        return: 0
```

The decoded record contains Ada and a retry count of 4. Destroy the tree before freeing the binary buffer it reads from.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_mpack_record.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_mpack_record.lm3&lang=en&ref=main#line-1)


<a id="method-capi_5dbf72629ba11efd"></a>
## `mpack_node_map_cstr_optional`

Returns the value node in the given map for the given null-terminated string key, or a missing node if the map does not contain the given key.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `cstr` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_cstr_optional ( mpack_node_t node , const char * cstr )
```

**Result:** The value node for the given key, or a missing node if the key does
not exist, or a nil node in case of error

**Call shape [`mpack_node_map_cstr_optional`](../document.lm2#L3112):**

```lm2
document\binary\mpack\mpack_node_map_cstr_optional(input_node input_cstr)
```

<details>
<summary>Details from the library documentation</summary>

The key must be unique. An error is flagged if the node has multiple
entries with the given key.

mpack_error_type If the node is not a map
mpack_error_data If the node contains more than one entry with the given key

see: mpack_node_is_missing()

</details>

**C implementation:** [mpack-node.c:1879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1879)

Source: [mpack-node.h:1391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1391) · [LMX adapter: document.lm2:3093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3093) · [mpack-node.h:1406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1406) · [LMX adapter: document.lm2:3093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3093)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1406 (mpack: mpack_node_map_cstr_optional)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1406) · [LMX adapter: document.lm2:3093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3093)


<a id="method-capi_267a029e11ae0277"></a>
## `mpack_node_map_int`

Returns the value node in the given map for the given integer key.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `num` | `int64_t` | Integer map key to look up. † |

**LMX result type:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_int ( mpack_node_t node , int64_t num )
```

**Result:** The value node for the given key, or a nil node in case of error

**Call shape [`mpack_node_map_int`](../document.lm2#L3205):**

```lm2
document\binary\mpack\mpack_node_map_int(input_node input_num)
```

<details>
<summary>Details from the library documentation</summary>

The key must exist within the map. Use mpack_node_map_int_optional() to
check for optional keys.

The key must be unique. An error is flagged if the node has multiple
entries with the given key.

mpack_error_type If the node is not a map
mpack_error_data If the node does not contain exactly one entry with the given key

</details>

**C implementation:** [mpack-node.c:1850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1850)

Source: [mpack-node.h:1275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1275) · [LMX adapter: document.lm2:3196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3196) · [mpack-node.h:1289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1289) · [LMX adapter: document.lm2:3196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3196)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1289 (mpack: mpack_node_map_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1289) · [LMX adapter: document.lm2:3196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3196)


<a id="method-capi_14c75f56627f68b5"></a>
## `mpack_node_map_int_optional`

Returns the value node in the given map for the given integer key, or a missing node if the map does not contain the given key.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `num` | `int64_t` | Integer map key to look up. † |

**LMX result type:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_int_optional ( mpack_node_t node , int64_t num )
```

**Result:** The value node for the given key, or a missing node if the key does
not exist, or a nil node in case of error

**Call shape [`mpack_node_map_int_optional`](../document.lm2#L3215):**

```lm2
document\binary\mpack\mpack_node_map_int_optional(input_node input_num)
```

<details>
<summary>Details from the library documentation</summary>

The key must be unique. An error is flagged if the node has multiple
entries with the given key.

mpack_error_type If the node is not a map
mpack_error_data If the node contains more than one entry with the given key

see: mpack_node_is_missing()

</details>

**C implementation:** [mpack-node.c:1854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1854)

Source: [mpack-node.h:1291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1291) · [LMX adapter: document.lm2:3196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3196) · [mpack-node.h:1306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1306) · [LMX adapter: document.lm2:3196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3196)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1306 (mpack: mpack_node_map_int_optional)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1306) · [LMX adapter: document.lm2:3196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3196)


<a id="method-capi_50280feed42a49a1"></a>
## `mpack_node_map_key_at`

Returns the key node in the given map at the given index.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `index` | `size_t` | Zero-based index of a key/value pair in the map. † |

**LMX result type:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_key_at ( mpack_node_t node , size_t index )
```

**Native result:** `mpack_node_t`.

**Call shape [`mpack_node_map_key_at`](../document.lm2#L3362):**

```lm2
document\binary\mpack\mpack_node_map_key_at(input_node input_index)
```

<details>
<summary>Details from the library documentation</summary>

A nil node is returned in case of error.

mpack_error_type if the node is not a map
mpack_error_data if the given index is out of bounds

</details>

**C implementation:** [mpack-node.c:2394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2394)

Source: [mpack-node.h:1255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1255) · [LMX adapter: document.lm2:3345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3345) · [mpack-node.h:1263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1263) · [LMX adapter: document.lm2:3345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3345)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1263 (mpack: mpack_node_map_key_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1263) · [LMX adapter: document.lm2:3345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3345)


<a id="method-capi_be5967df3d5709d6"></a>
## `mpack_node_map_str`

Returns the value node in the given map for the given string key.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `str` | `const: @char` | Character data processed by this text operation. † |
| `length` | `size_t` | Byte length of the string key, excluding a C-string terminator. † |

**LMX result type:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_str ( mpack_node_t node , const char * str , size_t length )
```

**Result:** The value node for the given key, or a nil node in case of error

**Call shape [`mpack_node_map_str`](../document.lm2#L3166):**

```lm2
document\binary\mpack\mpack_node_map_str(input_node input_str input_length)
```

<details>
<summary>Details from the library documentation</summary>

The key must exist within the map. Use mpack_node_map_str_optional() to
check for optional keys.

The key must be unique. An error is flagged if the node has multiple
entries with the given key.

mpack_error_type If the node is not a map
mpack_error_data If the node does not contain exactly one entry with the given key

</details>

**C implementation:** [mpack-node.c:1866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1866)

Source: [mpack-node.h:1341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1341) · [LMX adapter: document.lm2:3155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3155) · [mpack-node.h:1355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1355) · [LMX adapter: document.lm2:3155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3155)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1355 (mpack: mpack_node_map_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1355) · [LMX adapter: document.lm2:3155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3155)


<a id="method-capi_3bc6b4d00a11c600"></a>
## `mpack_node_map_str_optional`

Returns the value node in the given map for the given string key, or a missing node if the map does not contain the given key.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `str` | `const: @char` | Character data processed by this text operation. † |
| `length` | `size_t` | Byte length of the string key, excluding a C-string terminator. † |

**LMX result type:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_str_optional ( mpack_node_t node , const char * str , size_t length )
```

**Result:** The value node for the given key, or a missing node if the key does
not exist, or a nil node in case of error

**Call shape [`mpack_node_map_str_optional`](../document.lm2#L3177):**

```lm2
document\binary\mpack\mpack_node_map_str_optional(input_node input_str input_length)
```

<details>
<summary>Details from the library documentation</summary>

The key must be unique. An error is flagged if the node has multiple
entries with the given key.

mpack_error_type If the node is not a map
mpack_error_data If the node contains more than one entry with the given key

see: mpack_node_is_missing()

</details>

**C implementation:** [mpack-node.c:1870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1870)

Source: [mpack-node.h:1357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1357) · [LMX adapter: document.lm2:3155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3155) · [mpack-node.h:1372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1372) · [LMX adapter: document.lm2:3155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3155)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1372 (mpack: mpack_node_map_str_optional)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1372) · [LMX adapter: document.lm2:3155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3155)


<a id="method-capi_29dfc06e65708c01"></a>
## `mpack_node_map_uint`

Returns the value node in the given map for the given unsigned integer key.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `num` | `uint64_t` | Integer map key to look up. † |

**LMX result type:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_uint ( mpack_node_t node , uint64_t num )
```

**Result:** The value node for the given key, or a nil node in case of error

**Call shape [`mpack_node_map_uint`](../document.lm2#L3412):**

```lm2
document\binary\mpack\mpack_node_map_uint(input_node input_num)
```

<details>
<summary>Details from the library documentation</summary>

The key must exist within the map. Use mpack_node_map_uint_optional() to
check for optional keys.

The key must be unique. An error is flagged if the node has multiple
entries with the given key.

mpack_error_type If the node is not a map
mpack_error_data If the node does not contain exactly one entry with the given key

</details>

**C implementation:** [mpack-node.c:1858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1858)

Source: [mpack-node.h:1308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1308) · [LMX adapter: document.lm2:3403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3403) · [mpack-node.h:1322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1322) · [LMX adapter: document.lm2:3403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3403)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1322 (mpack: mpack_node_map_uint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1322) · [LMX adapter: document.lm2:3403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3403)


<a id="method-capi_52ed19c92f1e2d73"></a>
## `mpack_node_map_uint_optional`

Returns the value node in the given map for the given unsigned integer key, or a missing node if the map does not contain the given key.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `num` | `uint64_t` | Integer map key to look up. † |

**LMX result type:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_uint_optional ( mpack_node_t node , uint64_t num )
```

**Result:** The value node for the given key, or a missing node if the key does
not exist, or a nil node in case of error

**Call shape [`mpack_node_map_uint_optional`](../document.lm2#L3422):**

```lm2
document\binary\mpack\mpack_node_map_uint_optional(input_node input_num)
```

<details>
<summary>Details from the library documentation</summary>

The key must be unique. An error is flagged if the node has multiple
entries with the given key.

mpack_error_type If the node is not a map
mpack_error_data If the node contains more than one entry with the given key

see: mpack_node_is_missing()

</details>

**C implementation:** [mpack-node.c:1862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1862)

Source: [mpack-node.h:1324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1324) · [LMX adapter: document.lm2:3403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3403) · [mpack-node.h:1339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1339) · [LMX adapter: document.lm2:3403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3403)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1339 (mpack: mpack_node_map_uint_optional)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1339) · [LMX adapter: document.lm2:3403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3403)


<a id="method-capi_7e696fc0231a534e"></a>
## `mpack_node_map_value_at`

Returns the value node in the given map at the given index.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `index` | `size_t` | Zero-based index of a key/value pair in the map. † |

**LMX result type:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_value_at ( mpack_node_t node , size_t index )
```

**Native result:** `mpack_node_t`.

**Call shape [`mpack_node_map_value_at`](../document.lm2#L3369):**

```lm2
document\binary\mpack\mpack_node_map_value_at(input_node input_index)
```

<details>
<summary>Details from the library documentation</summary>

A nil node is returned in case of error.

mpack_error_type if the node is not a map
mpack_error_data if the given index is out of bounds

</details>

**C implementation:** [mpack-node.c:2398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2398)

Source: [mpack-node.h:1265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1265) · [LMX adapter: document.lm2:3345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3345) · [mpack-node.h:1273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1273) · [LMX adapter: document.lm2:3345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3345)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1273 (mpack: mpack_node_map_value_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1273) · [LMX adapter: document.lm2:3345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3345)


<a id="method-capi_2ac2e5d68a7d174d"></a>
## `mpack_node_missing`

Checks that the given node indicates a missing node, raising @ref mpack_error_type otherwise.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

```c
void mpack_node_missing ( mpack_node_t node )
```

**Native result:** `void`.

**Call shape [`mpack_node_missing`](../document.lm2#L6099):**

```lm2
document\binary\mpack\mpack_node_missing(input_node)
```

<details>
<summary>Details from the library documentation</summary>

Use mpack_node_is_missing() to return whether the node is missing.

</details>

**C implementation:** [mpack-node.c:1963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1963)

Source: [mpack-node.h:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-725) · [LMX adapter: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6076) · [mpack-node.h:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-731) · [LMX adapter: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6076)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:731 (mpack: mpack_node_missing)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-731) · [LMX adapter: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6076)


<a id="method-capi_33554f47e6c5a28f"></a>
## `mpack_node_nil`

Checks that the given node is of nil type, raising `mpack_error_type` otherwise.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

```c
void mpack_node_nil ( mpack_node_t node )
```

**Native result:** `void`.

**Call shape [`mpack_node_nil`](../document.lm2#L6105):**

```lm2
document\binary\mpack\mpack_node_nil(input_node)
```

<details>
<summary>Details from the library documentation</summary>

Use mpack_node_is_nil() to return whether the node is nil.

</details>

**C implementation:** [mpack-node.c:1956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1956)

Source: [mpack-node.h:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-717) · [LMX adapter: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6076) · [mpack-node.h:723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-723) · [LMX adapter: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6076)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:723 (mpack: mpack_node_nil)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-723) · [LMX adapter: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6076)


<a id="method-capi_e76dfc26f5fe8800"></a>
## `mpack_node_print`

Deprecated.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

```c
MPACK_INLINE void mpack_node_print ( mpack_node_t node )
```

**Native result:** `void`.

**Call shape [`mpack_node_print`](../document.lm2#L6111):**

```lm2
document\binary\mpack\mpack_node_print(input_node)
```

<details>
<summary>Details from the library documentation</summary>

deprecated: Renamed to mpack_node_print_to_stdout().

</details>

**Implementation in header:** [mpack-node.h:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-680) · [LMX adapter: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6076)

Source: [mpack-node.h:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-675) · [LMX adapter: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6076) · [mpack-node.h:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-680) · [LMX adapter: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6076)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:680 (mpack: mpack_node_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-680) · [LMX adapter: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6076)


<a id="method-capi_2851b6ad43af7e3c"></a>
## `mpack_node_print_to_buffer`

Converts a node to a pseudo-JSON string for debugging purposes, placing the result in the given buffer with a null-terminator.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `buffer` | `@char` | Destination for the formatted diagnostic text. † |
| `buffer_size` | `size_t` | Length or extent of the data referenced by `buffer`. † |

```c
void mpack_node_print_to_buffer ( mpack_node_t node , char * buffer , size_t buffer_size )
```

**Native result:** `void`.

**Call shape [`mpack_node_print_to_buffer`](../document.lm2#L3281):**

```lm2
document\binary\mpack\mpack_node_print_to_buffer(input_node input_buffer input_buffer_size)
```

<details>
<summary>Details from the library documentation</summary>

If the buffer does not have enough space, the result will be truncated (but
it is guaranteed to be null-terminated.)

This is only available in debug mode, and only if stdio is available (since
it uses snprintf().) It's strictly for debugging purposes.

</details>

**C implementation:** [mpack-node.c:1370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1370)

Source: [mpack-node.h:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-632) · [LMX adapter: document.lm2:3271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3271) · [mpack-node.h:642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-642) · [LMX adapter: document.lm2:3271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3271)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:642 (mpack: mpack_node_print_to_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-642) · [LMX adapter: document.lm2:3271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3271)


<a id="method-capi_3ba239ecef69a9a5"></a>
## `mpack_node_print_to_callback`

Converts a node to pseudo-JSON for debugging purposes, calling the given callback as many times as is necessary to output the character data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `callback` | `mpack_print_callback_t` | Receives successive chunks of the formatted diagnostic text. † |
| `context` | `@` | Application context passed unchanged to the print callback. † |

```c
void mpack_node_print_to_callback ( mpack_node_t node , mpack_print_callback_t callback , void * context )
```

**Native result:** `void`.

**Call shape [`mpack_node_print_to_callback`](../document.lm2#L3254):**

```lm2
document\binary\mpack\mpack_node_print_to_callback(input_node input_callback input_context)
```

<details>
<summary>Details from the library documentation</summary>

No null-terminator or trailing newline will be written.

This is only available in debug mode, and only if stdio is available (since
it uses snprintf().) It's strictly for debugging purposes.

</details>

**C implementation:** [mpack-node.c:1389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1389)

Source: [mpack-node.h:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-644) · [LMX adapter: document.lm2:3244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3244) · [mpack-node.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-653) · [LMX adapter: document.lm2:3244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3244)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:653 (mpack: mpack_node_print_to_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-653) · [LMX adapter: document.lm2:3244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3244)


<a id="method-capi_2acf1e6dcb89e3d6"></a>
## `mpack_node_print_to_file`

Converts a node to pseudo-JSON for debugging purposes and pretty-prints it to the given file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `file` | `@FILE` | C file stream used by the operation. † |

```c
void mpack_node_print_to_file ( mpack_node_t node , FILE * file )
```

**Native result:** `void`.

**Call shape [`mpack_node_print_to_file`](../document.lm2#L3266):**

```lm2
document\binary\mpack\mpack_node_print_to_file(input_node input_file)
```

<details>
<summary>Details from the library documentation</summary>

This is only available in debug mode, and only if stdio is available (since
it uses snprintf().) It's strictly for debugging purposes.

</details>

**C implementation:** [mpack-node.c:1401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1401)

Source: [mpack-node.h:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-655) · [LMX adapter: document.lm2:3259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3259) · [mpack-node.h:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-662) · [LMX adapter: document.lm2:3259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3259)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:662 (mpack: mpack_node_print_to_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-662) · [LMX adapter: document.lm2:3259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3259)


<a id="method-capi_70c1eb797761d023"></a>
## `mpack_node_print_to_stdout`

Converts a node to pseudo-JSON for debugging purposes and pretty-prints it to stdout.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

```c
MPACK_INLINE void mpack_node_print_to_stdout ( mpack_node_t node )
```

**Native result:** `void`.

**Call shape [`mpack_node_print_to_stdout`](../document.lm2#L6117):**

```lm2
document\binary\mpack\mpack_node_print_to_stdout(input_node)
```

<details>
<summary>Details from the library documentation</summary>

This is only available in debug mode, and only if stdio is available (since
it uses snprintf().) It's strictly for debugging purposes.

</details>

**Implementation in header:** [mpack-node.h:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-671) · [LMX adapter: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6076)

Source: [mpack-node.h:664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-664) · [LMX adapter: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6076) · [mpack-node.h:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-671) · [LMX adapter: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6076)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:671 (mpack: mpack_node_print_to_stdout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-671) · [LMX adapter: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6076)


<a id="method-capi_a819f082658d0cf9"></a>
## `mpack_node_raw_double`

Returns the double value of the node as a raw uint64_t. The underlying value must be a double, not a float or an integer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `uint64_t`.

```c
uint64_t mpack_node_raw_double ( mpack_node_t node )
```

**Native result:** `uint64_t`.

**Call shape [`mpack_node_raw_double`](../document.lm2#L6054):**

```lm2
document\binary\mpack\mpack_node_raw_double(input_node)
```

<details>
<summary>Details from the library documentation</summary>

mpack_error_type if the underlying value is not a float or double.

</details>

**C implementation:** [mpack-node.c:2233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2233)

Source: [mpack-node.h:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-874) · [LMX adapter: document.lm2:6047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6047) · [mpack-node.h:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-880) · [LMX adapter: document.lm2:6047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6047)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:880 (mpack: mpack_node_raw_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-880) · [LMX adapter: document.lm2:6047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6047)


<a id="method-capi_20cdfb6b3cc0bdbd"></a>
## `mpack_node_raw_float`

Returns the float value of the node as a raw uint32_t. The underlying value must be a float, not a double or an integer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `uint32_t`.

```c
uint32_t mpack_node_raw_float ( mpack_node_t node )
```

**Native result:** `uint32_t`.

**Call shape [`mpack_node_raw_float`](../document.lm2#L6029):**

```lm2
document\binary\mpack\mpack_node_raw_float(input_node)
```

<details>
<summary>Details from the library documentation</summary>

mpack_error_type if the underlying value is not a float.

</details>

**C implementation:** [mpack-node.c:2220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2220)

Source: [mpack-node.h:864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-864) · [LMX adapter: document.lm2:6016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6016) · [mpack-node.h:870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-870) · [LMX adapter: document.lm2:6016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6016)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:870 (mpack: mpack_node_raw_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-870) · [LMX adapter: document.lm2:6016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6016)


<a id="method-capi_2a24971eefa6d957"></a>
## `mpack_node_str`

Returns a pointer to the data contained by this node, ensuring the node is a string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `const: @char`.

```c
const char * mpack_node_str ( mpack_node_t node )
```

**Native result:** `const char *`.

**Call shape [`mpack_node_str`](../document.lm2#L5796):**

```lm2
document\binary\mpack\mpack_node_str(input_node)
```

<details>
<summary>Details from the library documentation</summary>

warning: Strings are not null-terminated! Use one of the cstr functions
to get a null-terminated string.

The pointer is valid as long as the data backing the tree is valid.

If this node is not a string, `mpack_error_type` is raised and `NULL` is returned.

see: mpack_node_copy_cstr()
see: mpack_node_cstr_alloc()
see: mpack_node_utf8_cstr_alloc()

</details>

**C implementation:** [mpack-node.c:2285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2285)

Source: [mpack-node.h:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1003) · [LMX adapter: document.lm2:5778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5778) · [mpack-node.h:1018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1018) · [LMX adapter: document.lm2:5778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5778)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1018 (mpack: mpack_node_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1018) · [LMX adapter: document.lm2:5778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5778)


<a id="method-capi_f0d4c2e1e347c765"></a>
## `mpack_node_strlen`

Returns the length in bytes of the given string node. This does not include any null-terminator.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `size_t`.

```c
size_t mpack_node_strlen ( mpack_node_t node )
```

**Native result:** `size_t`.

**Call shape [`mpack_node_strlen`](../document.lm2#L5991):**

```lm2
document\binary\mpack\mpack_node_strlen(input_node)
```

<details>
<summary>Details from the library documentation</summary>

This returns zero if the tree is in an error state.

If this node is not a str, `mpack_error_type` is raised and zero is returned.

</details>

**C implementation:** [mpack-node.c:2274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2274)

Source: [mpack-node.h:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-993) · [LMX adapter: document.lm2:5965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5965) · [mpack-node.h:1001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1001) · [LMX adapter: document.lm2:5965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5965)

**Further reading:** [DevDocs: strlen (related C operation)](https://devdocs.io/c/string/byte/strlen) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1001 (mpack: mpack_node_strlen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1001) · [LMX adapter: document.lm2:5965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5965)


<a id="method-capi_7656a7bc88de37c1"></a>
## `mpack_node_tag`

Returns a tag describing the given node, or a nil tag if the tree is in an error state.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `mpack_tag_t`.

```c
mpack_tag_t mpack_node_tag ( mpack_node_t node )
```

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_node_tag`](../document.lm2#L5918):**

```lm2
document\binary\mpack\mpack_node_tag(input_node)
```

**C implementation:** [mpack-node.c:1253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1253)

Source: [mpack-node.h:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-623) · [LMX adapter: document.lm2:5912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5912) · [mpack-node.h:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-627) · [LMX adapter: document.lm2:5912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5912)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:627 (mpack: mpack_node_tag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-627) · [LMX adapter: document.lm2:5912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5912)


<a id="method-capi_f6d20468db03edfc"></a>
## `mpack_node_timestamp`

Returns a timestamp.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `mpack_timestamp_t`.

```c
mpack_timestamp_t mpack_node_timestamp ( mpack_node_t node )
```

**Native result:** `mpack_timestamp_t`.

**Call shape [`mpack_node_timestamp`](../document.lm2#L5928):**

```lm2
document\binary\mpack\mpack_node_timestamp(input_node)
```

<details>
<summary>Details from the library documentation</summary>

mpack_error_type if the underlying value is not a timestamp.

Node Value Functions

note: This requires `MPACK_EXTENSIONS`.

</details>

**C implementation:** [mpack-node.c:1429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1429)

Source: [mpack-node.c:1424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1424) · [mpack-node.h:885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-885) · [LMX adapter: document.lm2:5922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5922) · [mpack-node.h:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-892) · [LMX adapter: document.lm2:5922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5922)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:892 (mpack: mpack_node_timestamp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-892) · [LMX adapter: document.lm2:5922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5922)


<a id="method-capi_0a65e8900c78fc0e"></a>
## `mpack_node_timestamp_nanoseconds`

Returns a timestamp's additional nanoseconds.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `uint32_t`.

```c
uint32_t mpack_node_timestamp_nanoseconds ( mpack_node_t node )
```

**Result:** A nanosecond count between 0 and 999,999,999 inclusive.

**Call shape [`mpack_node_timestamp_nanoseconds`](../document.lm2#L6036):**

```lm2
document\binary\mpack\mpack_node_timestamp_nanoseconds(input_node)
```

<details>
<summary>Details from the library documentation</summary>

mpack_error_type if the underlying value is not a timestamp.

note: This requires `MPACK_EXTENSIONS`.

</details>

**C implementation:** [mpack-node.c:1477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1477)

Source: [mpack-node.h:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-903) · [LMX adapter: document.lm2:6016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6016) · [mpack-node.h:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-911) · [LMX adapter: document.lm2:6016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6016)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:911 (mpack: mpack_node_timestamp_nanoseconds)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-911) · [LMX adapter: document.lm2:6016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6016)


<a id="method-capi_6aa02392b4941388"></a>
## `mpack_node_timestamp_seconds`

Returns a timestamp's (signed) seconds since 1970-01-01T00:00:00Z.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `int64_t`.

```c
int64_t mpack_node_timestamp_seconds ( mpack_node_t node )
```

**Native result:** `int64_t`.

**Call shape [`mpack_node_timestamp_seconds`](../document.lm2#L5881):**

```lm2
document\binary\mpack\mpack_node_timestamp_seconds(input_node)
```

<details>
<summary>Details from the library documentation</summary>

mpack_error_type if the underlying value is not a timestamp.

note: This requires `MPACK_EXTENSIONS`.

</details>

**C implementation:** [mpack-node.c:1473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1473)

Source: [mpack-node.h:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-894) · [LMX adapter: document.lm2:5868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5868) · [mpack-node.h:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-901) · [LMX adapter: document.lm2:5868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5868)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:901 (mpack: mpack_node_timestamp_seconds)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-901) · [LMX adapter: document.lm2:5868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5868)


<a id="method-capi_1fb98c999c4a5648"></a>
## `mpack_node_true`

Checks if the given node is of bool type with value true, raising mpack_error_type otherwise.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

```c
void mpack_node_true ( mpack_node_t node )
```

**Native result:** `void`.

**Call shape [`mpack_node_true`](../document.lm2#L6123):**

```lm2
document\binary\mpack\mpack_node_true(input_node)
```

**C implementation:** [mpack-node.c:1981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1981)

Source: [mpack-node.h:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-739) · [LMX adapter: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6076) · [mpack-node.h:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-743) · [LMX adapter: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6076)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:743 (mpack: mpack_node_true)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-743) · [LMX adapter: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6076)


<a id="method-capi_7de0e2ff9825e9f5"></a>
## `mpack_node_type`

Returns the type of the node.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `mpack_type_t`.

```c
mpack_type_t mpack_node_type ( mpack_node_t node )
```

**Native result:** `mpack_type_t`.

**Call shape [`mpack_node_type`](../document.lm2#L5938):**

```lm2
document\binary\mpack\mpack_node_type(input_node)
```

**C implementation:** [mpack-node.c:1934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1934)

Source: [mpack-node.h:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-696) · [LMX adapter: document.lm2:5932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5932) · [mpack-node.h:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-699) · [LMX adapter: document.lm2:5932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5932)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:699 (mpack: mpack_node_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-699) · [LMX adapter: document.lm2:5932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5932)


<a id="method-capi_73c41ffaea13c991"></a>
## `mpack_node_u16`

Returns the 16-bit unsigned value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `uint16_t`.

```c
uint16_t mpack_node_u16 ( mpack_node_t node )
```

**Native result:** `uint16_t`.

**Call shape [`mpack_node_u16`](../document.lm2#L6012):**

```lm2
document\binary\mpack\mpack_node_u16(input_node)
```

**C implementation:** [mpack-node.c:2023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2023)

Source: [mpack-node.h:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-763) · [LMX adapter: document.lm2:6005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6005) · [mpack-node.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-767) · [LMX adapter: document.lm2:6005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6005)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:767 (mpack: mpack_node_u16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-767) · [LMX adapter: document.lm2:6005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6005)


<a id="method-capi_73cc9837de91176b"></a>
## `mpack_node_u32`

Returns the 32-bit unsigned value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `uint32_t`.

```c
uint32_t mpack_node_u32 ( mpack_node_t node )
```

**Native result:** `uint32_t`.

**Call shape [`mpack_node_u32`](../document.lm2#L6043):**

```lm2
document\binary\mpack\mpack_node_u32(input_node)
```

**C implementation:** [mpack-node.c:2055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2055)

Source: [mpack-node.h:775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-775) · [LMX adapter: document.lm2:6016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6016) · [mpack-node.h:779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-779) · [LMX adapter: document.lm2:6016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6016)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:779 (mpack: mpack_node_u32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-779) · [LMX adapter: document.lm2:6016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6016)


<a id="method-capi_fa11fb96ebcf9c2c"></a>
## `mpack_node_u64`

Returns the 64-bit unsigned value of the node. If this node is not of a compatible type, `mpack_error_type` is raised, and zero is returned.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `uint64_t`.

```c
uint64_t mpack_node_u64 ( mpack_node_t node )
```

**Native result:** `uint64_t`.

**Call shape [`mpack_node_u64`](../document.lm2#L6061):**

```lm2
document\binary\mpack\mpack_node_u64(input_node)
```

**C implementation:** [mpack-node.c:2087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2087)

Source: [mpack-node.h:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-787) · [LMX adapter: document.lm2:6047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6047) · [mpack-node.h:791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-791) · [LMX adapter: document.lm2:6047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6047)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:791 (mpack: mpack_node_u64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-791) · [LMX adapter: document.lm2:6047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6047)


<a id="method-capi_5e5a3dff5f1d9352"></a>
## `mpack_node_u8`

Returns the 8-bit unsigned value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `uint8_t`.

```c
uint8_t mpack_node_u8 ( mpack_node_t node )
```

**Native result:** `uint8_t`.

**Call shape [`mpack_node_u8`](../document.lm2#L6072):**

```lm2
document\binary\mpack\mpack_node_u8(input_node)
```

**C implementation:** [mpack-node.c:1991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1991)

Source: [mpack-node.h:751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-751) · [LMX adapter: document.lm2:6065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6065) · [mpack-node.h:755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-755) · [LMX adapter: document.lm2:6065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6065)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:755 (mpack: mpack_node_u8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-755) · [LMX adapter: document.lm2:6065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6065)


<a id="method-capi_9b568e7f7aa5d815"></a>
## `mpack_node_uint`

Returns the unsigned int value of the node.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `uint`.

```c
unsigned int mpack_node_uint ( mpack_node_t node )
```

**Native result:** `unsigned int`.

**Call shape [`mpack_node_uint`](../document.lm2#L6001):**

```lm2
document\binary\mpack\mpack_node_uint(input_node)
```

<details>
<summary>Details from the library documentation</summary>

Returns zero if an error occurs.

mpack_error_type If the node is not an integer type or does not fit in the range of an unsigned int

</details>

**C implementation:** [mpack-node.c:2117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2117)

Source: [mpack-node.h:799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-799) · [LMX adapter: document.lm2:5995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5995) · [mpack-node.h:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-806) · [LMX adapter: document.lm2:5995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5995)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:806 (mpack: mpack_node_uint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-806) · [LMX adapter: document.lm2:5995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5995)


<a id="method-capi_b23aef466c03bc40"></a>
## `mpack_node_utf8_cstr_alloc`

Allocates a new null-terminated string using MPACK_MALLOC() with the UTF-8 string contained by this node.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | The node from which to allocate and copy string data |
| `maxsize` | `size_t` | The maximum size to allocate, including the null-terminator |

**LMX result type:** `@char`.

```c
char * mpack_node_utf8_cstr_alloc ( mpack_node_t node , size_t maxsize )
```

**Result:** The allocated string, or NULL if any error occurs.

**Call shape [`mpack_node_utf8_cstr_alloc`](../document.lm2#L3398):**

```lm2
document\binary\mpack\mpack_node_utf8_cstr_alloc(input_node input_maxsize)
```

<details>
<summary>Details from the library documentation</summary>

The allocated string must be freed with MPACK_FREE() (or simply free()
if MPack's allocator hasn't been customized.)

mpack_error_type If this node is not a string, is not valid UTF-8,
or contains NUL bytes
mpack_error_too_big If the size of the string plus null-terminator
is larger than the given maximum size
mpack_error_memory If an allocation failure occurs

</details>

**C implementation:** [mpack-node.c:1691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1691)

Source: [mpack-node.h:1146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1146) · [LMX adapter: document.lm2:3373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3373) · [mpack-node.h:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1164) · [LMX adapter: document.lm2:3373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3373)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:1164 (mpack: mpack_node_utf8_cstr_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-1164) · [LMX adapter: document.lm2:3373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3373)


<a id="method-capi_863d677abecce32f"></a>
## `mpack_peek_tag`

Parses the next MessagePack object header (an MPack tag) without advancing the reader.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `mpack_tag_t`.

```c
mpack_tag_t mpack_peek_tag ( mpack_reader_t * reader )
```

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_peek_tag`](../document.lm2#L6553):**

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

**C implementation:** [mpack-reader.c:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-976)

Source: [mpack-reader.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-467) · [LMX adapter: document.lm2:6547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6547) · [mpack-reader.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-482) · [LMX adapter: document.lm2:6547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6547)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_5adc8578eaba33c6"></a>
## `mpack_print`

Deprecated.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @char` | Encoded MessagePack data to parse and display as diagnostic text. † |
| `len` | `size_t` | Length in bytes of the encoded MessagePack input. † |

```c
MPACK_INLINE void mpack_print ( const char * data , size_t len )
```

**Native result:** `void`.

**Call shape [`mpack_print`](../document.lm2#L2966):**

```lm2
document\binary\mpack\mpack_print(input_data input_len)
```

<details>
<summary>Details from the library documentation</summary>

deprecated: Renamed to mpack_print_data_to_stdout().

</details>

**Implementation in header:** [mpack-reader.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-879) · [LMX adapter: document.lm2:2959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2959)

Source: [mpack-reader.h:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-874) · [LMX adapter: document.lm2:2959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2959) · [mpack-reader.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-879) · [LMX adapter: document.lm2:2959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2959)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_09c5fbd06acc061d"></a>
## `mpack_print_append`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `print` | `@mpack_print_t` | Diagnostic printer state with its text buffer, callback, and callback context. † |
| `data` | `const: @char` | Diagnostic text bytes to append or send to the output file. † |
| `count` | `size_t` | Number of diagnostic text bytes. † |

```c
void mpack_print_append ( mpack_print_t * print , const char * data , size_t count )
```

**Native result:** `void`.

**Call shape [`mpack_print_append`](../document.lm2#L3670):**

```lm2
document\binary\mpack\mpack_print_append(input_print input_data input_count)
```

**C implementation:** [mpack-common.c:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-708)

Source: [mpack-common.h:728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-728) · [LMX adapter: document.lm2:3662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3662)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:728 (mpack: mpack_print_append)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-728) · [LMX adapter: document.lm2:3662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3662)


<a id="method-capi_efe7902cc6c20e57"></a>
## `mpack_print_append_cstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `print` | `@mpack_print_t` | Diagnostic printer state with its text buffer, callback, and callback context. † |
| `cstr` | `const: @char` | Character data processed by this text operation. † |

```c
MPACK_INLINE void mpack_print_append_cstr ( mpack_print_t * print , const char * cstr )
```

**Native result:** `void`.

**Call shape [`mpack_print_append_cstr`](../document.lm2#L3657):**

```lm2
document\binary\mpack\mpack_print_append_cstr(input_print input_cstr)
```

**Implementation in header:** [mpack-common.h:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-730) · [LMX adapter: document.lm2:3651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3651)

Source: [mpack-common.h:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-730) · [LMX adapter: document.lm2:3651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3651)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:730 (mpack: mpack_print_append_cstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-730) · [LMX adapter: document.lm2:3651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3651)


<a id="method-capi_0dfc6ec159c6765e"></a>
## `mpack_print_data_to_buffer`

Converts a blob of MessagePack to a pseudo-JSON string for debugging purposes, placing the result in the given buffer with a null-terminator.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @char` | Encoded MessagePack data to parse and display as diagnostic text. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `buffer` | `@char` | Destination for the formatted diagnostic text. † |
| `buffer_size` | `size_t` | Length or extent of the data referenced by `buffer`. † |

```c
void mpack_print_data_to_buffer ( const char * data , size_t data_size , char * buffer , size_t buffer_size )
```

**Native result:** `void`.

**Call shape [`mpack_print_data_to_buffer`](../document.lm2#L3047):**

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

**C implementation:** [mpack-reader.c:1221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-1221)

Source: [mpack-reader.h:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-830) · [LMX adapter: document.lm2:3035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3035) · [mpack-reader.h:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-840) · [LMX adapter: document.lm2:3035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3035)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_e4ff647658d9177c"></a>
## `mpack_print_data_to_callback`

Converts a node to pseudo-JSON for debugging purposes, calling the given callback as many times as is necessary to output the character data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @char` | Encoded MessagePack data to parse and display as diagnostic text. † |
| `size` | `size_t` | Length in bytes of the encoded MessagePack input. † |
| `callback` | `mpack_print_callback_t` | Receives successive chunks of the formatted diagnostic text. † |
| `context` | `@` | Application context passed unchanged to the print callback. † |

```c
void mpack_print_data_to_callback ( const char * data , size_t size , mpack_print_callback_t callback , void * context )
```

**Native result:** `void`.

**Call shape [`mpack_print_data_to_callback`](../document.lm2#L3016):**

```lm2
document\binary\mpack\mpack_print_data_to_callback(input_data input_size input_callback input_context)
```

<details>
<summary>Details from the library documentation</summary>

No null-terminator or trailing newline will be written.

This is only available in debug mode, and only if stdio is available (since
it uses snprintf().) It's strictly for debugging purposes.

</details>

**C implementation:** [mpack-reader.c:1240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-1240)

Source: [mpack-reader.h:842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-842) · [LMX adapter: document.lm2:3004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3004) · [mpack-reader.h:851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-851) · [LMX adapter: document.lm2:3004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3004)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_ec8e994b6b825516"></a>
## `mpack_print_data_to_file`

Converts a blob of MessagePack to pseudo-JSON for debugging purposes and pretty-prints it to the given file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @char` | Encoded MessagePack data to parse and display as diagnostic text. † |
| `len` | `size_t` | Length in bytes of the encoded MessagePack input. † |
| `file` | `@FILE` | C file stream used by the operation. † |

```c
void mpack_print_data_to_file ( const char * data , size_t len , FILE * file )
```

**Native result:** `void`.

**Call shape [`mpack_print_data_to_file`](../document.lm2#L3030):**

```lm2
document\binary\mpack\mpack_print_data_to_file(input_data input_len input_file)
```

**C implementation:** [mpack-reader.c:1252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-1252)

Source: [mpack-reader.h:853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-853) · [LMX adapter: document.lm2:3021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3021) · [mpack-reader.h:857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-857) · [LMX adapter: document.lm2:3021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3021)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_1f760cb728faa6ab"></a>
## `mpack_print_data_to_stdout`

Converts a blob of MessagePack to pseudo-JSON for debugging purposes and pretty-prints it to stdout.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @char` | Encoded MessagePack data to parse and display as diagnostic text. † |
| `len` | `size_t` | Length in bytes of the encoded MessagePack input. † |

```c
MPACK_INLINE void mpack_print_data_to_stdout ( const char * data , size_t len )
```

**Native result:** `void`.

**Call shape [`mpack_print_data_to_stdout`](../document.lm2#L2973):**

```lm2
document\binary\mpack\mpack_print_data_to_stdout(input_data input_len)
```

**Implementation in header:** [mpack-reader.h:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-863) · [LMX adapter: document.lm2:2959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2959)

Source: [mpack-reader.h:859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-859) · [LMX adapter: document.lm2:2959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2959) · [mpack-reader.h:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-863) · [LMX adapter: document.lm2:2959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2959)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_fb9c78e4683bccee"></a>
## `mpack_print_file_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@` | FILE stream receiving the diagnostic text. † |
| `data` | `const: @char` | Diagnostic text bytes to append or send to the output file. † |
| `count` | `size_t` | Number of diagnostic text bytes. † |

```c
void mpack_print_file_callback ( void * context , const char * data , size_t count )
```

**Native result:** `void`.

**Call shape [`mpack_print_file_callback`](../document.lm2#L3494):**

```lm2
document\binary\mpack\mpack_print_file_callback(input_context input_data input_count)
```

**C implementation:** [mpack-common.c:745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-745)

Source: [mpack-common.h:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-736) · [LMX adapter: document.lm2:3486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3486)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:736 (mpack: mpack_print_file_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-736) · [LMX adapter: document.lm2:3486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3486)


<a id="method-capi_fe2a7213dfc5307b"></a>
## `mpack_print_flush`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `print` | `@mpack_print_t` | Diagnostic printer state with its text buffer, callback, and callback context. † |

```c
void mpack_print_flush ( mpack_print_t * print )
```

**Native result:** `void`.

**Call shape [`mpack_print_flush`](../document.lm2#L6423):**

```lm2
document\binary\mpack\mpack_print_flush(input_print)
```

**C implementation:** [mpack-common.c:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-738)

Source: [mpack-common.h:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-734) · [LMX adapter: document.lm2:6419](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6419)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:734 (mpack: mpack_print_flush)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-734) · [LMX adapter: document.lm2:6419](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6419)


<a id="method-capi_de464fa28dbcde42"></a>
## `mpack_print_stdfile_to_callback`

Converts the MessagePack contained in the given `FILE*` to pseudo-JSON for debugging purposes, calling the given callback as many times as is necessary to output the character data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@FILE` | C file stream used by the operation. † |
| `callback` | `mpack_print_callback_t` | Receives successive chunks of the formatted diagnostic text. † |
| `context` | `@` | Application context passed unchanged to the print callback. † |

```c
void mpack_print_stdfile_to_callback ( FILE * file , mpack_print_callback_t callback , void * context )
```

**Native result:** `void`.

**Call shape [`mpack_print_stdfile_to_callback`](../document.lm2#L3481):**

```lm2
document\binary\mpack\mpack_print_stdfile_to_callback(input_file input_callback input_context)
```

**C implementation:** [mpack-reader.c:1269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-1269)

Source: [mpack-reader.h:867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-867) · [LMX adapter: document.lm2:3471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3471) · [mpack-reader.h:872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-872) · [LMX adapter: document.lm2:3471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3471)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_675fd5820161b808"></a>
## `mpack_read_bytes`

Reads bytes from a string, binary blob or extension object, copying them into the given buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | The MPack reader |
| `p` | `@char` | The buffer in which to copy the bytes |
| `count` | `size_t` | The number of bytes to read |

```c
void mpack_read_bytes ( mpack_reader_t * reader , char * p , size_t count )
```

**Native result:** `void`.

**Call shape [`mpack_read_bytes`](../document.lm2#L4206):**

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

**C implementation:** [mpack-reader.c:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-441)

Source: [mpack-reader.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-499) · [LMX adapter: document.lm2:4197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4197) · [mpack-reader.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-517) · [LMX adapter: document.lm2:4197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4197)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_a1ec6f051041eb91"></a>
## `mpack_read_bytes_alloc`

Reads bytes from a string, binary blob or extension object, allocating storage for them and returning the allocated pointer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `count` | `size_t` | Number of payload bytes to read, skip, or test for an in-place read. † |

**LMX result type:** `@char`.

```c
MPACK_INLINE char * mpack_read_bytes_alloc ( mpack_reader_t * reader , size_t count )
```

**Native result:** `char *`.

**Call shape [`mpack_read_bytes_alloc`](../document.lm2#L4468):**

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

**Implementation in header:** [mpack-reader.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-621) · [LMX adapter: document.lm2:4459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4459)

Source: [mpack-reader.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-612) · [LMX adapter: document.lm2:4459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4459) · [mpack-reader.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-621) · [LMX adapter: document.lm2:4459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4459)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_a4699eac5684a223"></a>
## `mpack_read_bytes_alloc_impl`

This can optionally add a null-terminator, but it does not check whether the data contains null bytes. This must be done separately in a cstring read function (possibly as part of a UTF-8 check.)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `count` | `size_t` | Number of payload bytes to read, skip, or test for an in-place read. † |
| `null_terminated` | `native_bool` | Whether allocation must include and append a zero byte after the requested payload. † |

**LMX result type:** `@char`.

```c
char * mpack_read_bytes_alloc_impl ( mpack_reader_t * reader , size_t count , bool null_terminated )
```

**Native result:** `char *`.

**Call shape [`mpack_read_bytes_alloc_impl`](../document.lm2#L4533):**

```lm2
document\binary\mpack\mpack_read_bytes_alloc_impl(input_reader input_count input_null_terminated)
```

**C implementation:** [mpack-reader.c:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-508)

Source: [mpack-reader.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-606) · [LMX adapter: document.lm2:4522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4522) · [mpack-reader.h:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-609) · [LMX adapter: document.lm2:4522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4522)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_b39737ed81988f2d"></a>
## `mpack_read_bytes_inplace`

Reads bytes from a string, binary blob or extension object in-place in the buffer. This can be used to avoid copying the data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `count` | `size_t` | Number of payload bytes to read, skip, or test for an in-place read. † |

**LMX result type:** `const: @char`.

```c
const char * mpack_read_bytes_inplace ( mpack_reader_t * reader , size_t count )
```

**Native result:** `const char *`.

**Call shape [`mpack_read_bytes_inplace`](../document.lm2#L4404):**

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

**C implementation:** [mpack-reader.c:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-564)

Source: [mpack-reader.h:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-626) · [LMX adapter: document.lm2:4395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4395) · [mpack-reader.h:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-656) · [LMX adapter: document.lm2:4395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4395)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_9615a53f959fe922"></a>
## `mpack_read_cstr`

Reads bytes from a string, ensures that the string contains no NUL bytes, copies the bytes into the given buffer and adds a null-terminator.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `buf` | `@char` | Destination for decoded payload bytes; C-string variants append a terminating zero. † |
| `buffer_size` | `size_t` | Capacity of the destination buffer in bytes; C-string variants reserve room for the terminating zero. † |
| `byte_count` | `size_t` | Amount of data measured in bytes. † |

```c
void mpack_read_cstr ( mpack_reader_t * reader , char * buf , size_t buffer_size , size_t byte_count )
```

**Native result:** `void`.

**Call shape [`mpack_read_cstr`](../document.lm2#L4241):**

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

**C implementation:** [mpack-reader.c:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-476)

Source: [mpack-reader.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-544) · [LMX adapter: document.lm2:4228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4228) · [mpack-reader.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-570) · [LMX adapter: document.lm2:4228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4228)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_f6cc7b7f97944949"></a>
## `mpack_read_native`

Reads count bytes into p, deferring to mpack_read_native_straddle() if more bytes are needed than are available in the buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `p` | `@char` | Destination for decoded payload bytes; C-string variants append a terminating zero. † |
| `count` | `size_t` | Number of payload bytes to read, skip, or test for an in-place read. † |

```c
MPACK_INLINE void mpack_read_native ( mpack_reader_t * reader , char * p , size_t count )
```

**Native result:** `void`.

**Call shape [`mpack_read_native`](../document.lm2#L4215):**

```lm2
document\binary\mpack\mpack_read_native(input_reader input_p input_count)
```

**Implementation in header:** [mpack-reader.h:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-918) · [LMX adapter: document.lm2:4197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4197)

Source: [mpack-reader.h:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-916) · [LMX adapter: document.lm2:4197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4197) · [mpack-reader.h:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-918) · [LMX adapter: document.lm2:4197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4197)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_41edf4a40ada7cae"></a>
## `mpack_read_native_straddle`

Reads count bytes into p. Used when there are not enough bytes left in the buffer to satisfy a read.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `p` | `@char` | Destination for decoded payload bytes; C-string variants append a terminating zero. † |
| `count` | `size_t` | Number of payload bytes to read, skip, or test for an in-place read. † |

```c
void mpack_read_native_straddle ( mpack_reader_t * reader , char * p , size_t count )
```

**Native result:** `void`.

**Call shape [`mpack_read_native_straddle`](../document.lm2#L4223):**

```lm2
document\binary\mpack\mpack_read_native_straddle(input_reader input_p input_count)
```

**C implementation:** [mpack-reader.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-294)

Source: [mpack-reader.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-292) · [mpack-reader.h:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-914) · [LMX adapter: document.lm2:4197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4197)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_927f3a2034dcf784"></a>
## `mpack_read_tag`

Reads a MessagePack object header (an MPack tag.)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `mpack_tag_t`.

```c
mpack_tag_t mpack_read_tag ( mpack_reader_t * reader )
```

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_read_tag`](../document.lm2#L6559):**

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

**C implementation:** [mpack-reader.c:933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-933)

Source: [mpack-reader.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-443) · [LMX adapter: document.lm2:6547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6547) · [mpack-reader.h:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-465) · [LMX adapter: document.lm2:6547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6547)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_fdf53eb3fd9766f4"></a>
## `mpack_read_timestamp`

Reads a timestamp contained in an ext object of the given size, closing the ext type.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `size` | `size_t` | Length in bytes of the timestamp extension payload already read from its tag. † |

**LMX result type:** `mpack_timestamp_t`.

```c
mpack_timestamp_t mpack_read_timestamp ( mpack_reader_t * reader , size_t size )
```

**Native result:** `mpack_timestamp_t`.

**Call shape [`mpack_read_timestamp`](../document.lm2#L4517):**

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

**C implementation:** [mpack-reader.c:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-1035)

Source: [mpack-reader.h:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-713) · [LMX adapter: document.lm2:4509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4509) · [mpack-reader.h:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-729) · [LMX adapter: document.lm2:4509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4509)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_cf8a083eca503f7d"></a>
## `mpack_read_utf8`

Reads bytes from a string, ensures that the string is valid UTF-8, and copies the bytes into the given buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `p` | `@char` | Destination for decoded payload bytes; C-string variants append a terminating zero. † |
| `byte_count` | `size_t` | Amount of data measured in bytes. † |

```c
void mpack_read_utf8 ( mpack_reader_t * reader , char * p , size_t byte_count )
```

**Native result:** `void`.

**Call shape [`mpack_read_utf8`](../document.lm2#L4193):**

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

**C implementation:** [mpack-reader.c:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-447)

Source: [mpack-reader.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-519) · [LMX adapter: document.lm2:4184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4184) · [mpack-reader.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-542) · [LMX adapter: document.lm2:4184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4184)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_7bb9e3119a3a22ba"></a>
## `mpack_read_utf8_cstr`

Reads bytes from a string, ensures that the string is valid UTF-8 with no NUL bytes, copies the bytes into the given buffer and adds a null-terminator.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `buf` | `@char` | Destination for decoded payload bytes; C-string variants append a terminating zero. † |
| `buffer_size` | `size_t` | Capacity of the destination buffer in bytes; C-string variants reserve room for the terminating zero. † |
| `byte_count` | `size_t` | Amount of data measured in bytes. † |

```c
void mpack_read_utf8_cstr ( mpack_reader_t * reader , char * buf , size_t buffer_size , size_t byte_count )
```

**Native result:** `void`.

**Call shape [`mpack_read_utf8_cstr`](../document.lm2#L4252):**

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

**C implementation:** [mpack-reader.c:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-486)

Source: [mpack-reader.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-572) · [LMX adapter: document.lm2:4228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4228) · [mpack-reader.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-602) · [LMX adapter: document.lm2:4228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4228)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_ee785aa1eca1d1da"></a>
## `mpack_read_utf8_inplace`

Reads bytes from a string in-place in the buffer and ensures they are valid UTF-8. This can be used to avoid copying the data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `count` | `size_t` | Number of payload bytes to read, skip, or test for an in-place read. † |

**LMX result type:** `const: @char`.

```c
const char * mpack_read_utf8_inplace ( mpack_reader_t * reader , size_t count )
```

**Native result:** `const char *`.

**Call shape [`mpack_read_utf8_inplace`](../document.lm2#L4412):**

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

**C implementation:** [mpack-reader.c:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-569)

Source: [mpack-reader.h:658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-658) · [LMX adapter: document.lm2:4395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4395) · [mpack-reader.h:692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-692) · [LMX adapter: document.lm2:4395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4395)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_d54be581eb873cb0"></a>
## `mpack_reader_context`

Returns the custom context for reader callbacks.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `@`.

```c
MPACK_INLINE void * mpack_reader_context ( mpack_reader_t * reader )
```

**Native result:** `void *`.

**Call shape [`mpack_reader_context`](../document.lm2#L6589):**

```lm2
document\binary\mpack\mpack_reader_context(input_reader)
```

<details>
<summary>Details from the library documentation</summary>

see: mpack_reader_set_context
see: mpack_reader_set_fill
see: mpack_reader_set_skip

</details>

**Implementation in header:** [mpack-reader.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-305) · [LMX adapter: document.lm2:6583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6583)

Source: [mpack-reader.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-298) · [LMX adapter: document.lm2:6583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6583) · [mpack-reader.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-305) · [LMX adapter: document.lm2:6583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6583)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_f0a8fe877c8a9bdb"></a>
## `mpack_reader_destroy`

Cleans up the MPack reader, ensuring that all compound elements have been completely read. Returns the final error state of the reader.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `mpack_error_t`.

```c
mpack_error_t mpack_reader_destroy ( mpack_reader_t * reader )
```

**Native result:** `mpack_error_t`.

**Call shape [`mpack_reader_destroy`](../document.lm2#L6527):**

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

**C implementation:** [mpack-reader.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-185)

Source: [mpack-reader.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-260) · [LMX adapter: document.lm2:6520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6520) · [mpack-reader.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-274) · [LMX adapter: document.lm2:6520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6520)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_02d8d75f5a0de138"></a>
## `mpack_reader_ensure`

Ensures there are at least `count` bytes left in the data, raising an error and returning false if more data cannot be made available.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `count` | `size_t` | Minimum number of bytes that must be available in the reader buffer. † |

**LMX result type:** `native_bool`.

```c
MPACK_INLINE bool mpack_reader_ensure ( mpack_reader_t * reader , size_t count )
```

**Native result:** `bool`.

**Call shape [`mpack_reader_ensure`](../document.lm2#L4442):**

```lm2
document\binary\mpack\mpack_reader_ensure(input_reader input_count)
```

**Implementation in header:** [mpack-reader.h:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-905) · [LMX adapter: document.lm2:4433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4433)

Source: [mpack-reader.h:900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-900) · [LMX adapter: document.lm2:4433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4433) · [mpack-reader.h:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-905) · [LMX adapter: document.lm2:4433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4433)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_455c9ae42eac5e70"></a>
## `mpack_reader_ensure_straddle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `count` | `size_t` | Minimum number of bytes that must be available in the reader buffer. † |

**LMX result type:** `native_bool`.

```c
bool mpack_reader_ensure_straddle ( mpack_reader_t * reader , size_t count )
```

**Native result:** `bool`.

**Call shape [`mpack_reader_ensure_straddle`](../document.lm2#L4448):**

```lm2
document\binary\mpack\mpack_reader_ensure_straddle(input_reader input_count)
```

Source: [mpack-reader.h:898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-898) · [LMX adapter: document.lm2:4433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4433)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_f54528396792673e"></a>
## `mpack_reader_error`

Queries the error state of the MPack reader.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `mpack_error_t`.

```c
MPACK_INLINE mpack_error_t mpack_reader_error ( mpack_reader_t * reader )
```

**Native result:** `mpack_error_t`.

**Call shape [`mpack_reader_error`](../document.lm2#L6533):**

```lm2
document\binary\mpack\mpack_reader_error(input_reader)
```

<details>
<summary>Details from the library documentation</summary>

If a reader is in an error state, you should discard all data since the
last time the error flag was checked. The error flag cannot be cleared.

</details>

**Implementation in header:** [mpack-reader.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-391) · [LMX adapter: document.lm2:6520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6520)

Source: [mpack-reader.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-385) · [LMX adapter: document.lm2:6520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6520) · [mpack-reader.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-391) · [LMX adapter: document.lm2:6520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6520)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_a251d440ae43e8b5"></a>
## `mpack_reader_flag_error`

Places the reader in the given error state, calling the error callback if one is set.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `error` | `mpack_error_t` | MPack error code to describe or record in the object's error state. † |

```c
void mpack_reader_flag_error ( mpack_reader_t * reader , mpack_error_t error )
```

**Native result:** `void`.

**Call shape [`mpack_reader_flag_error`](../document.lm2#L3994):**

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

**C implementation:** [mpack-reader.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-213)

Source: [mpack-reader.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-395) · [LMX adapter: document.lm2:3987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3987) · [mpack-reader.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-405) · [LMX adapter: document.lm2:3987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3987)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_c5c353a24a8ce9ee"></a>
## `mpack_reader_flag_if_error`

Places the reader in the given error state if the given error is not mpack_ok, returning the resulting error state of the reader.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `error` | `mpack_error_t` | MPack error code to describe or record in the object's error state. † |

**LMX result type:** `mpack_error_t`.

```c
MPACK_INLINE mpack_error_t mpack_reader_flag_if_error ( mpack_reader_t * reader , mpack_error_t error )
```

**Native result:** `mpack_error_t`.

**Call shape [`mpack_reader_flag_if_error`](../document.lm2#L3983):**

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

**Implementation in header:** [mpack-reader.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-417) · [LMX adapter: document.lm2:3974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3974)

Source: [mpack-reader.h:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-407) · [LMX adapter: document.lm2:3974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3974) · [mpack-reader.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-417) · [LMX adapter: document.lm2:3974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3974)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2e6b4f7e3f7d3a65"></a>
## `mpack_reader_init`

Initializes an MPack reader with the given buffer. The reader does not assume ownership of the buffer, but the buffer must be writeable if a fill function will be used to refill it.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | The MPack reader. |
| `buffer` | `@char` | The buffer with which to read MessagePack data. |
| `size` | `size_t` | The size of the buffer. |
| `count` | `size_t` | The number of bytes already in the buffer. |

```c
void mpack_reader_init ( mpack_reader_t * reader , char * buffer , size_t size , size_t count )
```

**Native result:** `void`.

**Call shape [`mpack_reader_init`](../document.lm2#L4268):**

```lm2
document\binary\mpack\mpack_reader_init(input_reader input_buffer input_size input_count)
```

**C implementation:** [mpack-reader.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-32)

Source: [mpack-reader.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-176) · [LMX adapter: document.lm2:4256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4256) · [mpack-reader.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-186) · [LMX adapter: document.lm2:4256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4256)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_e21b7ebab4e06978"></a>
## `mpack_reader_init_data`

Initializes an MPack reader to parse a pre-loaded contiguous chunk of data. The reader does not assume ownership of the data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | The MPack reader. |
| `data` | `const: @char` | The data to parse. |
| `count` | `size_t` | The number of bytes pointed to by data. |

```c
void mpack_reader_init_data ( mpack_reader_t * reader , const char * data , size_t count )
```

**Native result:** `void`.

**Call shape [`mpack_reader_init_data`](../document.lm2#L3773):**

```lm2
document\binary\mpack\mpack_reader_init_data(input_reader input_data input_count)
```

**C implementation:** [mpack-reader.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-57)

Source: [mpack-reader.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-194) · [LMX adapter: document.lm2:3763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3763) · [mpack-reader.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-202) · [LMX adapter: document.lm2:3763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3763)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_1d1b2b0177d3cd17"></a>
## `mpack_reader_init_error`

Initializes an MPack reader directly into an error state. Use this if you are writing a wrapper to mpack_reader_init() which can fail its setup.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `error` | `mpack_error_t` | MPack error code to describe or record in the object's error state. † |

```c
void mpack_reader_init_error ( mpack_reader_t * reader , mpack_error_t error )
```

**Native result:** `void`.

**Call shape [`mpack_reader_init_error`](../document.lm2#L4002):**

```lm2
document\binary\mpack\mpack_reader_init_error(input_reader input_error)
```

**C implementation:** [mpack-reader.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-49)

Source: [mpack-reader.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-188) · [LMX adapter: document.lm2:3987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3987) · [mpack-reader.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-192) · [LMX adapter: document.lm2:3987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3987)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_ddea6cdbba07c56b"></a>
## `mpack_reader_init_file`

Deprecated.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

```c
MPACK_INLINE void mpack_reader_init_file ( mpack_reader_t * reader , const char * filename )
```

**Native result:** `void`.

**Call shape [`mpack_reader_init_file`](../document.lm2#L3693):**

```lm2
document\binary\mpack\mpack_reader_init_file(input_reader input_filename)
```

<details>
<summary>Details from the library documentation</summary>

deprecated: Renamed to mpack_reader_init_filename().

</details>

**Implementation in header:** [mpack-reader.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-217) · [LMX adapter: document.lm2:3686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3686)

Source: [mpack-reader.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-212) · [LMX adapter: document.lm2:3686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3686) · [mpack-reader.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-217) · [LMX adapter: document.lm2:3686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3686)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_a09420e7a56f0e54"></a>
## `mpack_reader_init_filename`

Initializes an MPack reader that reads from a file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

```c
void mpack_reader_init_filename ( mpack_reader_t * reader , const char * filename )
```

**Native result:** `void`.

**Call shape [`mpack_reader_init_filename`](../document.lm2#L3700):**

```lm2
document\binary\mpack\mpack_reader_init_filename(input_reader input_filename)
```

<details>
<summary>Details from the library documentation</summary>

The file will be automatically opened and closed by the reader.

</details>

**C implementation:** [mpack-reader.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-172)

Source: [mpack-reader.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-205) · [LMX adapter: document.lm2:3686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3686) · [mpack-reader.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-210) · [LMX adapter: document.lm2:3686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3686)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_eb42b1da50ca6f79"></a>
## `mpack_reader_init_stdfile`

Initializes an MPack reader that reads from a libc FILE. This can be used to read from stdin, or from a file opened separately.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | The MPack reader. |
| `stdfile` | `@FILE` | The FILE. |
| `close_when_done` | `native_bool` | If true, fclose() will be called on the FILE when it is no longer needed. If false, the file will not be closed when reading is done. |

```c
void mpack_reader_init_stdfile ( mpack_reader_t * reader , FILE * stdfile , bool close_when_done )
```

**Native result:** `void`.

**Call shape [`mpack_reader_init_stdfile`](../document.lm2#L4118):**

```lm2
document\binary\mpack\mpack_reader_init_stdfile(input_reader input_stdfile input_close_when_done)
```

<details>
<summary>Details from the library documentation</summary>

warning: The reader is buffered. It will read data in advance of parsing it,
and it may read more data than it parsed. See mpack_reader_remaining() to
access the extra data.

</details>

**C implementation:** [mpack-reader.c:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-150)

Source: [mpack-reader.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-221) · [LMX adapter: document.lm2:4107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4107) · [mpack-reader.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-235) · [LMX adapter: document.lm2:4107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4107)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2ecef6c77da38e70"></a>
## `mpack_reader_remaining`

Returns bytes left in the reader's buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | The MPack reader from which to query remaining data. |
| `data` | `const: @@char` | [out] A pointer to the remaining data, or NULL. |

**LMX result type:** `size_t`.

```c
size_t mpack_reader_remaining ( mpack_reader_t * reader , const char * * data )
```

**Result:** The number of bytes remaining in the buffer.

**Call shape [`mpack_reader_remaining`](../document.lm2#L3758):**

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

**C implementation:** [mpack-reader.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-199)

Source: [mpack-reader.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-423) · [LMX adapter: document.lm2:3749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3749) · [mpack-reader.h:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-441) · [LMX adapter: document.lm2:3749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3749)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_8e4db64feb283ff9"></a>
## `mpack_reader_set_context`

Sets the custom pointer to pass to the reader callbacks, such as fill or teardown.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | The MPack reader. |
| `context` | `@` | User data to pass to the reader callbacks. |

```c
MPACK_INLINE void mpack_reader_set_context ( mpack_reader_t * reader , void * context )
```

**Native result:** `void`.

**Call shape [`mpack_reader_set_context`](../document.lm2#L4102):**

```lm2
document\binary\mpack\mpack_reader_set_context(input_reader input_context)
```

<details>
<summary>Details from the library documentation</summary>

see: mpack_reader_context()

</details>

**Implementation in header:** [mpack-reader.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-294) · [LMX adapter: document.lm2:4095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4095)

Source: [mpack-reader.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-285) · [LMX adapter: document.lm2:4095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4095) · [mpack-reader.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-294) · [LMX adapter: document.lm2:4095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4095)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_87144ef21b8a653b"></a>
## `mpack_reader_set_error_handler`

Sets the error function to call when an error is flagged on the reader.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | The MPack reader. |
| `error_fn` | `mpack_reader_error_t` | The function to call when an error is flagged on the reader. |

```c
MPACK_INLINE void mpack_reader_set_error_handler ( mpack_reader_t * reader , mpack_reader_error_t error_fn )
```

**Native result:** `void`.

**Call shape [`mpack_reader_set_error_handler`](../document.lm2#L4014):**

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

**Implementation in header:** [mpack-reader.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-359) · [LMX adapter: document.lm2:4007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4007)

Source: [mpack-reader.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-346) · [LMX adapter: document.lm2:4007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4007) · [mpack-reader.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-359) · [LMX adapter: document.lm2:4007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4007)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_03394e2272c173ed"></a>
## `mpack_reader_set_fill`

Sets the fill function to refill the data buffer when it runs out of data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | The MPack reader. |
| `fill` | `mpack_reader_fill_t` | The function to fetch additional data into the buffer. |

```c
void mpack_reader_set_fill ( mpack_reader_t * reader , mpack_reader_fill_t fill )
```

**Native result:** `void`.

**Call shape [`mpack_reader_set_fill`](../document.lm2#L4026):**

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

**C implementation:** [mpack-reader.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-72)

Source: [mpack-reader.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-309) · [LMX adapter: document.lm2:4019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4019) · [mpack-reader.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-326) · [LMX adapter: document.lm2:4019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4019)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_c2ba0969be333332"></a>
## `mpack_reader_set_skip`

Sets the skip function to discard bytes from the source stream.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | The MPack reader. |
| `skip` | `mpack_reader_skip_t` | The function to discard bytes from the source stream. |

```c
void mpack_reader_set_skip ( mpack_reader_t * reader , mpack_reader_skip_t skip )
```

**Native result:** `void`.

**Call shape [`mpack_reader_set_skip`](../document.lm2#L4038):**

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

**C implementation:** [mpack-reader.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-92)

Source: [mpack-reader.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-328) · [LMX adapter: document.lm2:4031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4031) · [mpack-reader.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-344) · [LMX adapter: document.lm2:4031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4031)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_4809df38bfd0bd91"></a>
## `mpack_reader_set_teardown`

Sets the teardown function to call when the reader is destroyed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | The MPack reader. |
| `teardown` | `mpack_reader_teardown_t` | The function to call when the reader is destroyed. |

```c
MPACK_INLINE void mpack_reader_set_teardown ( mpack_reader_t * reader , mpack_reader_teardown_t teardown )
```

**Native result:** `void`.

**Call shape [`mpack_reader_set_teardown`](../document.lm2#L4050):**

```lm2
document\binary\mpack\mpack_reader_set_teardown(input_reader input_teardown)
```

<details>
<summary>Details from the library documentation</summary>

This should normally be used with mpack_reader_set_context() to register
a custom pointer to pass to the teardown function.

</details>

**Implementation in header:** [mpack-reader.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-372) · [LMX adapter: document.lm2:4043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4043)

Source: [mpack-reader.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-363) · [LMX adapter: document.lm2:4043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4043) · [mpack-reader.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-372) · [LMX adapter: document.lm2:4043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4043)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_4de283f9ad930ecc"></a>
## `mpack_reader_track_bytes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `count` | `size_t` | Number of payload bytes consumed or produced within the currently open value. † |

**LMX result type:** `mpack_error_t`.

```c
MPACK_INLINE mpack_error_t mpack_reader_track_bytes ( mpack_reader_t * reader , size_t count )
```

**Native result:** `mpack_error_t`.

**Call shape [`mpack_reader_track_bytes`](../document.lm2#L4423):**

```lm2
document\binary\mpack\mpack_reader_track_bytes(input_reader input_count)
```

**Implementation in header:** [mpack-reader.h:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-944) · [LMX adapter: document.lm2:4416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4416)

Source: [mpack-reader.h:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-944) · [LMX adapter: document.lm2:4416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4416)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_ba9f4684e5afe6a4"></a>
## `mpack_reader_track_element`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `mpack_error_t`.

```c
MPACK_INLINE mpack_error_t mpack_reader_track_element ( mpack_reader_t * reader )
```

**Native result:** `mpack_error_t`.

**Call shape [`mpack_reader_track_element`](../document.lm2#L6538):**

```lm2
document\binary\mpack\mpack_reader_track_element(input_reader)
```

**Implementation in header:** [mpack-reader.h:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-936) · [LMX adapter: document.lm2:6520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6520)

Source: [mpack-reader.h:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-936) · [LMX adapter: document.lm2:6520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6520)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_61a9de2112d48bf1"></a>
## `mpack_reader_track_peek_element`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `mpack_error_t`.

```c
MPACK_INLINE mpack_error_t mpack_reader_track_peek_element ( mpack_reader_t * reader )
```

**Native result:** `mpack_error_t`.

**Call shape [`mpack_reader_track_peek_element`](../document.lm2#L6543):**

```lm2
document\binary\mpack\mpack_reader_track_peek_element(input_reader)
```

**Implementation in header:** [mpack-reader.h:940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-940) · [LMX adapter: document.lm2:6520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6520)

Source: [mpack-reader.h:940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-940) · [LMX adapter: document.lm2:6520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6520)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_c31a2eef012734fe"></a>
## `mpack_reader_track_str_bytes_all`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `count` | `size_t` | Number of payload bytes consumed or produced within the currently open value. † |

**LMX result type:** `mpack_error_t`.

```c
MPACK_INLINE mpack_error_t mpack_reader_track_str_bytes_all ( mpack_reader_t * reader , size_t count )
```

**Native result:** `mpack_error_t`.

**Call shape [`mpack_reader_track_str_bytes_all`](../document.lm2#L4429):**

```lm2
document\binary\mpack\mpack_reader_track_str_bytes_all(input_reader input_count)
```

**Implementation in header:** [mpack-reader.h:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-949) · [LMX adapter: document.lm2:4416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4416)

Source: [mpack-reader.h:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-949) · [LMX adapter: document.lm2:4416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4416)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_64891af5a8ecc44f"></a>
## `mpack_realloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `old_ptr` | `@` | Existing allocation whose used bytes are preserved while resizing. † |
| `used_size` | `size_t` | Number of meaningful bytes to retain from the old allocation. † |
| `new_size` | `size_t` | Requested new allocation size in bytes. † |

**LMX result type:** `@`.

```c
void * mpack_realloc ( void * old_ptr , size_t used_size , size_t new_size )
```

**Native result:** `void *`.

**Call shape [`mpack_realloc`](../document.lm2#L3536):**

```lm2
document\binary\mpack\mpack_realloc(input_old_ptr input_used_size input_new_size)
```

**C implementation:** [mpack-platform.c:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-204)

**Implementation in header:** [mpack-platform.h:1817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=en#line-1817) · [LMX adapter: document.lm2:3527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3527)

Source: [mpack-platform.h:1822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=en#line-1822) · [LMX adapter: document.lm2:3527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3527)

**Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_847b2dbd2ac695ee"></a>
## `mpack_shorten_raw_double_to_float`

Performs a manual shortening conversion on the raw 64-bit representation of a double. This is useful for parsing doubles on platforms that only support floats (such as AVR.)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `uint64_t` | Binary64 bit pattern to convert to a binary32 bit pattern. † |

**LMX result type:** `float`.

```c
MPACK_INLINE float mpack_shorten_raw_double_to_float ( uint64_t d )
```

**Native result:** `float`.

**Call shape [`mpack_shorten_raw_double_to_float`](../document.lm2#L7125):**

```lm2
document\binary\mpack\mpack_shorten_raw_double_to_float(input_d)
```

<details>
<summary>Details from the library documentation</summary>

The significand is truncated rather than rounded and subnormal numbers are
set to 0 so this may not be quite as accurate as a real double-to-float
conversion.

</details>

**Implementation in header:** [mpack-common.h:1007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1007) · [LMX adapter: document.lm2:7118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7118)

Source: [mpack-common.h:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-998) · [LMX adapter: document.lm2:7118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7118) · [mpack-common.h:1007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1007) · [LMX adapter: document.lm2:7118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7118)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:1007 (mpack: mpack_shorten_raw_double_to_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1007) · [LMX adapter: document.lm2:7118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7118)


<a id="method-capi_c61408ee6c15329f"></a>
## `mpack_should_read_bytes_inplace`

Returns true if it's a good idea to read the given number of bytes in-place.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `count` | `size_t` | Number of payload bytes to read, skip, or test for an in-place read. † |

**LMX result type:** `native_bool`.

```c
MPACK_INLINE bool mpack_should_read_bytes_inplace ( mpack_reader_t * reader , size_t count )
```

**Native result:** `bool`.

**Call shape [`mpack_should_read_bytes_inplace`](../document.lm2#L4455):**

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

**Implementation in header:** [mpack-reader.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-708) · [LMX adapter: document.lm2:4433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4433)

Source: [mpack-reader.h:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-694) · [LMX adapter: document.lm2:4433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4433) · [mpack-reader.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-708) · [LMX adapter: document.lm2:4433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4433)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_8a3379c356e9cefb"></a>
## `mpack_skip_bytes`

Skips bytes from the underlying stream. This is used only to skip the contents of a string, binary blob or extension object.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `count` | `size_t` | Number of payload bytes to read, skip, or test for an in-place read. † |

```c
void mpack_skip_bytes ( mpack_reader_t * reader , size_t count )
```

**Native result:** `void`.

**Call shape [`mpack_skip_bytes`](../document.lm2#L4480):**

```lm2
document\binary\mpack\mpack_skip_bytes(input_reader input_count)
```

**C implementation:** [mpack-reader.c:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-395)

Source: [mpack-reader.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-493) · [LMX adapter: document.lm2:4472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4472) · [mpack-reader.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-497) · [LMX adapter: document.lm2:4472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4472)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_fb45552f692c8c72"></a>
## `mpack_start_array`

Opens an array.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `count` | `uint32_t` | Number of array elements declared or required for this MessagePack container. † |

```c
void mpack_start_array ( mpack_writer_t * writer , uint32_t count )
```

**Native result:** `void`.

**Call shape [`mpack_start_array`](../document.lm2#L5631):**

```lm2
document\binary\mpack\mpack_start_array(input_writer input_count)
```

<details>
<summary>Details from the library documentation</summary>

`count` elements must follow, and mpack_finish_array() must be called
when done.

If you do not know the number of elements to be written ahead of time, call
mpack_build_array() instead.

see: mpack_finish_array()
see: mpack_build_array() to count the number of elements automatically

</details>

**C implementation:** [mpack-writer.c:1143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1143)

Source: [mpack-writer.h:676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-676) · [LMX adapter: document.lm2:5624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5624) · [mpack-writer.h:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-688) · [LMX adapter: document.lm2:5624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5624)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_ff07501cb1ac410a"></a>
## `mpack_start_bin`

Opens a binary blob. `count` bytes should be written with calls to mpack_write_bytes(), and mpack_finish_bin() should be called when done.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `count` | `uint32_t` | Length of the payload or compared string in bytes, excluding any C-string terminator. † |

```c
void mpack_start_bin ( mpack_writer_t * writer , uint32_t count )
```

**Native result:** `void`.

**Call shape [`mpack_start_bin`](../document.lm2#L5639):**

```lm2
document\binary\mpack\mpack_start_bin(input_writer input_count)
```

**C implementation:** [mpack-writer.c:1202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1202)

Source: [mpack-writer.h:979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-979) · [LMX adapter: document.lm2:5624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5624) · [mpack-writer.h:984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-984) · [LMX adapter: document.lm2:5624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5624)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_e3ccc3e330654e04"></a>
## `mpack_start_ext`

Opens an extension type. `count` bytes should be written with calls to mpack_write_bytes(), and mpack_finish_ext() should be called when done.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `exttype` | `int8_t` | Signed extension type identifier encoded with this payload. † |
| `count` | `uint32_t` | Length of the payload or compared string in bytes, excluding any C-string terminator. † |

```c
void mpack_start_ext ( mpack_writer_t * writer , int8_t exttype , uint32_t count )
```

**Native result:** `void`.

**Call shape [`mpack_start_ext`](../document.lm2#L5393):**

```lm2
document\binary\mpack\mpack_start_ext(input_writer input_exttype input_count)
```

<details>
<summary>Details from the library documentation</summary>

Extension types [0, 127] are available for application-specific types. Extension
types [-128, -1] are reserved for future extensions of MessagePack.

note: This requires `MPACK_EXTENSIONS`.

</details>

**C implementation:** [mpack-writer.c:1209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1209)

Source: [mpack-writer.h:987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-987) · [LMX adapter: document.lm2:5383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5383) · [mpack-writer.h:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-997) · [LMX adapter: document.lm2:5383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5383)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_bd2f290699c30e4c"></a>
## `mpack_start_map`

Opens a map.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `count` | `uint32_t` | Number of key/value pairs declared or required for this MessagePack container. † |

```c
void mpack_start_map ( mpack_writer_t * writer , uint32_t count )
```

**Native result:** `void`.

**Call shape [`mpack_start_map`](../document.lm2#L5646):**

```lm2
document\binary\mpack\mpack_start_map(input_writer input_count)
```

<details>
<summary>Details from the library documentation</summary>

`count * 2` elements must follow, and mpack_finish_map() must be called
when done.

If you do not know the number of elements to be written ahead of time, call
mpack_build_map() instead.

Remember that while map elements in MessagePack are implicitly ordered,
they are not ordered in JSON. If you need elements to be read back
in the order they are written, consider use an array instead.

see: mpack_finish_map()
see: mpack_build_map() to count the number of key/value pairs automatically

</details>

**C implementation:** [mpack-writer.c:1150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1150)

Source: [mpack-writer.h:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-690) · [LMX adapter: document.lm2:5624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5624) · [mpack-writer.h:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-706) · [LMX adapter: document.lm2:5624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5624)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_bb8280610c50e2db"></a>
## `mpack_start_str`

Opens a string. `count` bytes should be written with calls to mpack_write_bytes(), and mpack_finish_str() should be called when done.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `count` | `uint32_t` | Length of the payload or compared string in bytes, excluding any C-string terminator. † |

```c
void mpack_start_str ( mpack_writer_t * writer , uint32_t count )
```

**Native result:** `void`.

**Call shape [`mpack_start_str`](../document.lm2#L5654):**

```lm2
document\binary\mpack\mpack_start_str(input_writer input_count)
```

<details>
<summary>Details from the library documentation</summary>

To write an entire string at once, use mpack_write_str() or
mpack_write_cstr() instead.

MPack does not care about the underlying encoding, but UTF-8 is highly
recommended, especially for compatibility with JSON.

</details>

**C implementation:** [mpack-writer.c:1196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1196)

Source: [mpack-writer.h:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-966) · [LMX adapter: document.lm2:5624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5624) · [mpack-writer.h:977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-977) · [LMX adapter: document.lm2:5624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5624)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_29274a4e3c6cc227"></a>
## `mpack_store_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@char` | Destination for the encoded numeric representation. † |
| `value` | `double` | Numeric value to encode into the destination bytes. † |

```c
MPACK_INLINE void mpack_store_double ( char * p , double value )
```

**Native result:** `void`.

**Call shape [`mpack_store_double`](../document.lm2#L3547):**

```lm2
document\binary\mpack\mpack_store_double(input_p input_value)
```

**Implementation in header:** [mpack-common.h:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-986) · [LMX adapter: document.lm2:3541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3541)

Source: [mpack-common.h:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-986) · [LMX adapter: document.lm2:3541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3541)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:986 (mpack: mpack_store_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-986) · [LMX adapter: document.lm2:3541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3541)


<a id="method-capi_25aa60895af49d20"></a>
## `mpack_store_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@char` | Destination for the encoded numeric representation. † |
| `value` | `float` | Numeric value to encode into the destination bytes. † |

```c
MPACK_INLINE void mpack_store_float ( char * p , float value )
```

**Native result:** `void`.

**Call shape [`mpack_store_float`](../document.lm2#L3558):**

```lm2
document\binary\mpack\mpack_store_float(input_p input_value)
```

**Implementation in header:** [mpack-common.h:974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-974) · [LMX adapter: document.lm2:3552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3552)

Source: [mpack-common.h:974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-974) · [LMX adapter: document.lm2:3552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3552)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:974 (mpack: mpack_store_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-974) · [LMX adapter: document.lm2:3552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3552)


<a id="method-capi_75dca7baaf3576b1"></a>
## `mpack_store_i16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@char` | Destination for the encoded numeric representation. † |
| `val` | `int16_t` | Numeric value to encode into the destination bytes. † |

```c
MPACK_INLINE void mpack_store_i16 ( char * p , int16_t val )
```

**Native result:** `void`.

**Call shape [`mpack_store_i16`](../document.lm2#L3569):**

```lm2
document\binary\mpack\mpack_store_i16(input_p input_val)
```

**Implementation in header:** [mpack-common.h:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-943) · [LMX adapter: document.lm2:3563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3563)

Source: [mpack-common.h:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-943) · [LMX adapter: document.lm2:3563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3563)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:943 (mpack: mpack_store_i16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-943) · [LMX adapter: document.lm2:3563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3563)


<a id="method-capi_e721a25d72d990e1"></a>
## `mpack_store_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@char` | Destination for the encoded numeric representation. † |
| `val` | `int32_t` | Numeric value to encode into the destination bytes. † |

```c
MPACK_INLINE void mpack_store_i32 ( char * p , int32_t val )
```

**Native result:** `void`.

**Call shape [`mpack_store_i32`](../document.lm2#L3580):**

```lm2
document\binary\mpack\mpack_store_i32(input_p input_val)
```

**Implementation in header:** [mpack-common.h:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-944) · [LMX adapter: document.lm2:3574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3574)

Source: [mpack-common.h:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-944) · [LMX adapter: document.lm2:3574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3574)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:944 (mpack: mpack_store_i32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-944) · [LMX adapter: document.lm2:3574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3574)


<a id="method-capi_f13c67308d97362f"></a>
## `mpack_store_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@char` | Destination for the encoded numeric representation. † |
| `val` | `int64_t` | Numeric value to encode into the destination bytes. † |

```c
MPACK_INLINE void mpack_store_i64 ( char * p , int64_t val )
```

**Native result:** `void`.

**Call shape [`mpack_store_i64`](../document.lm2#L3591):**

```lm2
document\binary\mpack\mpack_store_i64(input_p input_val)
```

**Implementation in header:** [mpack-common.h:945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-945) · [LMX adapter: document.lm2:3585](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3585)

Source: [mpack-common.h:945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-945) · [LMX adapter: document.lm2:3585](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3585)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:945 (mpack: mpack_store_i64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-945) · [LMX adapter: document.lm2:3585](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3585)


<a id="method-capi_2596d32edeebfe11"></a>
## `mpack_store_i8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@char` | Destination for the encoded numeric representation. † |
| `val` | `int8_t` | Numeric value to encode into the destination bytes. † |

```c
MPACK_INLINE void mpack_store_i8 ( char * p , int8_t val )
```

**Native result:** `void`.

**Call shape [`mpack_store_i8`](../document.lm2#L3602):**

```lm2
document\binary\mpack\mpack_store_i8(input_p input_val)
```

**Implementation in header:** [mpack-common.h:942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-942) · [LMX adapter: document.lm2:3596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3596)

Source: [mpack-common.h:942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-942) · [LMX adapter: document.lm2:3596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3596)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:942 (mpack: mpack_store_i8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-942) · [LMX adapter: document.lm2:3596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3596)


<a id="method-capi_ba6a49ea38e2fdb1"></a>
## `mpack_store_u16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@char` | Destination for the encoded numeric representation. † |
| `val` | `uint16_t` | Numeric value to encode into the destination bytes. † |

```c
MPACK_INLINE void mpack_store_u16 ( char * p , uint16_t val )
```

**Native result:** `void`.

**Call shape [`mpack_store_u16`](../document.lm2#L3613):**

```lm2
document\binary\mpack\mpack_store_u16(input_p input_val)
```

**Implementation in header:** [mpack-common.h:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-897) · [LMX adapter: document.lm2:3607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3607)

Source: [mpack-common.h:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-897) · [LMX adapter: document.lm2:3607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3607)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:897 (mpack: mpack_store_u16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-897) · [LMX adapter: document.lm2:3607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3607)


<a id="method-capi_4a1f90953d74d6e5"></a>
## `mpack_store_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@char` | Destination for the encoded numeric representation. † |
| `val` | `uint32_t` | Numeric value to encode into the destination bytes. † |

```c
MPACK_INLINE void mpack_store_u32 ( char * p , uint32_t val )
```

**Native result:** `void`.

**Call shape [`mpack_store_u32`](../document.lm2#L3624):**

```lm2
document\binary\mpack\mpack_store_u32(input_p input_val)
```

**Implementation in header:** [mpack-common.h:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-908) · [LMX adapter: document.lm2:3618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3618)

Source: [mpack-common.h:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-908) · [LMX adapter: document.lm2:3618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3618)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:908 (mpack: mpack_store_u32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-908) · [LMX adapter: document.lm2:3618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3618)


<a id="method-capi_e1353552cf7bf3d9"></a>
## `mpack_store_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@char` | Destination for the encoded numeric representation. † |
| `val` | `uint64_t` | Numeric value to encode into the destination bytes. † |

```c
MPACK_INLINE void mpack_store_u64 ( char * p , uint64_t val )
```

**Native result:** `void`.

**Call shape [`mpack_store_u64`](../document.lm2#L3635):**

```lm2
document\binary\mpack\mpack_store_u64(input_p input_val)
```

**Implementation in header:** [mpack-common.h:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-921) · [LMX adapter: document.lm2:3629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3629)

Source: [mpack-common.h:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-921) · [LMX adapter: document.lm2:3629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3629)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:921 (mpack: mpack_store_u64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-921) · [LMX adapter: document.lm2:3629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3629)


<a id="method-capi_2020525d38ffc6af"></a>
## `mpack_store_u8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@char` | Destination for the encoded numeric representation. † |
| `val` | `uint8_t` | Numeric value to encode into the destination bytes. † |

```c
MPACK_INLINE void mpack_store_u8 ( char * p , uint8_t val )
```

**Native result:** `void`.

**Call shape [`mpack_store_u8`](../document.lm2#L3646):**

```lm2
document\binary\mpack\mpack_store_u8(input_p input_val)
```

**Implementation in header:** [mpack-common.h:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-892) · [LMX adapter: document.lm2:3640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3640)

Source: [mpack-common.h:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-892) · [LMX adapter: document.lm2:3640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3640)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:892 (mpack: mpack_store_u8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-892) · [LMX adapter: document.lm2:3640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3640)


<a id="method-capi_e929009c2c9d9af3"></a>
## `mpack_str_check_no_null`

Returns true if the given string has no null bytes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |
| `bytes` | `size_t` | Amount of data measured in bytes. † |

**LMX result type:** `native_bool`.

```c
bool mpack_str_check_no_null ( const char * str , size_t bytes )
```

**Native result:** `bool`.

**Call shape [`mpack_str_check_no_null`](../document.lm2#L2985):**

```lm2
document\binary\mpack\mpack_str_check_no_null(input_str input_bytes)
```

**C implementation:** [mpack-common.c:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-699)

Source: [mpack-common.h:1174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1174) · [LMX adapter: document.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2977) · [mpack-common.h:1177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1177) · [LMX adapter: document.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2977)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:1177 (mpack: mpack_str_check_no_null)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1177) · [LMX adapter: document.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2977)


<a id="method-capi_7c2f294203b31359"></a>
## `mpack_strlen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const: @char` | Zero-terminated string whose byte length is measured. † |

**LMX result type:** `size_t`.

```c
size_t mpack_strlen ( const char * s )
```

**Native result:** `size_t`.

**Call shape [`mpack_strlen`](../document.lm2#L2879):**

```lm2
document\binary\mpack\mpack_strlen(input_s)
```

**C implementation:** [mpack-platform.c:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-193)

Source: [mpack-platform.h:1774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=en#line-1774) · [LMX adapter: document.lm2:2874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2874)

**Further reading:** [DevDocs: strlen (related C operation)](https://devdocs.io/c/string/byte/strlen) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_ab0a9b87d158aeeb"></a>
## `mpack_tag_array`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `count` | `int32_t` | Number of array elements declared or required for this MessagePack container. † |

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_array ( int32_t count )
```

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_array`](../document.lm2#L2919):**

```lm2
document\binary\mpack\mpack_tag_array(input_count)
```

<details>
<summary>Details from the library documentation</summary>

deprecated: Renamed to mpack_tag_make_array().

</details>

**Implementation in header:** [mpack-common.h:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-806) · [LMX adapter: document.lm2:2914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2914)

Source: [mpack-common.h:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-805) · [LMX adapter: document.lm2:2914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2914) · [mpack-common.h:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-806) · [LMX adapter: document.lm2:2914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2914)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:806 (mpack: mpack_tag_array)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-806) · [LMX adapter: document.lm2:2914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2914)


<a id="method-capi_16462462601c975c"></a>
## `mpack_tag_array_count`

Gets the number of elements in an array tag.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `@mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

**LMX result type:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_tag_array_count ( mpack_tag_t * tag )
```

**Native result:** `uint32_t`.

**Call shape [`mpack_tag_array_count`](../document.lm2#L6784):**

```lm2
document\binary\mpack\mpack_tag_array_count(input_tag)
```

<details>
<summary>Details from the library documentation</summary>

This asserts that the type in the tag is `mpack_type_array`. (No check is
performed if MPACK_DEBUG is not set.)

see: mpack_type_array

</details>

**Implementation in header:** [mpack-common.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-536) · [LMX adapter: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6778)

Source: [mpack-common.h:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-528) · [LMX adapter: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6778) · [mpack-common.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-536) · [LMX adapter: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6778)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:536 (mpack: mpack_tag_array_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-536) · [LMX adapter: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6778)


<a id="method-capi_45a6f9a1a3683af5"></a>
## `mpack_tag_bin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `length` | `int32_t` | Length of the payload or compared string in bytes, excluding any C-string terminator. † |

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_bin ( int32_t length )
```

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_bin`](../document.lm2#L2933):**

```lm2
document\binary\mpack\mpack_tag_bin(input_length)
```

<details>
<summary>Details from the library documentation</summary>

deprecated: Renamed to mpack_tag_make_bin().

</details>

**Implementation in header:** [mpack-common.h:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-821) · [LMX adapter: document.lm2:2928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2928)

Source: [mpack-common.h:820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-820) · [LMX adapter: document.lm2:2928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2928) · [mpack-common.h:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-821) · [LMX adapter: document.lm2:2928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2928)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:821 (mpack: mpack_tag_bin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-821) · [LMX adapter: document.lm2:2928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2928)


<a id="method-capi_ddda060de90c8e35"></a>
## `mpack_tag_bin_length`

Gets the length in bytes of a bin-type tag.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `@mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

**LMX result type:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_tag_bin_length ( mpack_tag_t * tag )
```

**Native result:** `uint32_t`.

**Call shape [`mpack_tag_bin_length`](../document.lm2#L6790):**

```lm2
document\binary\mpack\mpack_tag_bin_length(input_tag)
```

<details>
<summary>Details from the library documentation</summary>

This asserts that the type in the tag is `mpack_type_bin`. (No check is
performed if MPACK_DEBUG is not set.)

see: mpack_type_bin

</details>

**Implementation in header:** [mpack-common.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-575) · [LMX adapter: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6778)

Source: [mpack-common.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-567) · [LMX adapter: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6778) · [mpack-common.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-575) · [LMX adapter: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6778)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:575 (mpack: mpack_tag_bin_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-575) · [LMX adapter: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6778)


<a id="method-capi_caf86b5385a99251"></a>
## `mpack_tag_bool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `native_bool` | Scalar value stored in the new MessagePack tag. † |

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_bool ( bool value )
```

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_bool`](../document.lm2#L6371):**

```lm2
document\binary\mpack\mpack_tag_bool(input_value)
```

<details>
<summary>Details from the library documentation</summary>

deprecated: Renamed to mpack_tag_make_bool().

</details>

**Implementation in header:** [mpack-common.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-767) · [LMX adapter: document.lm2:6366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6366)

Source: [mpack-common.h:766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-766) · [LMX adapter: document.lm2:6366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6366) · [mpack-common.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-767) · [LMX adapter: document.lm2:6366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6366)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:767 (mpack: mpack_tag_bool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-767) · [LMX adapter: document.lm2:6366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6366)


<a id="method-capi_5d1fbdd6b9a35e90"></a>
## `mpack_tag_bool_value`

Gets the boolean value of a bool-type tag. The tag must be of type @ref mpack_type_bool.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `@mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

**LMX result type:** `native_bool`.

```c
MPACK_INLINE bool mpack_tag_bool_value ( mpack_tag_t * tag )
```

**Native result:** `bool`.

**Call shape [`mpack_tag_bool_value`](../document.lm2#L6774):**

```lm2
document\binary\mpack\mpack_tag_bool_value(input_tag)
```

<details>
<summary>Details from the library documentation</summary>

This asserts that the type in the tag is `mpack_type_bool`. (No check is
performed if MPACK_DEBUG is not set.)

</details>

**Implementation in header:** [mpack-common.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-443) · [LMX adapter: document.lm2:6768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6768)

Source: [mpack-common.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-436) · [LMX adapter: document.lm2:6768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6768) · [mpack-common.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-443) · [LMX adapter: document.lm2:6768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6768)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:443 (mpack: mpack_tag_bool_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-443) · [LMX adapter: document.lm2:6768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6768)


<a id="method-capi_11dc1d7811d71460"></a>
## `mpack_tag_bytes`

Gets the length in bytes of a str-, bin- or ext-type tag.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `@mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

**LMX result type:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_tag_bytes ( mpack_tag_t * tag )
```

**Native result:** `uint32_t`.

**Call shape [`mpack_tag_bytes`](../document.lm2#L6796):**

```lm2
document\binary\mpack\mpack_tag_bytes(input_tag)
```

<a id="worked-capi_11dc1d7811d71460"></a>
**LMX example · `mpack_tag_bytes`**

Compare the result of `mpack_tag_bytes` with a threshold of 16, including the boundary.

```lm2
uint32_t: measured := document\binary\mpack\mpack_tag_bytes(tag)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

<details>
<summary>Details from the library documentation</summary>

This asserts that the type in the tag is `mpack_type_str`, @ref
mpack_type_bin or `mpack_type_ext`. (No check is performed if MPACK_DEBUG
is not set.)

see: mpack_type_str
see: mpack_type_bin
see: mpack_type_ext

</details>

**Implementation in header:** [mpack-common.h:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-623) · [LMX adapter: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6778)

Source: [mpack-common.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-612) · [LMX adapter: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6778) · [mpack-common.h:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-623) · [LMX adapter: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6778)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:623 (mpack: mpack_tag_bytes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-623) · [LMX adapter: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6778)


<a id="method-capi_bbc083addf5f7e75"></a>
## `mpack_tag_cmp`

Compares two tags with an arbitrary fixed ordering. Returns 0 if the tags are equal, a negative integer if left comes before right, or a positive integer otherwise.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `left` | `mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |
| `right` | `mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

**LMX result type:** `int`.

```c
int mpack_tag_cmp ( mpack_tag_t left , mpack_tag_t right )
```

**Native result:** `int`.

**Call shape [`mpack_tag_cmp`](../document.lm2#L6217):**

```lm2
document\binary\mpack\mpack_tag_cmp(input_left input_right)
```

<details>
<summary>Details from the library documentation</summary>

warning: The ordering is not guaranteed to be preserved across MPack versions; do
not rely on it in persistent data.

warning: Floating point numbers are compared bit-for-bit, not using the language's
operator==. This means that NaNs with matching representation will compare equal.
This behaviour is up for debate; see comments in the definition of mpack_tag_cmp().

See mpack_tag_equal() for more information on when tags are considered equal.

</details>

**C implementation:** [mpack-common.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-80)

Source: [mpack-common.h:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-652) · [LMX adapter: document.lm2:6208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6208) · [mpack-common.h:666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-666) · [LMX adapter: document.lm2:6208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6208)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:666 (mpack: mpack_tag_cmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-666) · [LMX adapter: document.lm2:6208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6208)


<a id="method-capi_a667dfe9e86dceb4"></a>
## `mpack_tag_debug_describe`

Generates a debug string description of the given tag into the given buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |
| `buffer` | `@char` | Destination for the formatted diagnostic text. † |
| `buffer_size` | `size_t` | Length or extent of the data referenced by `buffer`. † |

```c
void mpack_tag_debug_describe ( mpack_tag_t tag , char * buffer , size_t buffer_size )
```

**Native result:** `void`.

**Call shape [`mpack_tag_debug_describe`](../document.lm2#L3448):**

```lm2
document\binary\mpack\mpack_tag_debug_describe(input_tag input_buffer input_buffer_size)
```

<details>
<summary>Details from the library documentation</summary>

This is only available in debug mode, and only if stdio is available (since
it uses snprintf().) It's strictly for debugging purposes.

</details>

**C implementation:** [mpack-common.c:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-345)

Source: [mpack-common.h:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-701) · [LMX adapter: document.lm2:3439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3439) · [mpack-common.h:707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-707) · [LMX adapter: document.lm2:3439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3439)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:707 (mpack: mpack_tag_debug_describe)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-707) · [LMX adapter: document.lm2:3439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3439)


<a id="method-capi_cf9a7b54e64b30b9"></a>
## `mpack_tag_debug_pseudo_json`

Generates a json-like debug description of the given tag into the given buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |
| `buffer` | `@char` | Destination for the formatted diagnostic text. † |
| `buffer_size` | `size_t` | Length or extent of the data referenced by `buffer`. † |
| `prefix` | `const: @char` | Initial bytes of a binary or extension payload used in the diagnostic preview. † |
| `prefix_size` | `size_t` | Length or extent of the data referenced by `prefix`. † |

```c
void mpack_tag_debug_pseudo_json ( mpack_tag_t tag , char * buffer , size_t buffer_size , const char * prefix , size_t prefix_size )
```

**Native result:** `void`.

**Call shape [`mpack_tag_debug_pseudo_json`](../document.lm2#L3466):**

```lm2
document\binary\mpack\mpack_tag_debug_pseudo_json(input_tag input_buffer input_buffer_size input_prefix input_prefix_size)
```

<details>
<summary>Details from the library documentation</summary>

This is only available in debug mode, and only if stdio is available (since
it uses snprintf().) It's strictly for debugging purposes.

The prefix is used to print the first few hexadecimal bytes of a bin or ext
type. Pass NULL if not a bin or ext.

</details>

**C implementation:** [mpack-common.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-278)

Source: [mpack-common.h:689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-689) · [LMX adapter: document.lm2:3453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3453) · [mpack-common.h:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-698) · [LMX adapter: document.lm2:3453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3453)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:698 (mpack: mpack_tag_debug_pseudo_json)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-698) · [LMX adapter: document.lm2:3453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3453)


<a id="method-capi_62a311f8283fbbd0"></a>
## `mpack_tag_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `double` | Scalar value stored in the new MessagePack tag. † |

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_double ( double value )
```

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_double`](../document.lm2#L2899):**

```lm2
document\binary\mpack\mpack_tag_double(input_value)
```

<details>
<summary>Details from the library documentation</summary>

deprecated: Renamed to mpack_tag_make_double().

</details>

**Implementation in header:** [mpack-common.h:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-800) · [LMX adapter: document.lm2:2894](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2894)

Source: [mpack-common.h:799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-799) · [LMX adapter: document.lm2:2894](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2894) · [mpack-common.h:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-800) · [LMX adapter: document.lm2:2894](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2894)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:800 (mpack: mpack_tag_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-800) · [LMX adapter: document.lm2:2894](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2894)


<a id="method-capi_8496173febf5ce3e"></a>
## `mpack_tag_equal`

Compares two tags for equality. Tags are considered equal if the types are compatible and the values (for non-compound types) are equal.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `left` | `mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |
| `right` | `mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

**LMX result type:** `native_bool`.

```c
MPACK_INLINE bool mpack_tag_equal ( mpack_tag_t left , mpack_tag_t right )
```

**Native result:** `bool`.

**Call shape [`mpack_tag_equal`](../document.lm2#L6230):**

```lm2
document\binary\mpack\mpack_tag_equal(input_left input_right)
```

<details>
<summary>Details from the library documentation</summary>

The field width of variable-width fields is ignored (and in fact is not stored
in a tag), and positive numbers in signed integers are considered equal to their
unsigned counterparts. So for example the value 1 stored as a positive fixint
is equal to the value 1 stored in a 64-bit unsigned integer field.

The "extension type" of an extension object is considered part of the value
and must match exactly.

warning: Floating point numbers are compared bit-for-bit, not using the language's
operator==. This means that NaNs with matching representation will compare equal.
This behaviour is up for debate; see comments in the definition of mpack_tag_cmp().

</details>

**Implementation in header:** [mpack-common.h:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-684) · [LMX adapter: document.lm2:6221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6221)

Source: [mpack-common.h:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-668) · [LMX adapter: document.lm2:6221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6221) · [mpack-common.h:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-684) · [LMX adapter: document.lm2:6221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6221)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:684 (mpack: mpack_tag_equal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-684) · [LMX adapter: document.lm2:6221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6221)


<a id="method-capi_cc52c2d0211f2529"></a>
## `mpack_tag_ext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `exttype` | `int8_t` | Signed extension type identifier encoded with this payload. † |
| `length` | `int32_t` | Length of the payload or compared string in bytes, excluding any C-string terminator. † |

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_ext ( int8_t exttype , int32_t length )
```

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_ext`](../document.lm2#L3075):**

```lm2
document\binary\mpack\mpack_tag_ext(input_exttype input_length)
```

<details>
<summary>Details from the library documentation</summary>

deprecated: Renamed to mpack_tag_make_ext().

</details>

**Implementation in header:** [mpack-common.h:827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-827) · [LMX adapter: document.lm2:3068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3068)

Source: [mpack-common.h:826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-826) · [LMX adapter: document.lm2:3068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3068) · [mpack-common.h:827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-827) · [LMX adapter: document.lm2:3068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3068)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:827 (mpack: mpack_tag_ext)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-827) · [LMX adapter: document.lm2:3068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3068)


<a id="method-capi_45c40b305d178bf6"></a>
## `mpack_tag_ext_exttype`

Gets the extension type (exttype) of an ext-type tag.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `@mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

**LMX result type:** `int8_t`.

```c
MPACK_INLINE int8_t mpack_tag_ext_exttype ( mpack_tag_t * tag )
```

**Native result:** `int8_t`.

**Call shape [`mpack_tag_ext_exttype`](../document.lm2#L6754):**

```lm2
document\binary\mpack\mpack_tag_ext_exttype(input_tag)
```

<details>
<summary>Details from the library documentation</summary>

This asserts that the type in the tag is `mpack_type_ext`. (No check is
performed if MPACK_DEBUG is not set.)

note: This requires `MPACK_EXTENSIONS`.

see: mpack_type_ext

</details>

**Implementation in header:** [mpack-common.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-606) · [LMX adapter: document.lm2:6748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6748)

Source: [mpack-common.h:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-596) · [LMX adapter: document.lm2:6748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6748) · [mpack-common.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-606) · [LMX adapter: document.lm2:6748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6748)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:606 (mpack: mpack_tag_ext_exttype)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-606) · [LMX adapter: document.lm2:6748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6748)


<a id="method-capi_b413c11326296a00"></a>
## `mpack_tag_ext_length`

Gets the length in bytes of an ext-type tag.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `@mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

**LMX result type:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_tag_ext_length ( mpack_tag_t * tag )
```

**Native result:** `uint32_t`.

**Call shape [`mpack_tag_ext_length`](../document.lm2#L6802):**

```lm2
document\binary\mpack\mpack_tag_ext_length(input_tag)
```

<details>
<summary>Details from the library documentation</summary>

This asserts that the type in the tag is `mpack_type_ext`. (No check is
performed if MPACK_DEBUG is not set.)

note: This requires `MPACK_EXTENSIONS`.

see: mpack_type_ext

</details>

**Implementation in header:** [mpack-common.h:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-591) · [LMX adapter: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6778)

Source: [mpack-common.h:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-581) · [LMX adapter: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6778) · [mpack-common.h:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-591) · [LMX adapter: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6778)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:591 (mpack: mpack_tag_ext_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-591) · [LMX adapter: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6778)


<a id="method-capi_3e3b359fa1ff6edb"></a>
## `mpack_tag_false`

### Arguments

No arguments.

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_false ( void )
```

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_false`](../document.lm2#L6386):**

```lm2
document\binary\mpack\mpack_tag_false()
```

<details>
<summary>Details from the library documentation</summary>

deprecated: Renamed to mpack_tag_make_false().

</details>

**Implementation in header:** [mpack-common.h:777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-777) · [LMX adapter: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6381)

Source: [mpack-common.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-776) · [LMX adapter: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6381) · [mpack-common.h:777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-777) · [LMX adapter: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6381)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:777 (mpack: mpack_tag_false)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-777) · [LMX adapter: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6381)


<a id="method-capi_f2a08b00038e367b"></a>
## `mpack_tag_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `float` | Scalar value stored in the new MessagePack tag. † |

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_float ( float value )
```

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_float`](../document.lm2#L2909):**

```lm2
document\binary\mpack\mpack_tag_float(input_value)
```

<details>
<summary>Details from the library documentation</summary>

deprecated: Renamed to mpack_tag_make_float().

</details>

**Implementation in header:** [mpack-common.h:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-793) · [LMX adapter: document.lm2:2904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2904)

Source: [mpack-common.h:792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-792) · [LMX adapter: document.lm2:2904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2904) · [mpack-common.h:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-793) · [LMX adapter: document.lm2:2904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2904)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:793 (mpack: mpack_tag_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-793) · [LMX adapter: document.lm2:2904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2904)


<a id="method-capi_4e55c5905d5c51a7"></a>
## `mpack_tag_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `int64_t` | Scalar value stored in the new MessagePack tag. † |

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_int ( int64_t value )
```

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_int`](../document.lm2#L2948):**

```lm2
document\binary\mpack\mpack_tag_int(input_value)
```

<details>
<summary>Details from the library documentation</summary>

deprecated: Renamed to mpack_tag_make_int().

</details>

**Implementation in header:** [mpack-common.h:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-782) · [LMX adapter: document.lm2:2943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2943)

Source: [mpack-common.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-781) · [LMX adapter: document.lm2:2943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2943) · [mpack-common.h:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-782) · [LMX adapter: document.lm2:2943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2943)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:782 (mpack: mpack_tag_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-782) · [LMX adapter: document.lm2:2943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2943)


<a id="method-capi_3ba1f55bc3aebff7"></a>
## `mpack_tag_int_value`

Gets the signed integer value of an int-type tag.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `@mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

**LMX result type:** `int64_t`.

```c
MPACK_INLINE int64_t mpack_tag_int_value ( mpack_tag_t * tag )
```

**Native result:** `int64_t`.

**Call shape [`mpack_tag_int_value`](../document.lm2#L6744):**

```lm2
document\binary\mpack\mpack_tag_int_value(input_tag)
```

<details>
<summary>Details from the library documentation</summary>

This asserts that the type in the tag is `mpack_type_int`. (No check is
performed if MPACK_DEBUG is not set.)

warning: This does not convert between signed and unsigned tags! A positive
integer may be stored in a tag as either `mpack_type_int` or @ref
mpack_type_uint. You must check the type first; this can only be used if the
type is `mpack_type_int`.

see: mpack_type_int

</details>

**Implementation in header:** [mpack-common.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-461) · [LMX adapter: document.lm2:6738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6738)

Source: [mpack-common.h:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-448) · [LMX adapter: document.lm2:6738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6738) · [mpack-common.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-461) · [LMX adapter: document.lm2:6738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6738)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:461 (mpack: mpack_tag_int_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-461) · [LMX adapter: document.lm2:6738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6738)


<a id="method-capi_25667c6f7a638ca4"></a>
## `mpack_tag_make_array`

Generates an array tag.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `count` | `uint32_t` | Number of array elements declared or required for this MessagePack container. † |

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_array ( uint32_t count )
```

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_make_array`](../document.lm2#L7091):**

```lm2
document\binary\mpack\mpack_tag_make_array(input_count)
```

**Implementation in header:** [mpack-common.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-374) · [LMX adapter: document.lm2:7085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7085)

Source: [mpack-common.h:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-373) · [LMX adapter: document.lm2:7085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7085) · [mpack-common.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-374) · [LMX adapter: document.lm2:7085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7085)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:374 (mpack: mpack_tag_make_array)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-374) · [LMX adapter: document.lm2:7085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7085)


<a id="method-capi_6fa76d440c8a4648"></a>
## `mpack_tag_make_bin`

Generates a bin tag.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `length` | `uint32_t` | Length of the payload or compared string in bytes, excluding any C-string terminator. † |

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_bin ( uint32_t length )
```

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_make_bin`](../document.lm2#L7107):**

```lm2
document\binary\mpack\mpack_tag_make_bin(input_length)
```

**Implementation in header:** [mpack-common.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-398) · [LMX adapter: document.lm2:7101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7101)

Source: [mpack-common.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-397) · [LMX adapter: document.lm2:7101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7101) · [mpack-common.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-398) · [LMX adapter: document.lm2:7101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7101)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:398 (mpack: mpack_tag_make_bin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-398) · [LMX adapter: document.lm2:7101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7101)


<a id="method-capi_dc4fb3e1a2c63181"></a>
## `mpack_tag_make_bool`

Generates a bool tag.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `native_bool` | Scalar value encoded in the MessagePack output. † |

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_bool ( bool value )
```

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_make_bool`](../document.lm2#L6377):**

```lm2
document\binary\mpack\mpack_tag_make_bool(input_value)
```

**Implementation in header:** [mpack-common.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-306) · [LMX adapter: document.lm2:6366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6366)

Source: [mpack-common.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-305) · [LMX adapter: document.lm2:6366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6366) · [mpack-common.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-306) · [LMX adapter: document.lm2:6366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6366)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:306 (mpack: mpack_tag_make_bool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-306) · [LMX adapter: document.lm2:6366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6366)


<a id="method-capi_e42ccc50ac8d0c5c"></a>
## `mpack_tag_make_ext`

Generates an ext tag.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `exttype` | `int8_t` | Signed extension type identifier encoded with this payload. † |
| `length` | `uint32_t` | Length of the payload or compared string in bytes, excluding any C-string terminator. † |

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_ext ( int8_t exttype , uint32_t length )
```

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_make_ext`](../document.lm2#L3088):**

```lm2
document\binary\mpack\mpack_tag_make_ext(input_exttype input_length)
```

<details>
<summary>Details from the library documentation</summary>

note: This requires `MPACK_EXTENSIONS`.

</details>

**Implementation in header:** [mpack-common.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-411) · [LMX adapter: document.lm2:3080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3080)

Source: [mpack-common.h:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-406) · [LMX adapter: document.lm2:3080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3080) · [mpack-common.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-411) · [LMX adapter: document.lm2:3080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3080)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:411 (mpack: mpack_tag_make_ext)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-411) · [LMX adapter: document.lm2:3080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-3080)


<a id="method-capi_37ccd14beaa52601"></a>
## `mpack_tag_make_false`

Generates a bool tag with value false.

### Arguments

No arguments.

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_false ( void )
```

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_make_false`](../document.lm2#L6392):**

```lm2
document\binary\mpack\mpack_tag_make_false()
```

**Implementation in header:** [mpack-common.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-322) · [LMX adapter: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6381)

Source: [mpack-common.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-321) · [LMX adapter: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6381) · [mpack-common.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-322) · [LMX adapter: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6381)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:322 (mpack: mpack_tag_make_false)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-322) · [LMX adapter: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6381)


<a id="method-capi_debd1056f7a2c2dc"></a>
## `mpack_tag_make_int`

Generates a signed int tag.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `int64_t` | Scalar value encoded in the MessagePack output. † |

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_int ( int64_t value )
```

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_make_int`](../document.lm2#L2954):**

```lm2
document\binary\mpack\mpack_tag_make_int(input_value)
```

**Implementation in header:** [mpack-common.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-330) · [LMX adapter: document.lm2:2943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2943)

Source: [mpack-common.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-329) · [LMX adapter: document.lm2:2943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2943) · [mpack-common.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-330) · [LMX adapter: document.lm2:2943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2943)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:330 (mpack: mpack_tag_make_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-330) · [LMX adapter: document.lm2:2943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2943)


<a id="method-capi_fa7175142e48da1b"></a>
## `mpack_tag_make_map`

Generates a map tag.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `count` | `uint32_t` | Number of key/value pairs declared or required for this MessagePack container. † |

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_map ( uint32_t count )
```

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_make_map`](../document.lm2#L7097):**

```lm2
document\binary\mpack\mpack_tag_make_map(input_count)
```

**Implementation in header:** [mpack-common.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-382) · [LMX adapter: document.lm2:7085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7085)

Source: [mpack-common.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-381) · [LMX adapter: document.lm2:7085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7085) · [mpack-common.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-382) · [LMX adapter: document.lm2:7085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7085)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:382 (mpack: mpack_tag_make_map)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-382) · [LMX adapter: document.lm2:7085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7085)


<a id="method-capi_c9bee7f0232b73dc"></a>
## `mpack_tag_make_nil`

Generates a nil tag.

### Arguments

No arguments.

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_nil ( void )
```

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_make_nil`](../document.lm2#L6398):**

```lm2
document\binary\mpack\mpack_tag_make_nil()
```

**Implementation in header:** [mpack-common.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-299) · [LMX adapter: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6381)

Source: [mpack-common.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-298) · [LMX adapter: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6381) · [mpack-common.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-299) · [LMX adapter: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6381)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:299 (mpack: mpack_tag_make_nil)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-299) · [LMX adapter: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6381)


<a id="method-capi_0c7a5455d2d7880a"></a>
## `mpack_tag_make_raw_double`

Generates a double tag from a raw uint64_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `uint64_t` | Scalar value encoded in the MessagePack output. † |

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_double ( double value ) MPACK_INLINE mpack_tag_t mpack_tag_make_raw_double ( uint64_t value )
```

**Native result:** `mpack_tag_t mpack_tag_make_double ( double value ) mpack_tag_t`.

**Call form `mpack_tag_make_raw_double`:** result: compound C declarator needs source resolution

**Implementation in header:** [mpack-common.h:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-364) · [LMX description: archives_mpack.lmx:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=en#line-399)

Source: [mpack-common.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-363) · [LMX description: archives_mpack.lmx:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=en#line-399) · [mpack-common.h:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-364) · [LMX description: archives_mpack.lmx:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=en#line-399)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:364 (mpack: mpack_tag_make_raw_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-364) · [LMX description: archives_mpack.lmx:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=en#line-399)


<a id="method-capi_d228c55915d190b9"></a>
## `mpack_tag_make_raw_float`

Generates a float tag from a raw uint32_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `uint32_t` | Scalar value encoded in the MessagePack output. † |

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_float ( float value ) MPACK_INLINE mpack_tag_t mpack_tag_make_raw_float ( uint32_t value )
```

**Native result:** `mpack_tag_t mpack_tag_make_float ( float value ) mpack_tag_t`.

**Call form `mpack_tag_make_raw_float`:** result: compound C declarator needs source resolution

**Implementation in header:** [mpack-common.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-350) · [LMX description: archives_mpack.lmx:400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=en#line-400)

Source: [mpack-common.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-349) · [LMX description: archives_mpack.lmx:400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=en#line-400) · [mpack-common.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-350) · [LMX description: archives_mpack.lmx:400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=en#line-400)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:350 (mpack: mpack_tag_make_raw_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-350) · [LMX description: archives_mpack.lmx:400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=en#line-400)


<a id="method-capi_9e5a20e66dc63617"></a>
## `mpack_tag_make_str`

Generates a str tag.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `length` | `uint32_t` | Length of the payload or compared string in bytes, excluding any C-string terminator. † |

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_str ( uint32_t length )
```

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_make_str`](../document.lm2#L7113):**

```lm2
document\binary\mpack\mpack_tag_make_str(input_length)
```

**Implementation in header:** [mpack-common.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-390) · [LMX adapter: document.lm2:7101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7101)

Source: [mpack-common.h:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-389) · [LMX adapter: document.lm2:7101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7101) · [mpack-common.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-390) · [LMX adapter: document.lm2:7101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7101)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:390 (mpack: mpack_tag_make_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-390) · [LMX adapter: document.lm2:7101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7101)


<a id="method-capi_7dff2d38203a9da4"></a>
## `mpack_tag_make_true`

Generates a bool tag with value true.

### Arguments

No arguments.

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_true ( void )
```

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_make_true`](../document.lm2#L6404):**

```lm2
document\binary\mpack\mpack_tag_make_true()
```

**Implementation in header:** [mpack-common.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-314) · [LMX adapter: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6381)

Source: [mpack-common.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-313) · [LMX adapter: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6381) · [mpack-common.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-314) · [LMX adapter: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6381)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:314 (mpack: mpack_tag_make_true)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-314) · [LMX adapter: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6381)


<a id="method-capi_0ad0428cfda1f04f"></a>
## `mpack_tag_make_uint`

Generates an unsigned int tag.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `uint64_t` | Scalar value encoded in the MessagePack output. † |

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_uint ( uint64_t value )
```

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_make_uint`](../document.lm2#L7135):**

```lm2
document\binary\mpack\mpack_tag_make_uint(input_value)
```

**Implementation in header:** [mpack-common.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-338) · [LMX adapter: document.lm2:7129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7129)

Source: [mpack-common.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-337) · [LMX adapter: document.lm2:7129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7129) · [mpack-common.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-338) · [LMX adapter: document.lm2:7129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7129)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:338 (mpack: mpack_tag_make_uint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-338) · [LMX adapter: document.lm2:7129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7129)


<a id="method-capi_d8276d3be225a146"></a>
## `mpack_tag_map`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `count` | `int32_t` | Number of key/value pairs declared or required for this MessagePack container. † |

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_map ( int32_t count )
```

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_map`](../document.lm2#L2924):**

```lm2
document\binary\mpack\mpack_tag_map(input_count)
```

<details>
<summary>Details from the library documentation</summary>

deprecated: Renamed to mpack_tag_make_map().

</details>

**Implementation in header:** [mpack-common.h:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-811) · [LMX adapter: document.lm2:2914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2914)

Source: [mpack-common.h:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-810) · [LMX adapter: document.lm2:2914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2914) · [mpack-common.h:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-811) · [LMX adapter: document.lm2:2914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2914)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:811 (mpack: mpack_tag_map)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-811) · [LMX adapter: document.lm2:2914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2914)


<a id="method-capi_20d93423fcb376bb"></a>
## `mpack_tag_map_count`

Gets the number of key-value pairs in a map tag.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `@mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

**LMX result type:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_tag_map_count ( mpack_tag_t * tag )
```

**Native result:** `uint32_t`.

**Call shape [`mpack_tag_map_count`](../document.lm2#L6808):**

```lm2
document\binary\mpack\mpack_tag_map_count(input_tag)
```

<details>
<summary>Details from the library documentation</summary>

This asserts that the type in the tag is `mpack_type_map`. (No check is
performed if MPACK_DEBUG is not set.)

see: mpack_type_map

</details>

**Implementation in header:** [mpack-common.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-549) · [LMX adapter: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6778)

Source: [mpack-common.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-541) · [LMX adapter: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6778) · [mpack-common.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-549) · [LMX adapter: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6778)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:549 (mpack: mpack_tag_map_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-549) · [LMX adapter: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6778)


<a id="method-capi_697b1e7ee1fb1eb2"></a>
## `mpack_tag_nil`

### Arguments

No arguments.

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_nil ( void )
```

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_nil`](../document.lm2#L6409):**

```lm2
document\binary\mpack\mpack_tag_nil()
```

<details>
<summary>Details from the library documentation</summary>

deprecated: Renamed to mpack_tag_make_nil().

</details>

**Implementation in header:** [mpack-common.h:762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-762) · [LMX adapter: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6381)

Source: [mpack-common.h:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-761) · [LMX adapter: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6381) · [mpack-common.h:762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-762) · [LMX adapter: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6381)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:762 (mpack: mpack_tag_nil)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-762) · [LMX adapter: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6381)


<a id="method-capi_69d5efcc0ccbab75"></a>
## `mpack_tag_raw_double_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `@mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

```c
MPACK_INLINE double mpack_tag_double_value ( mpack_tag_t * tag ) uint64_t mpack_tag_raw_double_value ( mpack_tag_t * tag )
```

**Native result:** `double mpack_tag_double_value ( mpack_tag_t * tag ) uint64_t`.

**Call form `mpack_tag_raw_double_value`:** result: parenthesized declarator has no target

**Implementation in header:** [mpack-common.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-521) · [LMX description: archives_mpack.lmx:407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=en#line-407)

Source: [mpack-common.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-521) · [LMX description: archives_mpack.lmx:407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=en#line-407)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:521 (mpack: mpack_tag_raw_double_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-521) · [LMX description: archives_mpack.lmx:407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=en#line-407)


<a id="method-capi_035698215d372cec"></a>
## `mpack_tag_raw_float_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `@mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

```c
MPACK_INLINE float mpack_tag_float_value ( mpack_tag_t * tag ) uint32_t mpack_tag_raw_float_value ( mpack_tag_t * tag )
```

**Native result:** `float mpack_tag_float_value ( mpack_tag_t * tag ) uint32_t`.

**Call form `mpack_tag_raw_float_value`:** result: parenthesized declarator has no target

**Implementation in header:** [mpack-common.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-499) · [LMX description: archives_mpack.lmx:408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=en#line-408)

Source: [mpack-common.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-499) · [LMX description: archives_mpack.lmx:408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=en#line-408)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:499 (mpack: mpack_tag_raw_float_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-499) · [LMX description: archives_mpack.lmx:408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=en#line-408)


<a id="method-capi_28f0124a4cd12f88"></a>
## `mpack_tag_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `length` | `int32_t` | Length of the payload or compared string in bytes, excluding any C-string terminator. † |

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_str ( int32_t length )
```

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_str`](../document.lm2#L2938):**

```lm2
document\binary\mpack\mpack_tag_str(input_length)
```

<details>
<summary>Details from the library documentation</summary>

deprecated: Renamed to mpack_tag_make_str().

</details>

**Implementation in header:** [mpack-common.h:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-816) · [LMX adapter: document.lm2:2928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2928)

Source: [mpack-common.h:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-815) · [LMX adapter: document.lm2:2928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2928) · [mpack-common.h:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-816) · [LMX adapter: document.lm2:2928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2928)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:816 (mpack: mpack_tag_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-816) · [LMX adapter: document.lm2:2928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2928)


<a id="method-capi_525e780db4f15c6a"></a>
## `mpack_tag_str_length`

Gets the length in bytes of a str-type tag.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `@mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

**LMX result type:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_tag_str_length ( mpack_tag_t * tag )
```

**Native result:** `uint32_t`.

**Call shape [`mpack_tag_str_length`](../document.lm2#L6814):**

```lm2
document\binary\mpack\mpack_tag_str_length(input_tag)
```

<details>
<summary>Details from the library documentation</summary>

This asserts that the type in the tag is `mpack_type_str`. (No check is
performed if MPACK_DEBUG is not set.)

see: mpack_type_str

</details>

**Implementation in header:** [mpack-common.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-562) · [LMX adapter: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6778)

Source: [mpack-common.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-554) · [LMX adapter: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6778) · [mpack-common.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-562) · [LMX adapter: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6778)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:562 (mpack: mpack_tag_str_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-562) · [LMX adapter: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6778)


<a id="method-capi_644e65908d26219e"></a>
## `mpack_tag_true`

### Arguments

No arguments.

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_true ( void )
```

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_true`](../document.lm2#L6414):**

```lm2
document\binary\mpack\mpack_tag_true()
```

<details>
<summary>Details from the library documentation</summary>

deprecated: Renamed to mpack_tag_make_true().

</details>

**Implementation in header:** [mpack-common.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-772) · [LMX adapter: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6381)

Source: [mpack-common.h:771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-771) · [LMX adapter: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6381) · [mpack-common.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-772) · [LMX adapter: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6381)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:772 (mpack: mpack_tag_true)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-772) · [LMX adapter: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6381)


<a id="method-capi_36bb2744bc542fe2"></a>
## `mpack_tag_type`

Gets the type of a tag.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `@mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

**LMX result type:** `mpack_type_t`.

```c
MPACK_INLINE mpack_type_t mpack_tag_type ( mpack_tag_t * tag )
```

**Native result:** `mpack_type_t`.

**Call shape [`mpack_tag_type`](../document.lm2#L6764):**

```lm2
document\binary\mpack\mpack_tag_type(input_tag)
```

**Implementation in header:** [mpack-common.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-432) · [LMX adapter: document.lm2:6758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6758)

Source: [mpack-common.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-429) · [LMX adapter: document.lm2:6758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6758) · [mpack-common.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-432) · [LMX adapter: document.lm2:6758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6758)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:432 (mpack: mpack_tag_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-432) · [LMX adapter: document.lm2:6758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6758)


<a id="method-capi_0e5fb588f15ceb00"></a>
## `mpack_tag_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `uint64_t` | Scalar value stored in the new MessagePack tag. † |

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_uint ( uint64_t value )
```

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_uint`](../document.lm2#L7140):**

```lm2
document\binary\mpack\mpack_tag_uint(input_value)
```

<details>
<summary>Details from the library documentation</summary>

deprecated: Renamed to mpack_tag_make_uint().

</details>

**Implementation in header:** [mpack-common.h:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-787) · [LMX adapter: document.lm2:7129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7129)

Source: [mpack-common.h:786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-786) · [LMX adapter: document.lm2:7129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7129) · [mpack-common.h:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-787) · [LMX adapter: document.lm2:7129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7129)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:787 (mpack: mpack_tag_uint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-787) · [LMX adapter: document.lm2:7129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-7129)


<a id="method-capi_7f439a9d3cd40603"></a>
## `mpack_tag_uint_value`

Gets the unsigned integer value of a uint-type tag.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `@mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

**LMX result type:** `uint64_t`.

```c
MPACK_INLINE uint64_t mpack_tag_uint_value ( mpack_tag_t * tag )
```

**Native result:** `uint64_t`.

**Call shape [`mpack_tag_uint_value`](../document.lm2#L6824):**

```lm2
document\binary\mpack\mpack_tag_uint_value(input_tag)
```

<details>
<summary>Details from the library documentation</summary>

This asserts that the type in the tag is `mpack_type_uint`. (No check is
performed if MPACK_DEBUG is not set.)

warning: This does not convert between signed and unsigned tags! A positive
integer may be stored in a tag as either `mpack_type_int` or @ref
mpack_type_uint. You must check the type first; this can only be used if the
type is `mpack_type_uint`.

see: mpack_type_uint

</details>

**Implementation in header:** [mpack-common.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-479) · [LMX adapter: document.lm2:6818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6818)

Source: [mpack-common.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-466) · [LMX adapter: document.lm2:6818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6818) · [mpack-common.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-479) · [LMX adapter: document.lm2:6818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6818)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:479 (mpack: mpack_tag_uint_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-479) · [LMX adapter: document.lm2:6818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6818)


<a id="method-capi_d0cb2a3da6325197"></a>
## `mpack_track_bytes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `track` | `@mpack_track_t` | State tracking nested MessagePack containers and their remaining contents. † |
| `read` | `native_bool` | True selects reader-side validation; false selects writer-side validation. † |
| `count` | `size_t` | Number of payload bytes consumed or produced within the currently open value. † |

**LMX result type:** `mpack_error_t`.

```c
mpack_error_t mpack_track_bytes ( mpack_track_t * track , bool read , size_t count )
```

**Native result:** `mpack_error_t`.

**Call shape [`mpack_track_bytes`](../document.lm2#L4927):**

```lm2
document\binary\mpack\mpack_track_bytes(input_track input_read input_count)
```

**C implementation:** [mpack-common.c:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-528)

Source: [mpack-common.h:1146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1146) · [LMX adapter: document.lm2:4918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4918)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:1146 (mpack: mpack_track_bytes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1146) · [LMX adapter: document.lm2:4918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4918)


<a id="method-capi_ef1a84815bd8789d"></a>
## `mpack_track_check_empty`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `track` | `@mpack_track_t` | State tracking nested MessagePack containers and their remaining contents. † |

**LMX result type:** `mpack_error_t`.

```c
mpack_error_t mpack_track_check_empty ( mpack_track_t * track )
```

**Native result:** `mpack_error_t`.

**Call shape [`mpack_track_check_empty`](../document.lm2#L6834):**

```lm2
document\binary\mpack\mpack_track_check_empty(input_track)
```

**C implementation:** [mpack-common.c:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-581)

Source: [mpack-common.h:1148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1148) · [LMX adapter: document.lm2:6829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6829)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:1148 (mpack: mpack_track_check_empty)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1148) · [LMX adapter: document.lm2:6829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6829)


<a id="method-capi_b59c1ad5c7ee956e"></a>
## `mpack_track_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `track` | `@mpack_track_t` | State tracking nested MessagePack containers and their remaining contents. † |
| `cancel` | `native_bool` | Skip the unfinished-container check when destroying tracking after cancellation or an earlier error. † |

**LMX result type:** `mpack_error_t`.

```c
mpack_error_t mpack_track_destroy ( mpack_track_t * track , bool cancel )
```

**Native result:** `mpack_error_t`.

**Call shape [`mpack_track_destroy`](../document.lm2#L4896):**

```lm2
document\binary\mpack\mpack_track_destroy(input_track input_cancel)
```

**C implementation:** [mpack-common.c:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-589)

Source: [mpack-common.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1149) · [LMX adapter: document.lm2:4888](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4888)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:1149 (mpack: mpack_track_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1149) · [LMX adapter: document.lm2:4888](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4888)


<a id="method-capi_6cbd3aa6c8fd97ca"></a>
## `mpack_track_element`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `track` | `@mpack_track_t` | State tracking nested MessagePack containers and their remaining contents. † |
| `read` | `native_bool` | True selects reader-side validation; false selects writer-side validation. † |

**LMX result type:** `mpack_error_t`.

```c
mpack_error_t mpack_track_element ( mpack_track_t * track , bool read )
```

**Native result:** `mpack_error_t`.

**Call shape [`mpack_track_element`](../document.lm2#L4907):**

```lm2
document\binary\mpack\mpack_track_element(input_track input_read)
```

**C implementation:** [mpack-common.c:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-508)

Source: [mpack-common.h:1144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1144) · [LMX adapter: document.lm2:4900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4900)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:1144 (mpack: mpack_track_element)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1144) · [LMX adapter: document.lm2:4900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4900)


<a id="method-capi_366c92f569ac4c7e"></a>
## `mpack_track_grow`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `track` | `@mpack_track_t` | State tracking nested MessagePack containers and their remaining contents. † |

**LMX result type:** `mpack_error_t`.

```c
mpack_error_t mpack_track_grow ( mpack_track_t * track )
```

**Native result:** `mpack_error_t`.

**Call shape [`mpack_track_grow`](../document.lm2#L6839):**

```lm2
document\binary\mpack\mpack_track_grow(input_track)
```

**C implementation:** [mpack-common.c:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-376)

Source: [mpack-common.h:1139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1139) · [LMX adapter: document.lm2:6829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6829)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:1139 (mpack: mpack_track_grow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1139) · [LMX adapter: document.lm2:6829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6829)


<a id="method-capi_08a69a416692ac63"></a>
## `mpack_track_init`

seems like a reasonable number. we grow by doubling, and it only needs to be as long as the maximum depth of the message.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `track` | `@mpack_track_t` | State tracking nested MessagePack containers and their remaining contents. † |

**LMX result type:** `mpack_error_t`.

```c
mpack_error_t mpack_track_init ( mpack_track_t * track )
```

**Native result:** `mpack_error_t`.

**Call shape [`mpack_track_init`](../document.lm2#L6846):**

```lm2
document\binary\mpack\mpack_track_init(input_track)
```

**C implementation:** [mpack-common.c:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-367)

Source: [mpack-common.c:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-362) · [mpack-common.h:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1138) · [LMX adapter: document.lm2:6829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6829)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:1138 (mpack: mpack_track_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1138) · [LMX adapter: document.lm2:6829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6829)


<a id="method-capi_85e623e5fbcb75d3"></a>
## `mpack_track_peek_element`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `track` | `@mpack_track_t` | State tracking nested MessagePack containers and their remaining contents. † |
| `read` | `native_bool` | True selects reader-side validation; false selects writer-side validation. † |

**LMX result type:** `mpack_error_t`.

```c
mpack_error_t mpack_track_peek_element ( mpack_track_t * track , bool read )
```

**Native result:** `mpack_error_t`.

**Call shape [`mpack_track_peek_element`](../document.lm2#L4913):**

```lm2
document\binary\mpack\mpack_track_peek_element(input_track input_read)
```

**C implementation:** [mpack-common.c:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-483)

Source: [mpack-common.h:1145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1145) · [LMX adapter: document.lm2:4900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4900)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:1145 (mpack: mpack_track_peek_element)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1145) · [LMX adapter: document.lm2:4900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4900)


<a id="method-capi_459b045256e82eab"></a>
## `mpack_track_pop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `track` | `@mpack_track_t` | State tracking nested MessagePack containers and their remaining contents. † |
| `type` | `mpack_type_t` | MessagePack container or payload type whose open/close state is tracked. † |

**LMX result type:** `mpack_error_t`.

```c
mpack_error_t mpack_track_pop ( mpack_track_t * track , mpack_type_t type )
```

**Native result:** `mpack_error_t`.

**Call shape [`mpack_track_pop`](../document.lm2#L4856):**

```lm2
document\binary\mpack\mpack_track_pop(input_track input_type)
```

**C implementation:** [mpack-common.c:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-475)

Source: [mpack-common.h:1142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1142) · [LMX adapter: document.lm2:4849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4849)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:1142 (mpack: mpack_track_pop)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1142) · [LMX adapter: document.lm2:4849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4849)


<a id="method-capi_6bccdaa52911a72f"></a>
## `mpack_track_pop_builder`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `track` | `@mpack_track_t` | State tracking nested MessagePack containers and their remaining contents. † |
| `type` | `mpack_type_t` | MessagePack container or payload type whose open/close state is tracked. † |

**LMX result type:** `mpack_error_t`.

```c
mpack_error_t mpack_track_pop_builder ( mpack_track_t * track , mpack_type_t type )
```

**Native result:** `mpack_error_t`.

**Call shape [`mpack_track_pop_builder`](../document.lm2#L4862):**

```lm2
document\binary\mpack\mpack_track_pop_builder(input_track input_type)
```

**C implementation:** [mpack-common.c:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-479)

Source: [mpack-common.h:1143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1143) · [LMX adapter: document.lm2:4849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4849)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:1143 (mpack: mpack_track_pop_builder)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1143) · [LMX adapter: document.lm2:4849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4849)


<a id="method-capi_d6ad49a0c43b82f4"></a>
## `mpack_track_push`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `track` | `@mpack_track_t` | State tracking nested MessagePack containers and their remaining contents. † |
| `type` | `mpack_type_t` | MessagePack container or payload type whose open/close state is tracked. † |
| `count` | `uint32_t` | Declared number of array elements, map pairs, or payload bytes, according to type. † |

**LMX result type:** `mpack_error_t`.

```c
mpack_error_t mpack_track_push ( mpack_track_t * track , mpack_type_t type , uint32_t count )
```

**Native result:** `mpack_error_t`.

**Call shape [`mpack_track_push`](../document.lm2#L4883):**

```lm2
document\binary\mpack\mpack_track_push(input_track input_type input_count)
```

**C implementation:** [mpack-common.c:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-392)

Source: [mpack-common.h:1140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1140) · [LMX adapter: document.lm2:4874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4874)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:1140 (mpack: mpack_track_push)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1140) · [LMX adapter: document.lm2:4874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4874)


<a id="method-capi_d5d14000b42250bf"></a>
## `mpack_track_push_builder`

TODO dedupe this

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `track` | `@mpack_track_t` | State tracking nested MessagePack containers and their remaining contents. † |
| `type` | `mpack_type_t` | MessagePack container or payload type whose open/close state is tracked. † |

**LMX result type:** `mpack_error_t`.

```c
mpack_error_t mpack_track_push_builder ( mpack_track_t * track , mpack_type_t type )
```

**Native result:** `mpack_error_t`.

**Call shape [`mpack_track_push_builder`](../document.lm2#L4869):**

```lm2
document\binary\mpack\mpack_track_push_builder(input_track input_type)
```

**C implementation:** [mpack-common.c:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-413)

Source: [mpack-common.c:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-412) · [mpack-common.h:1141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1141) · [LMX adapter: document.lm2:4849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4849)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:1141 (mpack: mpack_track_push_builder)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1141) · [LMX adapter: document.lm2:4849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4849)


<a id="method-capi_dae94e1509d9dc7f"></a>
## `mpack_track_str_bytes_all`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `track` | `@mpack_track_t` | State tracking nested MessagePack containers and their remaining contents. † |
| `read` | `native_bool` | True selects reader-side validation; false selects writer-side validation. † |
| `count` | `size_t` | Number of payload bytes consumed or produced within the currently open value. † |

**LMX result type:** `mpack_error_t`.

```c
mpack_error_t mpack_track_str_bytes_all ( mpack_track_t * track , bool read , size_t count )
```

**Native result:** `mpack_error_t`.

**Call shape [`mpack_track_str_bytes_all`](../document.lm2#L4934):**

```lm2
document\binary\mpack\mpack_track_str_bytes_all(input_track input_read input_count)
```

**C implementation:** [mpack-common.c:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-561)

Source: [mpack-common.h:1147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1147) · [LMX adapter: document.lm2:4918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4918)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:1147 (mpack: mpack_track_str_bytes_all)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1147) · [LMX adapter: document.lm2:4918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4918)


<a id="method-capi_ea234ce4878c7653"></a>
## `mpack_tree_context`

Returns the custom context for tree callbacks.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | Parsed MessagePack tree containing the message and its nodes. † |

**LMX result type:** `@`.

```c
MPACK_INLINE void * mpack_tree_context ( mpack_tree_t * tree )
```

**Native result:** `void *`.

**Call shape [`mpack_tree_context`](../document.lm2#L6903):**

```lm2
document\binary\mpack\mpack_tree_context(input_tree)
```

<details>
<summary>Details from the library documentation</summary>

see: mpack_tree_set_context
see: mpack_tree_init_stream

</details>

**Implementation in header:** [mpack-node.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-549) · [LMX adapter: document.lm2:6897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6897)

Source: [mpack-node.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-543) · [LMX adapter: document.lm2:6897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6897) · [mpack-node.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-549) · [LMX adapter: document.lm2:6897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6897)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:549 (mpack: mpack_tree_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-549) · [LMX adapter: document.lm2:6897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6897)


<a id="method-capi_d82bd3f9b9389285"></a>
## `mpack_tree_destroy`

Destroys the tree.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | Parsed MessagePack tree containing the message and its nodes. † |

**LMX result type:** `mpack_error_t`.

```c
mpack_error_t mpack_tree_destroy ( mpack_tree_t * tree )
```

**Native result:** `mpack_error_t`.

**Call shape [`mpack_tree_destroy`](../document.lm2#L6857):**

```lm2
document\binary\mpack\mpack_tree_destroy(input_tree)
```

**C implementation:** [mpack-node.c:1218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1218)

Source: [mpack-node.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-526) · [LMX adapter: document.lm2:6851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6851) · [mpack-node.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-529) · [LMX adapter: document.lm2:6851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6851)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:529 (mpack: mpack_tree_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-529) · [LMX adapter: document.lm2:6851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6851)


<a id="method-capi_4ff9db1471756334"></a>
## `mpack_tree_error`

Returns the error state of the tree.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | Parsed MessagePack tree containing the message and its nodes. † |

**LMX result type:** `mpack_error_t`.

```c
MPACK_INLINE mpack_error_t mpack_tree_error ( mpack_tree_t * tree )
```

**Native result:** `mpack_error_t`.

**Call shape [`mpack_tree_error`](../document.lm2#L6863):**

```lm2
document\binary\mpack\mpack_tree_error(input_tree)
```

**Implementation in header:** [mpack-node.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-508) · [LMX adapter: document.lm2:6851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6851)

Source: [mpack-node.h:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-505) · [LMX adapter: document.lm2:6851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6851) · [mpack-node.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-508) · [LMX adapter: document.lm2:6851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6851)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:508 (mpack: mpack_tree_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-508) · [LMX adapter: document.lm2:6851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6851)


<a id="method-capi_8e68a095e8fb8e30"></a>
## `mpack_tree_flag_error`

Places the tree in the given error state, calling the error callback if one is set.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | Parsed MessagePack tree containing the message and its nodes. † |
| `error` | `mpack_error_t` | MPack error code to describe or record in the object's error state. † |

```c
void mpack_tree_flag_error ( mpack_tree_t * tree , mpack_error_t error )
```

**Native result:** `void`.

**Call shape [`mpack_tree_flag_error`](../document.lm2#L5008):**

```lm2
document\binary\mpack\mpack_tree_flag_error(input_tree input_error)
```

<details>
<summary>Details from the library documentation</summary>

This allows you to externally flag errors, for example if you are validating
data as you read it.

If the tree is already in an error state, this call is ignored and no
error callback is called.

</details>

**C implementation:** [mpack-node.c:1233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1233)

Source: [mpack-node.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-583) · [LMX adapter: document.lm2:5001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5001) · [mpack-node.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-593) · [LMX adapter: document.lm2:5001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5001)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:593 (mpack: mpack_tree_flag_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-593) · [LMX adapter: document.lm2:5001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5001)


<a id="method-capi_b5f4785bd744c09f"></a>
## `mpack_tree_init`

Deprecated.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | Parsed MessagePack tree containing the message and its nodes. † |
| `data` | `const: @char` | Encoded MessagePack bytes from which the tree will be parsed. † |
| `length` | `size_t` | Byte length of the encoded tree input. † |

```c
MPACK_INLINE void mpack_tree_init ( mpack_tree_t * tree , const char * data , size_t length )
```

**Native result:** `void`.

**Call shape [`mpack_tree_init`](../document.lm2#L4948):**

```lm2
document\binary\mpack\mpack_tree_init(input_tree input_data input_length)
```

<details>
<summary>Details from the library documentation</summary>

deprecated: Renamed to mpack_tree_init_data().

</details>

**Implementation in header:** [mpack-node.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-325) · [LMX adapter: document.lm2:4939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4939)

Source: [mpack-node.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-320) · [LMX adapter: document.lm2:4939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4939) · [mpack-node.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-325) · [LMX adapter: document.lm2:4939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4939)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:325 (mpack: mpack_tree_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-325) · [LMX adapter: document.lm2:4939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4939)


<a id="method-capi_b9db04ab02eec767"></a>
## `mpack_tree_init_data`

Initializes a tree parser with the given data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | Parsed MessagePack tree containing the message and its nodes. † |
| `data` | `const: @char` | Encoded MessagePack bytes from which the tree will be parsed. † |
| `length` | `size_t` | Byte length of the encoded tree input. † |

```c
void mpack_tree_init_data ( mpack_tree_t * tree , const char * data , size_t length )
```

**Native result:** `void`.

**Call shape [`mpack_tree_init_data`](../document.lm2#L4956):**

```lm2
document\binary\mpack\mpack_tree_init_data(input_tree input_data input_length)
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

**C implementation:** [mpack-node.c:1019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1019)

Source: [mpack-node.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-306) · [LMX adapter: document.lm2:4939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4939) · [mpack-node.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-318) · [LMX adapter: document.lm2:4939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4939)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:318 (mpack: mpack_tree_init_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-318) · [LMX adapter: document.lm2:4939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4939)


<a id="method-capi_ed9fb60c06aea73e"></a>
## `mpack_tree_init_error`

Initializes an MPack tree directly into an error state. Use this if you are writing a wrapper to another <tt>mpack_tree_init*()</tt> function which can fail its setup.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | Parsed MessagePack tree containing the message and its nodes. † |
| `error` | `mpack_error_t` | MPack error code to describe or record in the object's error state. † |

```c
void mpack_tree_init_error ( mpack_tree_t * tree , mpack_error_t error )
```

**Native result:** `void`.

**Call shape [`mpack_tree_init_error`](../document.lm2#L5016):**

```lm2
document\binary\mpack\mpack_tree_init_error(input_tree input_error)
```

**C implementation:** [mpack-node.c:1063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1063)

Source: [mpack-node.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-374) · [LMX adapter: document.lm2:5001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5001) · [mpack-node.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-379) · [LMX adapter: document.lm2:5001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5001)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:379 (mpack: mpack_tree_init_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-379) · [LMX adapter: document.lm2:5001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5001)


<a id="method-capi_89b5ec8723c3ebc8"></a>
## `mpack_tree_init_file`

Deprecated.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | The tree to initialize |
| `filename` | `const: @char` | The filename passed to fopen() to read the file |
| `max_bytes` | `size_t` | The maximum size of file to load, or 0 for unlimited size. |

```c
MPACK_INLINE void mpack_tree_init_file ( mpack_tree_t * tree , const char * filename , size_t max_bytes )
```

**Native result:** `void`.

**Call shape [`mpack_tree_init_file`](../document.lm2#L4969):**

```lm2
document\binary\mpack\mpack_tree_init_file(input_tree input_filename input_max_bytes)
```

<details>
<summary>Details from the library documentation</summary>

deprecated: Renamed to mpack_tree_init_filename().

</details>

**Implementation in header:** [mpack-node.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-400) · [LMX adapter: document.lm2:4960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4960)

Source: [mpack-node.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-395) · [LMX adapter: document.lm2:4960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4960) · [mpack-node.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-400) · [LMX adapter: document.lm2:4960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4960) · [mpack-node.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-400) · [LMX adapter: document.lm2:4960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4960) · [mpack-node.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-382) · [LMX adapter: document.lm2:4960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4960)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:400 (mpack: mpack_tree_init_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-400) · [LMX adapter: document.lm2:4960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4960)


<a id="method-capi_e000073b4aad11ac"></a>
## `mpack_tree_init_filename`

Initializes a tree to parse the given file. The tree must be destroyed with mpack_tree_destroy(), even if parsing fails.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | The tree to initialize |
| `filename` | `const: @char` | The filename passed to fopen() to read the file |
| `max_bytes` | `size_t` | The maximum size of file to load, or 0 for unlimited size. |

```c
void mpack_tree_init_filename ( mpack_tree_t * tree , const char * filename , size_t max_bytes )
```

**Native result:** `void`.

**Call shape [`mpack_tree_init_filename`](../document.lm2#L4978):**

```lm2
document\binary\mpack\mpack_tree_init_filename(input_tree input_filename input_max_bytes)
```

<details>
<summary>Details from the library documentation</summary>

The file is opened, loaded fully into memory, and closed before this call
returns.

</details>

**C implementation:** [mpack-node.c:1203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1203)

Source: [mpack-node.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-382) · [LMX adapter: document.lm2:4960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4960) · [mpack-node.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-393) · [LMX adapter: document.lm2:4960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4960)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:393 (mpack: mpack_tree_init_filename)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-393) · [LMX adapter: document.lm2:4960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4960)


<a id="method-capi_93e2e3aadc3dcf0d"></a>
## `mpack_tree_init_pool`

Initializes a tree parser with the given data, using the given node data pool to store the results.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | Parsed MessagePack tree containing the message and its nodes. † |
| `data` | `const: @char` | Encoded MessagePack bytes from which the tree will be parsed. † |
| `length` | `size_t` | Byte length of the encoded tree input. † |
| `node_pool` | `@mpack_node_data_t` | Caller-supplied array of node-data records used to store the parsed tree. † |
| `node_pool_count` | `size_t` | Number of entries in `node_pool`. † |

```c
void mpack_tree_init_pool ( mpack_tree_t * tree , const char * data , size_t length , mpack_node_data_t * node_pool , size_t node_pool_count )
```

**Native result:** `void`.

**Call shape [`mpack_tree_init_pool`](../document.lm2#L4996):**

```lm2
document\binary\mpack\mpack_tree_init_pool(input_tree input_data input_length input_node_pool input_node_pool_count)
```

<details>
<summary>Details from the library documentation</summary>

Configure the tree if desired, then call mpack_tree_parse() to parse it.

If the data does not fit in the pool, `mpack_error_too_big` will be flagged
on the tree.

The tree must be destroyed with mpack_tree_destroy(), even if parsing fails.

</details>

**C implementation:** [mpack-node.c:1039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1039)

Source: [mpack-node.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-360) · [LMX adapter: document.lm2:4983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4983) · [mpack-node.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-371) · [LMX adapter: document.lm2:4983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4983)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:371 (mpack: mpack_tree_init_pool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-371) · [LMX adapter: document.lm2:4983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-4983)


<a id="method-capi_4e18b47ce8fa9e08"></a>
## `mpack_tree_init_stdfile`

Initializes a tree to parse the given libc FILE. This can be used to read from stdin, or from a file opened separately.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | The tree to initialize. |
| `stdfile` | `@FILE` | The FILE. |
| `max_bytes` | `size_t` | The maximum size of file to load, or 0 for unlimited size. |
| `close_when_done` | `native_bool` | If true, fclose() will be called on the FILE when it is no longer needed. If false, the file will not be closed when reading is done. |

```c
void mpack_tree_init_stdfile ( mpack_tree_t * tree , FILE * stdfile , size_t max_bytes , bool close_when_done )
```

**Native result:** `void`.

**Call shape [`mpack_tree_init_stdfile`](../document.lm2#L5088):**

```lm2
document\binary\mpack\mpack_tree_init_stdfile(input_tree input_stdfile input_max_bytes input_close_when_done)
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

**C implementation:** [mpack-node.c:1193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1193)

Source: [mpack-node.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-404) · [LMX adapter: document.lm2:5075](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5075) · [mpack-node.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-424) · [LMX adapter: document.lm2:5075](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5075)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:424 (mpack: mpack_tree_init_stdfile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-424) · [LMX adapter: document.lm2:5075](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5075)


<a id="method-capi_2428ea94225aa229"></a>
## `mpack_tree_init_stream`

Initializes a tree parser from an unbounded stream, or a stream of unknown length.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | The tree parser |
| `read_fn` | `mpack_tree_read_t` | The read function |
| `context` | `@` | The context for the read function |
| `max_message_size` | `size_t` | The maximum size of a message in bytes |
| `max_message_nodes` | `size_t` | The maximum number of nodes per message. See |

```c
void mpack_tree_init_stream ( mpack_tree_t * tree , mpack_tree_read_t read_fn , void * context , size_t max_message_size , size_t max_message_nodes )
```

**Native result:** `void`.

**Call shape [`mpack_tree_init_stream`](../document.lm2#L5046):**

```lm2
document\binary\mpack\mpack_tree_init_stream(input_tree input_read_fn input_context input_max_message_size input_max_message_nodes)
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

**C implementation:** [mpack-node.c:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1072)

Source: [mpack-node.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-329) · [LMX adapter: document.lm2:5033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5033) · [mpack-node.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-356) · [LMX adapter: document.lm2:5033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5033)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:356 (mpack: mpack_tree_init_stream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-356) · [LMX adapter: document.lm2:5033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5033)


<a id="method-capi_40a8a008a7b13620"></a>
## `mpack_tree_missing_node`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | Parsed MessagePack tree containing the message and its nodes. † |

**LMX result type:** `mpack_node_t`.

```c
MPACK_INLINE mpack_node_t mpack_tree_missing_node ( mpack_tree_t * tree )
```

**Native result:** `mpack_node_t`.

**Call shape [`mpack_tree_missing_node`](../document.lm2#L6872):**

```lm2
document\binary\mpack\mpack_tree_missing_node(input_tree)
```

**Implementation in header:** [mpack-node.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-292) · [LMX adapter: document.lm2:6867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6867)

Source: [mpack-node.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-292) · [LMX adapter: document.lm2:6867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6867)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:292 (mpack: mpack_tree_missing_node)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-292) · [LMX adapter: document.lm2:6867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6867)


<a id="method-capi_101e00d5a988acb0"></a>
## `mpack_tree_nil_node`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | Parsed MessagePack tree containing the message and its nodes. † |

**LMX result type:** `mpack_node_t`.

```c
MPACK_INLINE mpack_node_t mpack_tree_nil_node ( mpack_tree_t * tree )
```

**Native result:** `mpack_node_t`.

**Call shape [`mpack_tree_nil_node`](../document.lm2#L6877):**

```lm2
document\binary\mpack\mpack_tree_nil_node(input_tree)
```

**Implementation in header:** [mpack-node.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-288) · [LMX adapter: document.lm2:6867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6867)

Source: [mpack-node.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-288) · [LMX adapter: document.lm2:6867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6867)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:288 (mpack: mpack_tree_nil_node)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-288) · [LMX adapter: document.lm2:6867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6867)


<a id="method-capi_eef4ec5a7dc3f07d"></a>
## `mpack_tree_parse`

Parses a MessagePack message into a tree of immutable nodes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | Parsed MessagePack tree containing the message and its nodes. † |

```c
void mpack_tree_parse ( mpack_tree_t * tree )
```

**Native result:** `void`.

**Call shape [`mpack_tree_parse`](../document.lm2#L6922):**

```lm2
document\binary\mpack\mpack_tree_parse(input_tree)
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

**C implementation:** [mpack-node.c:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-939)

Source: [mpack-node.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-453) · [LMX adapter: document.lm2:6917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6917) · [mpack-node.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-470) · [LMX adapter: document.lm2:6917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6917)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:470 (mpack: mpack_tree_parse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-470) · [LMX adapter: document.lm2:6917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6917)


<a id="method-capi_f8e99d1f938a5226"></a>
## `mpack_tree_root`

Returns the root node of the tree, if the tree is not in an error state. Returns a nil node otherwise.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | Parsed MessagePack tree containing the message and its nodes. † |

**LMX result type:** `mpack_node_t`.

```c
mpack_node_t mpack_tree_root ( mpack_tree_t * tree )
```

**Native result:** `mpack_node_t`.

**Call shape [`mpack_tree_root`](../document.lm2#L6883):**

```lm2
document\binary\mpack\mpack_tree_root(input_tree)
```

<details>
<summary>Details from the library documentation</summary>

mpack_tree_parse() was never called, the tree will assert.

Tree functions

warning: You must call mpack_tree_parse() before calling this. If

</details>

**C implementation:** [mpack-node.c:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-993)

Source: [mpack-node.c:989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-989) · [mpack-node.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-496) · [LMX adapter: document.lm2:6867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6867) · [mpack-node.h:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-503) · [LMX adapter: document.lm2:6867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6867)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:503 (mpack: mpack_tree_root)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-503) · [LMX adapter: document.lm2:6867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6867)


<a id="method-capi_c805ded352b63f2f"></a>
## `mpack_tree_set_context`

Sets the custom pointer to pass to the tree callbacks, such as teardown.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | The MPack tree. |
| `context` | `@` | User data to pass to the tree callbacks. |

```c
MPACK_INLINE void mpack_tree_set_context ( mpack_tree_t * tree , void * context )
```

**Native result:** `void`.

**Call shape [`mpack_tree_set_context`](../document.lm2#L5070):**

```lm2
document\binary\mpack\mpack_tree_set_context(input_tree input_context)
```

<details>
<summary>Details from the library documentation</summary>

see: mpack_reader_context()

</details>

**Implementation in header:** [mpack-node.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-539) · [LMX adapter: document.lm2:5063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5063)

Source: [mpack-node.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-531) · [LMX adapter: document.lm2:5063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5063) · [mpack-node.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-539) · [LMX adapter: document.lm2:5063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5063)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:539 (mpack: mpack_tree_set_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-539) · [LMX adapter: document.lm2:5063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5063)


<a id="method-capi_7c545f350576b7e9"></a>
## `mpack_tree_set_error_handler`

Sets the error function to call when an error is flagged on the tree.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | The MPack tree. |
| `error_fn` | `mpack_tree_error_t` | The function to call when an error is flagged on the tree. |

```c
MPACK_INLINE void mpack_tree_set_error_handler ( mpack_tree_t * tree , mpack_tree_error_t error_fn )
```

**Native result:** `void`.

**Call shape [`mpack_tree_set_error_handler`](../document.lm2#L5028):**

```lm2
document\binary\mpack\mpack_tree_set_error_handler(input_tree input_error_fn)
```

<details>
<summary>Details from the library documentation</summary>

This should normally be used with mpack_tree_set_context() to register
a custom pointer to pass to the error function.

See the definition of mpack_tree_error_t for more information about
what you can do from an error callback.

see: mpack_tree_error_t

</details>

**Implementation in header:** [mpack-node.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-566) · [LMX adapter: document.lm2:5021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5021)

Source: [mpack-node.h:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-553) · [LMX adapter: document.lm2:5021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5021) · [mpack-node.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-566) · [LMX adapter: document.lm2:5021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5021)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:566 (mpack: mpack_tree_set_error_handler)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-566) · [LMX adapter: document.lm2:5021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5021)


<a id="method-capi_cffb990a5e1d2993"></a>
## `mpack_tree_set_limits`

Sets the maximum byte size and maximum number of nodes allowed per message.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | The tree parser |
| `max_message_size` | `size_t` | The maximum size of a message in bytes |
| `max_message_nodes` | `size_t` | The maximum number of nodes per message. See |

```c
void mpack_tree_set_limits ( mpack_tree_t * tree , size_t max_message_size , size_t max_message_nodes )
```

**Native result:** `void`.

**Call shape [`mpack_tree_set_limits`](../document.lm2#L5116):**

```lm2
document\binary\mpack\mpack_tree_set_limits(input_tree input_max_message_size input_max_message_nodes)
```

<details>
<summary>Details from the library documentation</summary>

The default is SIZE_MAX (no limit) unless `mpack_tree_init_stream`() is
called (where maximums are required.)

If a pool of nodes is used, the node limit is the lesser of this limit and
the pool size.

mpack_node_data_t for the size of nodes.

</details>

**C implementation:** [mpack-node.c:1089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1089)

Source: [mpack-node.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-436) · [LMX adapter: document.lm2:5107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5107) · [mpack-node.h:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-450) · [LMX adapter: document.lm2:5107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5107)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:450 (mpack: mpack_tree_set_limits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-450) · [LMX adapter: document.lm2:5107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5107)


<a id="method-capi_c2bc267336e27c1a"></a>
## `mpack_tree_set_teardown`

Sets the teardown function to call when the tree is destroyed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | The MPack tree. |
| `teardown` | `mpack_tree_teardown_t` | The function to call when the tree is destroyed. |

```c
MPACK_INLINE void mpack_tree_set_teardown ( mpack_tree_t * tree , mpack_tree_teardown_t teardown )
```

**Native result:** `void`.

**Call shape [`mpack_tree_set_teardown`](../document.lm2#L5058):**

```lm2
document\binary\mpack\mpack_tree_set_teardown(input_tree input_teardown)
```

<details>
<summary>Details from the library documentation</summary>

This should normally be used with mpack_tree_set_context() to register
a custom pointer to pass to the teardown function.

</details>

**Implementation in header:** [mpack-node.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-579) · [LMX adapter: document.lm2:5051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5051)

Source: [mpack-node.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-570) · [LMX adapter: document.lm2:5051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5051) · [mpack-node.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-579) · [LMX adapter: document.lm2:5051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5051)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:579 (mpack: mpack_tree_set_teardown)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-579) · [LMX adapter: document.lm2:5051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5051)


<a id="method-capi_a5ac14d4475c244a"></a>
## `mpack_tree_size`

Returns the size in bytes of the current parsed message.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | Parsed MessagePack tree containing the message and its nodes. † |

**LMX result type:** `size_t`.

```c
MPACK_INLINE size_t mpack_tree_size ( mpack_tree_t * tree )
```

**Native result:** `size_t`.

**Call shape [`mpack_tree_size`](../document.lm2#L6913):**

```lm2
document\binary\mpack\mpack_tree_size(input_tree)
```

<a id="worked-capi_a5ac14d4475c244a"></a>
**LMX example · `mpack_tree_size`**

Compare the result of `mpack_tree_size` with a threshold of 16, including the boundary.

```lm2
size_t: measured := document\binary\mpack\mpack_tree_size(tree)
int: atLeast16 := measured >= 16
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

**Implementation in header:** [mpack-node.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-522) · [LMX adapter: document.lm2:6907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6907)

Source: [mpack-node.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-512) · [LMX adapter: document.lm2:6907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6907) · [mpack-node.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-522) · [LMX adapter: document.lm2:6907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6907)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:522 (mpack: mpack_tree_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-522) · [LMX adapter: document.lm2:6907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6907)


<a id="method-capi_b06c3d134583060c"></a>
## `mpack_tree_try_parse`

Attempts to parse a MessagePack message from a non-blocking stream into a tree of immutable nodes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | Parsed MessagePack tree containing the message and its nodes. † |

**LMX result type:** `native_bool`.

```c
bool mpack_tree_try_parse ( mpack_tree_t * tree )
```

**Native result:** `bool`.

**Call shape [`mpack_tree_try_parse`](../document.lm2#L6893):**

```lm2
document\binary\mpack\mpack_tree_try_parse(input_tree)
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

**C implementation:** [mpack-node.c:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-970)

Source: [mpack-node.h:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-472) · [LMX adapter: document.lm2:6887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6887) · [mpack-node.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-494) · [LMX adapter: document.lm2:6887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6887)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-node.h:494 (mpack: mpack_tree_try_parse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-494) · [LMX adapter: document.lm2:6887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6887)


<a id="method-capi_fc0210441f572c98"></a>
## `mpack_type_to_string`

Converts an MPack type to a string. This function returns an empty string when MPACK_DEBUG is not set.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `mpack_type_t` | MessagePack value category whose readable name is requested. † |

**LMX result type:** `const: @char`.

```c
const char * mpack_type_to_string ( mpack_type_t type )
```

**Native result:** `const char *`.

**Call shape [`mpack_type_to_string`](../document.lm2#L6311):**

```lm2
document\binary\mpack\mpack_type_to_string(input_type)
```

**C implementation:** [mpack-common.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-52)

Source: [mpack-common.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-210) · [LMX adapter: document.lm2:6305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6305) · [mpack-common.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-214) · [LMX adapter: document.lm2:6305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6305)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:214 (mpack: mpack_type_to_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-214) · [LMX adapter: document.lm2:6305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6305)


<a id="method-capi_bbbb000d8d92d23f"></a>
## `mpack_utf8_check`

Returns true if the given UTF-8 string is valid.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |
| `bytes` | `size_t` | Amount of data measured in bytes. † |

**LMX result type:** `native_bool`.

```c
bool mpack_utf8_check ( const char * str , size_t bytes )
```

**Native result:** `bool`.

**Call shape [`mpack_utf8_check`](../document.lm2#L2992):**

```lm2
document\binary\mpack\mpack_utf8_check(input_str input_bytes)
```

**C implementation:** [mpack-common.c:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-691)

Source: [mpack-common.h:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1164) · [LMX adapter: document.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2977) · [mpack-common.h:1167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1167) · [LMX adapter: document.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2977)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:1167 (mpack: mpack_utf8_check)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1167) · [LMX adapter: document.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2977)


<a id="method-capi_cb79da0415c2c689"></a>
## `mpack_utf8_check_no_null`

Returns true if the given UTF-8 string is valid and contains no null characters.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |
| `bytes` | `size_t` | Amount of data measured in bytes. † |

**LMX result type:** `native_bool`.

```c
bool mpack_utf8_check_no_null ( const char * str , size_t bytes )
```

**Native result:** `bool`.

**Call shape [`mpack_utf8_check_no_null`](../document.lm2#L2999):**

```lm2
document\binary\mpack\mpack_utf8_check_no_null(input_str input_bytes)
```

**C implementation:** [mpack-common.c:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-695)

Source: [mpack-common.h:1169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1169) · [LMX adapter: document.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2977) · [mpack-common.h:1172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1172) · [LMX adapter: document.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2977)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [C source: mpack-common.h:1172 (mpack: mpack_utf8_check_no_null)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1172) · [LMX adapter: document.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-2977)


<a id="method-capi_f0839668df1a57fa"></a>
## `mpack_write`

C++ generic writers for primitive values

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `value` | `int8_t` | Scalar value encoded in the MessagePack output. † |

**LMX result type:** `MPACK_EXTERN_C_END_void`.

```c
MPACK_EXTERN_C_END MPACK_INLINE void mpack_write ( mpack_writer_t * writer , int8_t value )
```

**Native result:** `MPACK_EXTERN_C_END void`.

**Call shape [`mpack_write`](../document.lm2#L5351):**

```lm2
document\binary\mpack\mpack_write(input_writer input_value)
```

<details>
<summary>Implementation in header — source variants (13)</summary>

- [mpack-writer.h:1185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1185) · [LMX adapter: document.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5343)
- [mpack-writer.h:1189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1189) · [LMX adapter: document.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5343)
- [mpack-writer.h:1193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1193) · [LMX adapter: document.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5343)
- [mpack-writer.h:1197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1197) · [LMX adapter: document.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5343)
- [mpack-writer.h:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1201) · [LMX adapter: document.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5343)
- [mpack-writer.h:1205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1205) · [LMX adapter: document.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5343)
- [mpack-writer.h:1209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1209) · [LMX adapter: document.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5343)
- [mpack-writer.h:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1213) · [LMX adapter: document.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5343)
- [mpack-writer.h:1217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1217) · [LMX adapter: document.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5343)
- [mpack-writer.h:1221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1221) · [LMX adapter: document.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5343)
- [mpack-writer.h:1225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1225) · [LMX adapter: document.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5343)
- [mpack-writer.h:1229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1229) · [LMX adapter: document.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5343)
- [mpack-writer.h:1233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1233) · [LMX adapter: document.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5343)

</details>

Source: [mpack-writer.h:1176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1176) · [LMX adapter: document.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5343) · [mpack-writer.h:1185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1185) · [LMX adapter: document.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5343)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_41bdf82b81018ad8"></a>
## `mpack_write_bin`

Writes a binary blob.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `data` | `const: @char` | Payload bytes to append to the MessagePack writer. † |
| `count` | `uint32_t` | Length of the payload or compared string in bytes, excluding any C-string terminator. † |

```c
void mpack_write_bin ( mpack_writer_t * writer , const char * data , uint32_t count )
```

**Native result:** `void`.

**Call shape [`mpack_write_bin`](../document.lm2#L5225):**

```lm2
document\binary\mpack\mpack_write_bin(input_writer input_data input_count)
```

<details>
<summary>Details from the library documentation</summary>

To stream a binary blob in chunks, use mpack_start_bin() instead.

You should not call mpack_finish_bin() after calling this; this
performs both start and finish.

</details>

**C implementation:** [mpack-writer.c:1303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1303)

Source: [mpack-writer.h:930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-930) · [LMX adapter: document.lm2:5216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5216) · [mpack-writer.h:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-938) · [LMX adapter: document.lm2:5216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5216)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)

<a id="scenario-data_mpack_binary"></a>
**Preserve a zero byte in a binary value**

A MessagePack binary value carries an explicit length. It therefore preserves all of A, zero, B, ! even though a C string function would stop at the second byte.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/document.lm2"
include: "../bindings/extensions/mpack.lm2"

MpackBinary:
    return: int
    run:
        []char: payloadBytes := "A\0B!\0"
        const: @char: payload := @payloadBytes[0]
        document\binary\mpack\mpack_writer_t: writer
        document\binary\mpack\mpack_tree_t: tree
        @char: data := 0
        size_t: bytes := 0
        document\binary\mpack_writer_init_growable(@writer, @data, @bytes)
        document\binary\mpack_write_bin(@writer, payload, 4)
        Standard\assert(document\binary\mpack_writer_destroy(@writer) = MpackNative\mpack_ok())
        document\binary\mpack_tree_init_data(@tree, data, bytes)
        document\binary\mpack_tree_parse(@tree)
        Standard\assert(document\binary\mpack_tree_error(@tree) = MpackNative\mpack_ok())
        document\binary\mpack\mpack_node_t: value := document\binary\mpack_tree_root(@tree)
        Standard\assert(document\binary\mpack_node_bin_size(value) = 4)
        Standard\assert(Standard\memcmp(document\binary\mpack_node_bin_data(value), payload, 4) = 0)
        Standard\assert(document\binary\mpack_tree_destroy(@tree) = MpackNative\mpack_ok())
        Standard\free(data)
        Standard\puts("binary bytes: 4, zero preserved")
        return: 0
```

The decoded size is four and a bytewise comparison confirms the entire sequence. Destroy the reader tree before releasing the encoded data.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_mpack_binary.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_mpack_binary.lm3&lang=en&ref=main#line-1)


<a id="method-capi_835683f852b2a7d8"></a>
## `mpack_write_bool`

Writes a boolean.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `value` | `native_bool` | Scalar value encoded in the MessagePack output. † |

```c
void mpack_write_bool ( mpack_writer_t * writer , bool value )
```

**Native result:** `void`.

**Call shape [`mpack_write_bool`](../document.lm2#L5540):**

```lm2
document\binary\mpack\mpack_write_bool(input_writer input_value)
```

**C implementation:** [mpack-writer.c:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-648)

Source: [mpack-writer.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-618) · [LMX adapter: document.lm2:5533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5533) · [mpack-writer.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-619) · [LMX adapter: document.lm2:5533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5533)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_82bdb2ab5af035be"></a>
## `mpack_write_bytes`

Writes a portion of bytes for a string, binary blob or extension type which was opened by mpack_write_tag() or one of the mpack_start_*() functions.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `data` | `const: @char` | Payload bytes to append to the MessagePack writer. † |
| `count` | `size_t` | Length of the payload or compared string in bytes, excluding any C-string terminator. † |

```c
void mpack_write_bytes ( mpack_writer_t * writer , const char * data , size_t count )
```

**Native result:** `void`.

**Call shape [`mpack_write_bytes`](../document.lm2#L5211):**

```lm2
document\binary\mpack\mpack_write_bytes(input_writer input_data input_count)
```

<details>
<summary>Details from the library documentation</summary>

This can be called multiple times to write the data in chunks, as long as
the total amount of bytes written matches the count given when the compound
type was started.

The corresponding mpack_finish_*() function must be called when done.

To write an entire string, binary blob or extension type at
once, use one of the mpack_write_*() functions instead.

see: mpack_write_tag()
see: mpack_start_str()
see: mpack_start_bin()
see: mpack_start_ext()
see: mpack_finish_str()
see: mpack_finish_bin()
see: mpack_finish_ext()
see: mpack_finish_type()

</details>

**C implementation:** [mpack-writer.c:1319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1319)

Source: [mpack-writer.h:1000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1000) · [LMX adapter: document.lm2:5201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5201) · [mpack-writer.h:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1022) · [LMX adapter: document.lm2:5201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5201)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_b07f3659922b6d07"></a>
## `mpack_write_cstr`

Writes a null-terminated string. (The null-terminator is not written.)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `cstr` | `const: @char` | Character data processed by this text operation. † |

```c
void mpack_write_cstr ( mpack_writer_t * writer , const char * cstr )
```

**Native result:** `void`.

**Call shape [`mpack_write_cstr`](../document.lm2#L5128):**

```lm2
document\binary\mpack\mpack_write_cstr(input_writer input_cstr)
```

<details>
<summary>Details from the library documentation</summary>

MPack does not care about the underlying encoding, but UTF-8 is highly
recommended, especially for compatibility with JSON. You should consider
calling mpack_write_utf8_cstr() instead, especially if you will be reading
it back as UTF-8.

You should not call mpack_finish_str() after calling this; this
performs both start and finish.

</details>

**C implementation:** [mpack-writer.c:1325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1325)

Source: [mpack-writer.h:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-874) · [LMX adapter: document.lm2:5121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5121) · [mpack-writer.h:885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-885) · [LMX adapter: document.lm2:5121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5121)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_7fa961f4f87b4eae"></a>
## `mpack_write_cstr_or_nil`

Writes a null-terminated string, or a nil node if the given cstr pointer is NULL. (The null-terminator is not written.)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `cstr` | `const: @char` | Character data processed by this text operation. † |

```c
void mpack_write_cstr_or_nil ( mpack_writer_t * writer , const char * cstr )
```

**Native result:** `void`.

**Call shape [`mpack_write_cstr_or_nil`](../document.lm2#L5136):**

```lm2
document\binary\mpack\mpack_write_cstr_or_nil(input_writer input_cstr)
```

<details>
<summary>Details from the library documentation</summary>

MPack does not care about the underlying encoding, but UTF-8 is highly
recommended, especially for compatibility with JSON. You should consider
calling mpack_write_utf8_cstr_or_nil() instead, especially if you will
be reading it back as UTF-8.

You should not call mpack_finish_str() after calling this; this
performs both start and finish.

</details>

**C implementation:** [mpack-writer.c:1333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1333)

Source: [mpack-writer.h:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-887) · [LMX adapter: document.lm2:5121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5121) · [mpack-writer.h:899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-899) · [LMX adapter: document.lm2:5121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5121)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_7442950fa35fd528"></a>
## `mpack_write_double`

Writes a double.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `value` | `double` | Scalar value encoded in the MessagePack output. † |

```c
void mpack_write_double ( mpack_writer_t * writer , double value )
```

**Native result:** `void`.

**Call shape [`mpack_write_double`](../document.lm2#L5258):**

```lm2
document\binary\mpack\mpack_write_double(input_writer input_value)
```

**C implementation:** [mpack-writer.c:1084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1084)

Source: [mpack-writer.h:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-611) · [LMX adapter: document.lm2:5251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5251) · [mpack-writer.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-612) · [LMX adapter: document.lm2:5251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5251)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2229d4f1c281bfe2"></a>
## `mpack_write_ext`

Writes an extension type.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `exttype` | `int8_t` | Signed extension type identifier encoded with this payload. † |
| `data` | `const: @char` | Payload bytes to append to the MessagePack writer. † |
| `count` | `uint32_t` | Length of the payload or compared string in bytes, excluding any C-string terminator. † |

```c
void mpack_write_ext ( mpack_writer_t * writer , int8_t exttype , const char * data , uint32_t count )
```

**Native result:** `void`.

**Call shape [`mpack_write_ext`](../document.lm2#L5378):**

```lm2
document\binary\mpack\mpack_write_ext(input_writer input_exttype input_data input_count)
```

<details>
<summary>Details from the library documentation</summary>

To stream an extension blob in chunks, use mpack_start_ext() instead.

Extension types [0, 127] are available for application-specific types. Extension
types [-128, -1] are reserved for future extensions of MessagePack.

You should not call mpack_finish_ext() after calling this; this
performs both start and finish.

note: This requires `MPACK_EXTENSIONS`.

</details>

**C implementation:** [mpack-writer.c:1311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1311)

Source: [mpack-writer.h:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-941) · [LMX adapter: document.lm2:5367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5367) · [mpack-writer.h:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-954) · [LMX adapter: document.lm2:5367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5367)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_f67947729fefdee6"></a>
## `mpack_write_false`

Writes a boolean with value false.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

```c
void mpack_write_false ( mpack_writer_t * writer )
```

**Native result:** `void`.

**Call shape [`mpack_write_false`](../document.lm2#L7024):**

```lm2
document\binary\mpack\mpack_write_false(input_writer)
```

**C implementation:** [mpack-writer.c:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-656)

Source: [mpack-writer.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-624) · [LMX adapter: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6979) · [mpack-writer.h:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-625) · [LMX adapter: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6979)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_3e6baab94dd58df6"></a>
## `mpack_write_float`

Writes a float.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `value` | `float` | Scalar value encoded in the MessagePack output. † |

```c
void mpack_write_float ( mpack_writer_t * writer , float value )
```

**Native result:** `void`.

**Call shape [`mpack_write_float`](../document.lm2#L5270):**

```lm2
document\binary\mpack\mpack_write_float(input_writer input_value)
```

**C implementation:** [mpack-writer.c:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1072)

Source: [mpack-writer.h:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-603) · [LMX adapter: document.lm2:5263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5263) · [mpack-writer.h:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-604) · [LMX adapter: document.lm2:5263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5263)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_e47410e655b94d05"></a>
## `mpack_write_i16`

Writes a 16-bit integer in the most efficient packing available.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `value` | `int16_t` | Scalar value encoded in the MessagePack output. † |

```c
void mpack_write_i16 ( mpack_writer_t * writer , int16_t value )
```

**Native result:** `void`.

**Call shape [`mpack_write_i16`](../document.lm2#L5282):**

```lm2
document\binary\mpack\mpack_write_i16(input_writer input_value)
```

**C implementation:** [mpack-writer.c:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-986)

Source: [mpack-writer.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-562) · [LMX adapter: document.lm2:5275](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5275) · [mpack-writer.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-563) · [LMX adapter: document.lm2:5275](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5275)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_c1eafd5678fd8bab"></a>
## `mpack_write_i32`

Writes a 32-bit integer in the most efficient packing available.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `value` | `int32_t` | Scalar value encoded in the MessagePack output. † |

```c
void mpack_write_i32 ( mpack_writer_t * writer , int32_t value )
```

**Native result:** `void`.

**Call shape [`mpack_write_i32`](../document.lm2#L5294):**

```lm2
document\binary\mpack\mpack_write_i32(input_writer input_value)
```

**C implementation:** [mpack-writer.c:1008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1008)

Source: [mpack-writer.h:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-565) · [LMX adapter: document.lm2:5287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5287) · [mpack-writer.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-566) · [LMX adapter: document.lm2:5287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5287)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_a9a9b202f7e51c5b"></a>
## `mpack_write_i64`

Writes a 64-bit integer in the most efficient packing available.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `value` | `int64_t` | Scalar value encoded in the MessagePack output. † |

```c
void mpack_write_i64 ( mpack_writer_t * writer , int64_t value )
```

**Native result:** `void`.

**Call shape [`mpack_write_i64`](../document.lm2#L5317):**

```lm2
document\binary\mpack\mpack_write_i64(input_writer input_value)
```

**C implementation:** [mpack-writer.c:1034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1034)

Source: [mpack-writer.h:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-568) · [LMX adapter: document.lm2:5310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5310) · [mpack-writer.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-569) · [LMX adapter: document.lm2:5310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5310)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_0fce32f512f6b486"></a>
## `mpack_write_i8`

Writes an 8-bit integer in the most efficient packing available.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `value` | `int8_t` | Scalar value encoded in the MessagePack output. † |

```c
void mpack_write_i8 ( mpack_writer_t * writer , int8_t value )
```

**Native result:** `void`.

**Call shape [`mpack_write_i8`](../document.lm2#L5362):**

```lm2
document\binary\mpack\mpack_write_i8(input_writer input_value)
```

**C implementation:** [mpack-writer.c:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-972)

Source: [mpack-writer.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-559) · [LMX adapter: document.lm2:5355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5355) · [mpack-writer.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-560) · [LMX adapter: document.lm2:5355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5355)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_0bd2ec2bd48cd56d"></a>
## `mpack_write_int`

Writes an integer in the most efficient packing available.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `value` | `int64_t` | Scalar value encoded in the MessagePack output. † |

```c
MPACK_INLINE void mpack_write_int ( mpack_writer_t * writer , int64_t value )
```

**Native result:** `void`.

**Call shape [`mpack_write_int`](../document.lm2#L5324):**

```lm2
document\binary\mpack\mpack_write_int(input_writer input_value)
```

**Implementation in header:** [mpack-writer.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-572) · [LMX adapter: document.lm2:5310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5310)

Source: [mpack-writer.h:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-571) · [LMX adapter: document.lm2:5310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5310) · [mpack-writer.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-572) · [LMX adapter: document.lm2:5310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5310)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_b53f1222a57a609b"></a>
## `mpack_write_kv`

C++ generic write for key-value pairs

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `key` | `const: @char` | Zero-terminated string key written before its associated value. † |
| `value` | `int8_t` | Scalar value encoded in the MessagePack output. † |

```c
MPACK_INLINE void mpack_write_kv ( mpack_writer_t * writer , const char * key , int8_t value )
```

**Native result:** `void`.

**Call shape [`mpack_write_kv`](../document.lm2#L5183):**

```lm2
document\binary\mpack\mpack_write_kv(input_writer input_key input_value)
```

<details>
<summary>Implementation in header — source variants (13)</summary>

- [mpack-writer.h:1239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1239) · [LMX adapter: document.lm2:5174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5174)
- [mpack-writer.h:1244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1244) · [LMX adapter: document.lm2:5174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5174)
- [mpack-writer.h:1249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1249) · [LMX adapter: document.lm2:5174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5174)
- [mpack-writer.h:1254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1254) · [LMX adapter: document.lm2:5174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5174)
- [mpack-writer.h:1259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1259) · [LMX adapter: document.lm2:5174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5174)
- [mpack-writer.h:1264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1264) · [LMX adapter: document.lm2:5174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5174)
- [mpack-writer.h:1269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1269) · [LMX adapter: document.lm2:5174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5174)
- [mpack-writer.h:1274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1274) · [LMX adapter: document.lm2:5174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5174)
- [mpack-writer.h:1279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1279) · [LMX adapter: document.lm2:5174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5174)
- [mpack-writer.h:1284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1284) · [LMX adapter: document.lm2:5174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5174)
- [mpack-writer.h:1289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1289) · [LMX adapter: document.lm2:5174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5174)
- [mpack-writer.h:1294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1294) · [LMX adapter: document.lm2:5174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5174)
- [mpack-writer.h:1299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1299) · [LMX adapter: document.lm2:5174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5174)

</details>

Source: [mpack-writer.h:1237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1237) · [LMX adapter: document.lm2:5174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5174) · [mpack-writer.h:1239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1239) · [LMX adapter: document.lm2:5174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5174)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_cefc3dba276d9ec8"></a>
## `mpack_write_nil`

Writes a nil.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

```c
void mpack_write_nil ( mpack_writer_t * writer )
```

**Native result:** `void`.

**Call shape [`mpack_write_nil`](../document.lm2#L7030):**

```lm2
document\binary\mpack\mpack_write_nil(input_writer)
```

**C implementation:** [mpack-writer.c:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-644)

Source: [mpack-writer.h:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-627) · [LMX adapter: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6979) · [mpack-writer.h:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-628) · [LMX adapter: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6979)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_23fd96a6c4aba9f1"></a>
## `mpack_write_object_bytes`

Write a pre-encoded messagepack object

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `data` | `const: @char` | Already encoded MessagePack object to copy directly into the output. † |
| `bytes` | `size_t` | Amount of data measured in bytes. † |

```c
void mpack_write_object_bytes ( mpack_writer_t * writer , const char * data , size_t bytes )
```

**Native result:** `void`.

**Call shape [`mpack_write_object_bytes`](../document.lm2#L5197):**

```lm2
document\binary\mpack\mpack_write_object_bytes(input_writer input_data input_bytes)
```

**C implementation:** [mpack-writer.c:660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-660)

Source: [mpack-writer.h:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-630) · [LMX adapter: document.lm2:5188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5188) · [mpack-writer.h:631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-631) · [LMX adapter: document.lm2:5188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5188)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_c7f5cd4217023529"></a>
## `mpack_write_raw_double`

Writes a double from a raw uint64_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `raw_value` | `uint64_t` | IEEE floating-point bit pattern to write without a C floating-point conversion. † |

```c
void mpack_write_raw_double ( mpack_writer_t * writer , uint64_t raw_value )
```

**Native result:** `void`.

**Call shape [`mpack_write_raw_double`](../document.lm2#L5688):**

```lm2
document\binary\mpack\mpack_write_raw_double(input_writer input_raw_value)
```

**C implementation:** [mpack-writer.c:1089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1089)

Source: [mpack-writer.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-614) · [LMX adapter: document.lm2:5681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5681) · [mpack-writer.h:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-615) · [LMX adapter: document.lm2:5681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5681)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_cfb729cd54ec5cb6"></a>
## `mpack_write_raw_float`

Writes a float from a raw uint32_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `raw_value` | `uint32_t` | IEEE floating-point bit pattern to write without a C floating-point conversion. † |

```c
void mpack_write_raw_float ( mpack_writer_t * writer , uint32_t raw_value )
```

**Native result:** `void`.

**Call shape [`mpack_write_raw_float`](../document.lm2#L5665):**

```lm2
document\binary\mpack\mpack_write_raw_float(input_writer input_raw_value)
```

**C implementation:** [mpack-writer.c:1077](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1077)

Source: [mpack-writer.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-606) · [LMX adapter: document.lm2:5658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5658) · [mpack-writer.h:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-607) · [LMX adapter: document.lm2:5658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5658)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_1fa06c4dd09eba00"></a>
## `mpack_write_str`

Writes a string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `str` | `const: @char` | Character data processed by this text operation. † |
| `length` | `uint32_t` | Length of the payload or compared string in bytes, excluding any C-string terminator. † |

```c
void mpack_write_str ( mpack_writer_t * writer , const char * str , uint32_t length )
```

**Native result:** `void`.

**Call shape [`mpack_write_str`](../document.lm2#L5238):**

```lm2
document\binary\mpack\mpack_write_str(input_writer input_str input_length)
```

<details>
<summary>Details from the library documentation</summary>

To stream a string in chunks, use mpack_start_str() instead.

MPack does not care about the underlying encoding, but UTF-8 is highly
recommended, especially for compatibility with JSON. You should consider
calling mpack_write_utf8() instead, especially if you will be reading
it back as UTF-8.

You should not call mpack_finish_str() after calling this; this
performs both start and finish.

Compound helpers and other functions

</details>

**C implementation:** [mpack-writer.c:1248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1248)

Source: [mpack-writer.c:1244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1244) · [mpack-writer.h:846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-846) · [LMX adapter: document.lm2:5229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5229) · [mpack-writer.h:859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-859) · [LMX adapter: document.lm2:5229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5229)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_41db42b324b84b29"></a>
## `mpack_write_tag`

Writes a MessagePack object header (an MPack Tag.)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `tag` | `mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

```c
void mpack_write_tag ( mpack_writer_t * writer , mpack_tag_t tag )
```

**Native result:** `void`.

**Call shape [`mpack_write_tag`](../document.lm2#L5425):**

```lm2
document\binary\mpack\mpack_write_tag(input_writer input_tag)
```

<details>
<summary>Details from the library documentation</summary>

If the value is a map, array, string, binary or extension type, the
containing elements or bytes must be written separately and the
appropriate finish function must be called (as though one of the
mpack_start_*() functions was called.)

see: mpack_write_bytes()
see: mpack_finish_map()
see: mpack_finish_array()
see: mpack_finish_str()
see: mpack_finish_bin()
see: mpack_finish_ext()
see: mpack_finish_type()

</details>

**C implementation:** [mpack-writer.c:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-592)

Source: [mpack-writer.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-532) · [LMX adapter: document.lm2:5418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5418) · [mpack-writer.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-548) · [LMX adapter: document.lm2:5418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5418)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_7b216b4948881c38"></a>
## `mpack_write_timestamp`

Writes a timestamp.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | The writer |
| `seconds` | `int64_t` | The (signed) number of seconds since 1970-01-01T00:00:00Z. |
| `nanoseconds` | `uint32_t` | The additional number of nanoseconds from 0 to 999,999,999 inclusive. |

```c
void mpack_write_timestamp ( mpack_writer_t * writer , int64_t seconds , uint32_t nanoseconds )
```

**Native result:** `void`.

**Call shape [`mpack_write_timestamp`](../document.lm2#L5338):**

```lm2
document\binary\mpack\mpack_write_timestamp(input_writer input_seconds input_nanoseconds)
```

<details>
<summary>Details from the library documentation</summary>

note: This requires `MPACK_EXTENSIONS`.

</details>

**C implementation:** [mpack-writer.c:1096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1096)

Source: [mpack-writer.h:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-634) · [LMX adapter: document.lm2:5329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5329) · [mpack-writer.h:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-643) · [LMX adapter: document.lm2:5329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5329)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_9365c7522e4c4420"></a>
## `mpack_write_timestamp_seconds`

Writes a timestamp with the given number of seconds (and zero nanoseconds).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | The writer |
| `seconds` | `int64_t` | The (signed) number of seconds since 1970-01-01T00:00:00Z. |

```c
MPACK_INLINE void mpack_write_timestamp_seconds ( mpack_writer_t * writer , int64_t seconds )
```

**Native result:** `void`.

**Call shape [`mpack_write_timestamp_seconds`](../document.lm2#L5306):**

```lm2
document\binary\mpack\mpack_write_timestamp_seconds(input_writer input_seconds)
```

<details>
<summary>Details from the library documentation</summary>

note: This requires `MPACK_EXTENSIONS`.

</details>

**Implementation in header:** [mpack-writer.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-653) · [LMX adapter: document.lm2:5299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5299)

Source: [mpack-writer.h:645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-645) · [LMX adapter: document.lm2:5299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5299) · [mpack-writer.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-653) · [LMX adapter: document.lm2:5299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5299)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_c315c6bcdba2c294"></a>
## `mpack_write_timestamp_struct`

Writes a timestamp.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `timestamp` | `mpack_timestamp_t` | Timestamp with seconds and nanoseconds to encode. † |

```c
MPACK_INLINE void mpack_write_timestamp_struct ( mpack_writer_t * writer , mpack_timestamp_t timestamp )
```

**Native result:** `void`.

**Call shape [`mpack_write_timestamp_struct`](../document.lm2#L5437):**

```lm2
document\binary\mpack\mpack_write_timestamp_struct(input_writer input_timestamp)
```

<details>
<summary>Details from the library documentation</summary>

note: This requires `MPACK_EXTENSIONS`.

</details>

**Implementation in header:** [mpack-writer.h:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-662) · [LMX adapter: document.lm2:5430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5430)

Source: [mpack-writer.h:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-657) · [LMX adapter: document.lm2:5430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5430) · [mpack-writer.h:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-662) · [LMX adapter: document.lm2:5430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5430)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_02f008906efffc20"></a>
## `mpack_write_true`

Writes a boolean with value true.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

```c
void mpack_write_true ( mpack_writer_t * writer )
```

**Native result:** `void`.

**Call shape [`mpack_write_true`](../document.lm2#L7036):**

```lm2
document\binary\mpack\mpack_write_true(input_writer)
```

**C implementation:** [mpack-writer.c:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-652)

Source: [mpack-writer.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-621) · [LMX adapter: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6979) · [mpack-writer.h:622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-622) · [LMX adapter: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6979)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_d89ddcc75333315a"></a>
## `mpack_write_u16`

Writes an 16-bit unsigned integer in the most efficient packing available.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `value` | `uint16_t` | Scalar value encoded in the MessagePack output. † |

```c
void mpack_write_u16 ( mpack_writer_t * writer , uint16_t value )
```

**Native result:** `void`.

**Call shape [`mpack_write_u16`](../document.lm2#L5619):**

```lm2
document\binary\mpack\mpack_write_u16(input_writer input_value)
```

**C implementation:** [mpack-writer.c:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-924)

Source: [mpack-writer.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-579) · [LMX adapter: document.lm2:5612](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5612) · [mpack-writer.h:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-580) · [LMX adapter: document.lm2:5612](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5612)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2b697484f272de59"></a>
## `mpack_write_u32`

Writes an 32-bit unsigned integer in the most efficient packing available.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `value` | `uint32_t` | Scalar value encoded in the MessagePack output. † |

```c
void mpack_write_u32 ( mpack_writer_t * writer , uint32_t value )
```

**Native result:** `void`.

**Call shape [`mpack_write_u32`](../document.lm2#L5676):**

```lm2
document\binary\mpack\mpack_write_u32(input_writer input_value)
```

**C implementation:** [mpack-writer.c:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-939)

Source: [mpack-writer.h:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-582) · [LMX adapter: document.lm2:5669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5669) · [mpack-writer.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-583) · [LMX adapter: document.lm2:5669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5669)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2b40115b7786d8fa"></a>
## `mpack_write_u64`

Writes an 64-bit unsigned integer in the most efficient packing available.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `value` | `uint64_t` | Scalar value encoded in the MessagePack output. † |

```c
void mpack_write_u64 ( mpack_writer_t * writer , uint64_t value )
```

**Native result:** `void`.

**Call shape [`mpack_write_u64`](../document.lm2#L5699):**

```lm2
document\binary\mpack\mpack_write_u64(input_writer input_value)
```

**C implementation:** [mpack-writer.c:956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-956)

Source: [mpack-writer.h:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-585) · [LMX adapter: document.lm2:5692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5692) · [mpack-writer.h:586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-586) · [LMX adapter: document.lm2:5692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5692)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_b442bbd42e269639"></a>
## `mpack_write_u8`

Writes an 8-bit unsigned integer in the most efficient packing available.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `value` | `uint8_t` | Scalar value encoded in the MessagePack output. † |

```c
void mpack_write_u8 ( mpack_writer_t * writer , uint8_t value )
```

**Native result:** `void`.

**Call shape [`mpack_write_u8`](../document.lm2#L5718):**

```lm2
document\binary\mpack\mpack_write_u8(input_writer input_value)
```

**C implementation:** [mpack-writer.c:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-911)

Source: [mpack-writer.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-576) · [LMX adapter: document.lm2:5711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5711) · [mpack-writer.h:577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-577) · [LMX adapter: document.lm2:5711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5711)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_93efe0fac0270d80"></a>
## `mpack_write_uint`

Writes an unsigned integer in the most efficient packing available.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `value` | `uint64_t` | Scalar value encoded in the MessagePack output. † |

```c
MPACK_INLINE void mpack_write_uint ( mpack_writer_t * writer , uint64_t value )
```

**Native result:** `void`.

**Call shape [`mpack_write_uint`](../document.lm2#L5706):**

```lm2
document\binary\mpack\mpack_write_uint(input_writer input_value)
```

**Implementation in header:** [mpack-writer.h:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-589) · [LMX adapter: document.lm2:5692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5692)

Source: [mpack-writer.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-588) · [LMX adapter: document.lm2:5692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5692) · [mpack-writer.h:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-589) · [LMX adapter: document.lm2:5692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5692)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_6ae4f0263848e039"></a>
## `mpack_write_utf8`

Writes a string, ensuring that it is valid UTF-8.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `str` | `const: @char` | Character data processed by this text operation. † |
| `length` | `uint32_t` | Length of the payload or compared string in bytes, excluding any C-string terminator. † |

```c
void mpack_write_utf8 ( mpack_writer_t * writer , const char * str , uint32_t length )
```

**Native result:** `void`.

**Call shape [`mpack_write_utf8`](../document.lm2#L5246):**

```lm2
document\binary\mpack\mpack_write_utf8(input_writer input_str input_length)
```

<details>
<summary>Details from the library documentation</summary>

This does not accept any UTF-8 variant such as Modified UTF-8, CESU-8 or
WTF-8. Only pure UTF-8 is allowed.

You should not call mpack_finish_str() after calling this; this
performs both start and finish.

mpack_error_invalid if the string is not valid UTF-8

</details>

**C implementation:** [mpack-writer.c:1340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1340)

Source: [mpack-writer.h:861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-861) · [LMX adapter: document.lm2:5229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5229) · [mpack-writer.h:872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-872) · [LMX adapter: document.lm2:5229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5229)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_4dad4c2af4a596f6"></a>
## `mpack_write_utf8_cstr`

Writes a null-terminated string, ensuring that it is valid UTF-8. (The null-terminator is not written.)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `cstr` | `const: @char` | Character data processed by this text operation. † |

```c
void mpack_write_utf8_cstr ( mpack_writer_t * writer , const char * cstr )
```

**Native result:** `void`.

**Call shape [`mpack_write_utf8_cstr`](../document.lm2#L5143):**

```lm2
document\binary\mpack\mpack_write_utf8_cstr(input_writer input_cstr)
```

<details>
<summary>Details from the library documentation</summary>

This does not accept any UTF-8 variant such as Modified UTF-8, CESU-8 or
WTF-8. Only pure UTF-8 is allowed.

You should not call mpack_finish_str() after calling this; this
performs both start and finish.

mpack_error_invalid if the string is not valid UTF-8

</details>

**C implementation:** [mpack-writer.c:1349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1349)

Source: [mpack-writer.h:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-901) · [LMX adapter: document.lm2:5121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5121) · [mpack-writer.h:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-913) · [LMX adapter: document.lm2:5121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5121)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_f3f8c85f230e598b"></a>
## `mpack_write_utf8_cstr_or_nil`

Writes a null-terminated string ensuring that it is valid UTF-8, or writes nil if the given cstr pointer is NULL. (The null-terminator is not written.)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `cstr` | `const: @char` | Character data processed by this text operation. † |

```c
void mpack_write_utf8_cstr_or_nil ( mpack_writer_t * writer , const char * cstr )
```

**Native result:** `void`.

**Call shape [`mpack_write_utf8_cstr_or_nil`](../document.lm2#L5151):**

```lm2
document\binary\mpack\mpack_write_utf8_cstr_or_nil(input_writer input_cstr)
```

<details>
<summary>Details from the library documentation</summary>

This does not accept any UTF-8 variant such as Modified UTF-8, CESU-8 or
WTF-8. Only pure UTF-8 is allowed.

You should not call mpack_finish_str() after calling this; this
performs both start and finish.

mpack_error_invalid if the string is not valid UTF-8

</details>

**C implementation:** [mpack-writer.c:1359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1359)

Source: [mpack-writer.h:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-915) · [LMX adapter: document.lm2:5121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5121) · [mpack-writer.h:928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-928) · [LMX adapter: document.lm2:5121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5121)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2b8976a67a745d6f"></a>
## `mpack_writer_buffer_left`

Returns the amount of space left in the buffer. This may be reset after a write if bytes are flushed to an underlying stream.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

**LMX result type:** `size_t`.

```c
MPACK_INLINE size_t mpack_writer_buffer_left ( mpack_writer_t * writer )
```

**Native result:** `size_t`.

**Call shape [`mpack_writer_buffer_left`](../document.lm2#L6961):**

```lm2
document\binary\mpack\mpack_writer_buffer_left(input_writer)
```

**Implementation in header:** [mpack-writer.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-492) · [LMX adapter: document.lm2:6954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6954)

Source: [mpack-writer.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-488) · [LMX adapter: document.lm2:6954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6954) · [mpack-writer.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-492) · [LMX adapter: document.lm2:6954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6954)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_c65c200fe1e86757"></a>
## `mpack_writer_buffer_size`

Returns the (current) size of the buffer. This may change after a write if the flush callback changes the buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

**LMX result type:** `size_t`.

```c
MPACK_INLINE size_t mpack_writer_buffer_size ( mpack_writer_t * writer )
```

**Native result:** `size_t`.

**Call shape [`mpack_writer_buffer_size`](../document.lm2#L6968):**

```lm2
document\binary\mpack\mpack_writer_buffer_size(input_writer)
```

<a id="worked-capi_c65c200fe1e86757"></a>
**LMX example · `mpack_writer_buffer_size`**

Compare the result of `mpack_writer_buffer_size` with a reference value `expected` of the same type.

```lm2
size_t: observed := document\binary\mpack\mpack_writer_buffer_size(writer)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**Implementation in header:** [mpack-writer.h:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-500) · [LMX adapter: document.lm2:6954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6954)

Source: [mpack-writer.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-496) · [LMX adapter: document.lm2:6954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6954) · [mpack-writer.h:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-500) · [LMX adapter: document.lm2:6954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6954)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_4bdcb9ebc7c45162"></a>
## `mpack_writer_buffer_used`

Returns the number of bytes currently stored in the buffer. This may be less than the total number of bytes written if bytes have been flushed to an underlying stream.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

**LMX result type:** `size_t`.

```c
MPACK_INLINE size_t mpack_writer_buffer_used ( mpack_writer_t * writer )
```

**Native result:** `size_t`.

**Call shape [`mpack_writer_buffer_used`](../document.lm2#L6975):**

```lm2
document\binary\mpack\mpack_writer_buffer_used(input_writer)
```

**Implementation in header:** [mpack-writer.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-484) · [LMX adapter: document.lm2:6954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6954)

Source: [mpack-writer.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-479) · [LMX adapter: document.lm2:6954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6954) · [mpack-writer.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-484) · [LMX adapter: document.lm2:6954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6954)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_ab9d21f22d7f79c3"></a>
## `mpack_writer_context`

Returns the custom context for writer callbacks.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

**LMX result type:** `@`.

```c
MPACK_INLINE void * mpack_writer_context ( mpack_writer_t * writer )
```

**Native result:** `void *`.

**Call shape [`mpack_writer_context`](../document.lm2#L6950):**

```lm2
document\binary\mpack\mpack_writer_context(input_writer)
```

<details>
<summary>Details from the library documentation</summary>

see: mpack_writer_set_context
see: mpack_writer_set_flush

</details>

**Implementation in header:** [mpack-writer.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-400) · [LMX adapter: document.lm2:6944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6944)

Source: [mpack-writer.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-394) · [LMX adapter: document.lm2:6944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6944) · [mpack-writer.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-400) · [LMX adapter: document.lm2:6944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6944)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_1feed7fdf766ac83"></a>
## `mpack_writer_destroy`

Cleans up the MPack writer, flushing and closing the underlying stream, if any. Returns the final error state of the writer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

**LMX result type:** `mpack_error_t`.

```c
mpack_error_t mpack_writer_destroy ( mpack_writer_t * writer )
```

**Native result:** `mpack_error_t`.

**Call shape [`mpack_writer_destroy`](../document.lm2#L6934):**

```lm2
document\binary\mpack\mpack_writer_destroy(input_writer)
```

<details>
<summary>Details from the library documentation</summary>

No flushing is performed if the writer is in an error state. The attached
teardown function is called whether or not the writer is in an error state.

This will assert in tracking mode if the writer is not in an error
state and has any unclosed compound types. If you want to cancel
writing in the middle of a document, you need to flag an error on
the writer before destroying it (such as mpack_error_data).

Note that a writer may raise an error and call your error handler during
the final flush. It is safe to longjmp or throw out of this error handler,
but if you do, the writer will not be destroyed, and the teardown function
will not be called. You can still get the writer's error state, and you
must call `mpack_writer_destroy`() again. (The second call is guaranteed
not to call your error handler again since the writer is already in an error
state.)

see: mpack_writer_set_error_handler
see: mpack_writer_set_flush
see: mpack_writer_set_teardown
see: mpack_writer_flag_error
see: mpack_error_data

</details>

**C implementation:** [mpack-writer.c:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-531)

Source: [mpack-writer.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-330) · [LMX adapter: document.lm2:6927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6927) · [mpack-writer.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-356) · [LMX adapter: document.lm2:6927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6927)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_031ac310a99cd714"></a>
## `mpack_writer_error`

Queries the error state of the MPack writer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

**LMX result type:** `mpack_error_t`.

```c
MPACK_INLINE mpack_error_t mpack_writer_error ( mpack_writer_t * writer )
```

**Native result:** `mpack_error_t`.

**Call shape [`mpack_writer_error`](../document.lm2#L6940):**

```lm2
document\binary\mpack\mpack_writer_error(input_writer)
```

<details>
<summary>Details from the library documentation</summary>

If a writer is in an error state, you should discard all data since the
last time the error flag was checked. The error flag cannot be cleared.

</details>

**Implementation in header:** [mpack-writer.h:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-528) · [LMX adapter: document.lm2:6927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6927)

Source: [mpack-writer.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-522) · [LMX adapter: document.lm2:6927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6927) · [mpack-writer.h:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-528) · [LMX adapter: document.lm2:6927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6927)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_4faaa64440a4d631"></a>
## `mpack_writer_flag_error`

Places the writer in the given error state, calling the error callback if one is set.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `error` | `mpack_error_t` | MPack error code to describe or record in the object's error state. † |

```c
void mpack_writer_flag_error ( mpack_writer_t * writer , mpack_error_t error )
```

**Native result:** `void`.

**Call shape [`mpack_writer_flag_error`](../document.lm2#L5405):**

```lm2
document\binary\mpack\mpack_writer_flag_error(input_writer input_error)
```

<details>
<summary>Details from the library documentation</summary>

This allows you to externally flag errors, for example if you are validating
data as you write it, or if you want to cancel writing in the middle of a
document. (The writer will assert if you try to destroy it without error and
with unclosed compound types. In this case you should flag mpack_error_data
before destroying it.)

If the writer is already in an error state, this call is ignored and no
error callback is called.

see: mpack_writer_destroy
see: mpack_error_data

</details>

**C implementation:** [mpack-writer.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-363)

Source: [mpack-writer.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-504) · [LMX adapter: document.lm2:5398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5398) · [mpack-writer.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-520) · [LMX adapter: document.lm2:5398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5398)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_4028be0111232b5d"></a>
## `mpack_writer_flush_message`

Flushes any buffered data to the underlying stream.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

```c
void mpack_writer_flush_message ( mpack_writer_t * writer )
```

**Native result:** `void`.

**Call shape [`mpack_writer_flush_message`](../document.lm2#L7042):**

```lm2
document\binary\mpack\mpack_writer_flush_message(input_writer)
```

<details>
<summary>Details from the library documentation</summary>

If the writer is connected to a socket and you are keeping it open,
you will want to call this after writing a message (or set of
messages) so that the data is actually sent.

It is not necessary to call this if you are not keeping the writer
open afterwards. You can just call `mpack_writer_destroy()` and it
will flush before cleaning up.

This will assert if no flush function is assigned to the writer.

If write tracking is enabled, this will break and flag @ref
mpack_error_bug if the writer has any open compound types, ensuring
that no compound types are still open. This prevents a "missing
finish" bug from causing a never-ending message.

</details>

**C implementation:** [mpack-writer.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-382)

Source: [mpack-writer.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-459) · [LMX adapter: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6979) · [mpack-writer.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-477) · [LMX adapter: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-6979)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_07873768560b69d6"></a>
## `mpack_writer_init`

Initializes an MPack writer with the given buffer. The writer does not assume ownership of the buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | The MPack writer. |
| `buffer` | `@char` | The buffer into which to write MessagePack data. |
| `size` | `size_t` | The size of the buffer. |

```c
void mpack_writer_init ( mpack_writer_t * writer , char * buffer , size_t size )
```

**Native result:** `void`.

**Call shape [`mpack_writer_init`](../document.lm2#L5582):**

```lm2
document\binary\mpack\mpack_writer_init(input_writer input_buffer input_size)
```

<details>
<summary>Details from the library documentation</summary>

Trying to write past the end of the buffer will result in mpack_error_too_big
unless a flush function is set with mpack_writer_set_flush(). To use the data
without flushing, call mpack_writer_buffer_used() to determine the number of
bytes written.

</details>

**C implementation:** [mpack-writer.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-124)

Source: [mpack-writer.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-231) · [LMX adapter: document.lm2:5573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5573) · [mpack-writer.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-244) · [LMX adapter: document.lm2:5573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5573)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_673b615344c00b20"></a>
## `mpack_writer_init_error`

Initializes an MPack writer directly into an error state. Use this if you are writing a wrapper to mpack_writer_init() which can fail its setup.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `error` | `mpack_error_t` | MPack error code to describe or record in the object's error state. † |

```c
void mpack_writer_init_error ( mpack_writer_t * writer , mpack_error_t error )
```

**Native result:** `void`.

**Call shape [`mpack_writer_init_error`](../document.lm2#L5413):**

```lm2
document\binary\mpack\mpack_writer_init_error(input_writer input_error)
```

**C implementation:** [mpack-writer.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-139)

Source: [mpack-writer.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-267) · [LMX adapter: document.lm2:5398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5398) · [mpack-writer.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-271) · [LMX adapter: document.lm2:5398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5398)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_cbff09b5417446b4"></a>
## `mpack_writer_init_file`

Deprecated.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

```c
MPACK_INLINE void mpack_writer_init_file ( mpack_writer_t * writer , const char * filename )
```

**Native result:** `void`.

**Call shape [`mpack_writer_init_file`](../document.lm2#L5162):**

```lm2
document\binary\mpack\mpack_writer_init_file(input_writer input_filename)
```

<details>
<summary>Details from the library documentation</summary>

deprecated: Renamed to mpack_writer_init_filename().

</details>

**Implementation in header:** [mpack-writer.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-287) · [LMX adapter: document.lm2:5155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5155)

Source: [mpack-writer.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-282) · [LMX adapter: document.lm2:5155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5155) · [mpack-writer.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-287) · [LMX adapter: document.lm2:5155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5155)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_13c0e4297473490b"></a>
## `mpack_writer_init_filename`

Initializes an MPack writer that writes to a file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

```c
void mpack_writer_init_filename ( mpack_writer_t * writer , const char * filename )
```

**Native result:** `void`.

**Call shape [`mpack_writer_init_filename`](../document.lm2#L5169):**

```lm2
document\binary\mpack\mpack_writer_init_filename(input_writer input_filename)
```

<details>
<summary>Details from the library documentation</summary>

mpack_error_memory if allocation fails
mpack_error_io if the file cannot be opened

</details>

**C implementation:** [mpack-writer.c:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-350)

Source: [mpack-writer.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-274) · [LMX adapter: document.lm2:5155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5155) · [mpack-writer.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-280) · [LMX adapter: document.lm2:5155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5155)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_076a676cd78471eb"></a>
## `mpack_writer_init_growable`

Initializes an MPack writer using a growable buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | The MPack writer. |
| `data` | `@@char` | Where to place the allocated data. |
| `size` | `@size_t` | Where to write the size of the data. |

```c
void mpack_writer_init_growable ( mpack_writer_t * writer , char * * data , size_t * size )
```

**Native result:** `void`.

**Call shape [`mpack_writer_init_growable`](../document.lm2#L5596):**

```lm2
document\binary\mpack\mpack_writer_init_growable(input_writer input_data input_size)
```

<details>
<summary>Details from the library documentation</summary>

The data is placed in the given data pointer if and when the writer
is destroyed without error. The data pointer is NULL during writing,
and will remain NULL if an error occurs.

The allocated data must be freed with MPACK_FREE() (or simply free()
if MPack's allocator hasn't been customized.)

mpack_error_memory if the buffer fails to grow when
flushing.

</details>

**C implementation:** [mpack-writer.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-276)

Source: [mpack-writer.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-247) · [LMX adapter: document.lm2:5587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5587) · [mpack-writer.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-264) · [LMX adapter: document.lm2:5587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5587)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_6c37617af322963d"></a>
## `mpack_writer_init_stdfile`

Initializes an MPack writer that writes to a libc FILE. This can be used to write to stdout or stderr, or to a file opened separately.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | The MPack writer. |
| `stdfile` | `@FILE` | The FILE. |
| `close_when_done` | `native_bool` | If true, fclose() will be called on the FILE when it is no longer needed. If false, the file will not be flushed or closed when writing is done. |

```c
void mpack_writer_init_stdfile ( mpack_writer_t * writer , FILE * stdfile , bool close_when_done )
```

**Native result:** `void`.

**Call shape [`mpack_writer_init_stdfile`](../document.lm2#L5568):**

```lm2
document\binary\mpack\mpack_writer_init_stdfile(input_writer input_stdfile input_close_when_done)
```

<details>
<summary>Details from the library documentation</summary>

note: The writer is buffered. If you want to write other data to the FILE in
between messages, you must flush it first.

see: mpack_writer_flush_message

</details>

**C implementation:** [mpack-writer.c:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-329)

Source: [mpack-writer.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-291) · [LMX adapter: document.lm2:5557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5557) · [mpack-writer.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-306) · [LMX adapter: document.lm2:5557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5557)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_8bf1978dceba90f3"></a>
## `mpack_writer_set_context`

Sets the custom pointer to pass to the writer callbacks, such as flush or teardown.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | The MPack writer. |
| `context` | `@` | User data to pass to the writer callbacks. |

```c
MPACK_INLINE void mpack_writer_set_context ( mpack_writer_t * writer , void * context )
```

**Native result:** `void`.

**Call shape [`mpack_writer_set_context`](../document.lm2#L5552):**

```lm2
document\binary\mpack\mpack_writer_set_context(input_writer input_context)
```

<details>
<summary>Details from the library documentation</summary>

see: mpack_writer_context()

</details>

**Implementation in header:** [mpack-writer.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-390) · [LMX adapter: document.lm2:5545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5545)

Source: [mpack-writer.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-381) · [LMX adapter: document.lm2:5545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5545) · [mpack-writer.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-390) · [LMX adapter: document.lm2:5545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5545)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_fbe555075402e1db"></a>
## `mpack_writer_set_error_handler`

Sets the error function to call when an error is flagged on the writer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | The MPack writer. |
| `error_fn` | `mpack_writer_error_t` | The function to call when an error is flagged on the writer. |

```c
MPACK_INLINE void mpack_writer_set_error_handler ( mpack_writer_t * writer , mpack_writer_error_t error_fn )
```

**Native result:** `void`.

**Call shape [`mpack_writer_set_error_handler`](../document.lm2#L5504):**

```lm2
document\binary\mpack\mpack_writer_set_error_handler(input_writer input_error_fn)
```

<details>
<summary>Details from the library documentation</summary>

This should normally be used with mpack_writer_set_context() to register
a custom pointer to pass to the error function.

See the definition of mpack_writer_error_t for more information about
what you can do from an error callback.

see: mpack_writer_error_t

</details>

**Implementation in header:** [mpack-writer.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-433) · [LMX adapter: document.lm2:5497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5497)

Source: [mpack-writer.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-420) · [LMX adapter: document.lm2:5497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5497) · [mpack-writer.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-433) · [LMX adapter: document.lm2:5497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5497)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_97db13325372ab5e"></a>
## `mpack_writer_set_flush`

Sets the flush function to write out the data when the buffer is full.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | The MPack writer. |
| `flush` | `mpack_writer_flush_t` | The function to write out data from the buffer. |

```c
void mpack_writer_set_flush ( mpack_writer_t * writer , mpack_writer_flush_t flush )
```

**Native result:** `void`.

**Call shape [`mpack_writer_set_flush`](../document.lm2#L5516):**

```lm2
document\binary\mpack\mpack_writer_set_flush(input_writer input_flush)
```

<details>
<summary>Details from the library documentation</summary>

If no flush function is used, trying to write past the end of the
buffer will result in mpack_error_too_big.

This should normally be used with mpack_writer_set_context() to register
a custom pointer to pass to the flush function.

see: mpack_writer_context()

</details>

**C implementation:** [mpack-writer.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-147)

Source: [mpack-writer.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-404) · [LMX adapter: document.lm2:5509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5509) · [mpack-writer.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-418) · [LMX adapter: document.lm2:5509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5509)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_165b885842a63868"></a>
## `mpack_writer_set_teardown`

Sets the teardown function to call when the writer is destroyed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | The MPack writer. |
| `teardown` | `mpack_writer_teardown_t` | The function to call when the writer is destroyed. |

```c
MPACK_INLINE void mpack_writer_set_teardown ( mpack_writer_t * writer , mpack_writer_teardown_t teardown )
```

**Native result:** `void`.

**Call shape [`mpack_writer_set_teardown`](../document.lm2#L5528):**

```lm2
document\binary\mpack\mpack_writer_set_teardown(input_writer input_teardown)
```

<details>
<summary>Details from the library documentation</summary>

This should normally be used with mpack_writer_set_context() to register
a custom pointer to pass to the teardown function.

</details>

**Implementation in header:** [mpack-writer.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-446) · [LMX adapter: document.lm2:5521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5521)

Source: [mpack-writer.h:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-437) · [LMX adapter: document.lm2:5521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5521) · [mpack-writer.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-446) · [LMX adapter: document.lm2:5521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5521)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_e4fb99da4091d31b"></a>
## `mpack_writer_set_version`

Sets the version of the MessagePack spec that will be generated.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `version` | `mpack_version_t` | MessagePack format version controlling the writer's encoding choices. † |

```c
MPACK_INLINE void mpack_writer_set_version ( mpack_writer_t * writer , mpack_version_t version )
```

**Native result:** `void`.

**Call shape [`mpack_writer_set_version`](../document.lm2#L5492):**

```lm2
document\binary\mpack\mpack_writer_set_version(input_writer input_version)
```

<details>
<summary>Details from the library documentation</summary>

This can be used to interface with older libraries that do not support
the newest MessagePack features (such as the `str8` type.)

note: This requires `MPACK_COMPATIBILITY`.

</details>

**Implementation in header:** [mpack-writer.h:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-376) · [LMX adapter: document.lm2:5485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5485)

Source: [mpack-writer.h:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-368) · [LMX adapter: document.lm2:5485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5485) · [mpack-writer.h:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-376) · [LMX adapter: document.lm2:5485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5485)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_93abca2121690913"></a>
## `mpack_writer_track_bytes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `count` | `size_t` | Number of payload bytes consumed or produced within the currently open value. † |

```c
void mpack_writer_track_bytes ( mpack_writer_t * writer , size_t count )
```

**Native result:** `void`.

**Call shape [`mpack_writer_track_bytes`](../document.lm2#L5607):**

```lm2
document\binary\mpack\mpack_writer_track_bytes(input_writer input_count)
```

**C implementation:** [mpack-writer.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-60)

**Implementation in header:** [mpack-writer.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-218) · [LMX adapter: document.lm2:5601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5601)

Source: [mpack-writer.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-199) · [LMX adapter: document.lm2:5601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5601)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_317809427e13ad07"></a>
## `mpack_writer_track_pop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `type` | `mpack_type_t` | MessagePack container or payload type whose open/close state is tracked. † |

```c
void mpack_writer_track_pop ( mpack_writer_t * writer , mpack_type_t type )
```

**Native result:** `void`.

**Call shape [`mpack_writer_track_pop`](../document.lm2#L5455):**

```lm2
document\binary\mpack\mpack_writer_track_pop(input_writer input_type)
```

**C implementation:** [mpack-writer.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-50)

**Implementation in header:** [mpack-writer.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-210) · [LMX adapter: document.lm2:5442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5442)

Source: [mpack-writer.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-197) · [LMX adapter: document.lm2:5442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5442)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_f66dcbc1716a3c2c"></a>
## `mpack_writer_track_pop_builder`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `type` | `mpack_type_t` | MessagePack container or payload type whose open/close state is tracked. † |

```c
void mpack_writer_track_pop_builder ( mpack_writer_t * writer , mpack_type_t type )
```

**Native result:** `void`.

**Call shape [`mpack_writer_track_pop_builder`](../document.lm2#L5461):**

```lm2
document\binary\mpack\mpack_writer_track_pop_builder(input_writer input_type)
```

**C implementation:** [mpack-writer.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-55)

**Implementation in header:** [mpack-writer.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-214) · [LMX adapter: document.lm2:5442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5442)

Source: [mpack-writer.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-198) · [LMX adapter: document.lm2:5442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5442)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_8b2b1b22443529e5"></a>
## `mpack_writer_track_push`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `type` | `mpack_type_t` | MessagePack container or payload type whose open/close state is tracked. † |
| `count` | `uint32_t` | Declared number of array elements, map pairs, or payload bytes, according to type. † |

```c
void mpack_writer_track_push ( mpack_writer_t * writer , mpack_type_t type , uint32_t count )
```

**Native result:** `void`.

**Call shape [`mpack_writer_track_push`](../document.lm2#L5480):**

```lm2
document\binary\mpack\mpack_writer_track_push(input_writer input_type input_count)
```

**C implementation:** [mpack-writer.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-40)

**Implementation in header:** [mpack-writer.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-201) · [LMX adapter: document.lm2:5472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5472)

Source: [mpack-writer.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-195) · [LMX adapter: document.lm2:5472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5472)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_9b4691253f72c131"></a>
## `mpack_writer_track_push_builder`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `type` | `mpack_type_t` | MessagePack container or payload type whose open/close state is tracked. † |

```c
void mpack_writer_track_push_builder ( mpack_writer_t * writer , mpack_type_t type )
```

**Native result:** `void`.

**Call shape [`mpack_writer_track_push_builder`](../document.lm2#L5467):**

```lm2
document\binary\mpack\mpack_writer_track_push_builder(input_writer input_type)
```

**C implementation:** [mpack-writer.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-45)

**Implementation in header:** [mpack-writer.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-206) · [LMX adapter: document.lm2:5442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5442)

Source: [mpack-writer.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-196) · [LMX adapter: document.lm2:5442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-5442)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)
