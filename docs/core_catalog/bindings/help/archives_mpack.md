# archives:mpack — method reference

Pinned source version: `v1.1.1`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_fc6b05a21c9a44cf"></a>
## `mpack_assert_fail`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `message` | `const_char_ptr` | Diagnostic message explaining the failed assertion or debug break. † |

```c
void mpack_assert_fail ( const char * message )
```

Implement this and define `MPACK_CUSTOM_ASSERT` to use a custom assertion function.

This function should not return. If it does, MPack will `abort`().

If you use C++, make sure you include `mpack.h` where you define
this to get the correct linkage (or define it  extern "C" .)

Asserts are only used when `MPACK_DEBUG` is enabled, and can be
triggered by bugs in MPack or bugs due to incorrect usage of MPack.

**Native result:** `void`.

**Call shape [`mpack_assert_fail`](../document.lm2#L2584):**

```lm2
document\binary\mpack\mpack_assert_fail(input_message)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-platform.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-59)

Source: [mpack-platform.h:891](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L891) · [mpack-platform.h:903](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L903)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_259c0718e55d36e3"></a>
## `mpack_break_hit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `message` | `const_char_ptr` | Diagnostic message explaining the failed assertion or debug break. † |

```c
void mpack_break_hit ( const char * message )
```

If we have a custom assert handler, break wraps it by default. This allows users of MPack to only implement mpack_assert_fail() without having to worry about the difference between assert and break.

MPACK_CUSTOM_BREAK is available to define a separate break handler
(which is needed by the unit test suite), but this is not offered in
mpack-config.h for simplicity.

**Native result:** `void`.

**Call shape [`mpack_break_hit`](../document.lm2#L2591):**

```lm2
document\binary\mpack\mpack_break_hit(input_message)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [mpack-platform.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-112) · [mpack-platform.c:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-116)

Source: [mpack-platform.c:103](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.c#L103) · [mpack-platform.h:1699](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1699)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_dd858b6825ec94b2"></a>
## `mpack_break_hit_format`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `format` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
void mpack_break_hit_format ( const char * format , ... )
```

**Native result:** `void`.

**Call form `mpack_break_hit_format`:** variadic arguments require a finite typed specialization

**C implementation:** [mpack-platform.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-47)

Source: [mpack-platform.h:1701](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1701)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_7f5fd06cbe309516"></a>
## `mpack_build_array`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@struct_mpack_writer_t` | MessagePack writer and its encoding state. † |

```c
void mpack_build_array ( struct mpack_writer_t * writer )
```

Starts building an array.

Elements must follow, and mpack_complete_array() must be called when done. The
number of elements is determined automatically.

If you know ahead of time the number of elements in the array, it is more
efficient to call mpack_start_array() instead, even if you are already
within another open build.

Builder containers can be nested within normal (known size) containers and
vice versa. You can call mpack_build_array(), then mpack_start_array()
inside it, then mpack_build_array() inside that, and so forth.

**Native result:** `void`.

see: mpack_complete_array() to complete this array
see: mpack_start_array() if you already know the size of the array
see: mpack_build_map() for implementation details

**Call shape [`mpack_build_array`](../document.lm2#L6844):**

```lm2
document\binary\mpack\mpack_build_array(input_writer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:1815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1815)

Source: [mpack-writer.h:763](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L763) · [mpack-writer.h:781](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L781)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_67770a2733cdbc24"></a>
## `mpack_build_map`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@struct_mpack_writer_t` | MessagePack writer and its encoding state. † |

```c
void mpack_build_map ( struct mpack_writer_t * writer )
```

Starts building a map.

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

**Native result:** `void`.

note: When an array or map starts being built, nothing will be flushed
until it is completed. If you are building a large message that
does not fit in the output stream, you won't get an error about it
until everything is written.

see: mpack_complete_map() to complete this map
see: mpack_start_map() if you already know the size of the map

**Call shape [`mpack_build_map`](../document.lm2#L6850):**

```lm2
document\binary\mpack\mpack_build_map(input_writer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:1811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1811)

Source: [mpack-writer.h:783](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L783) · [mpack-writer.h:821](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L821)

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

**Call shape [`mpack_builder_compound_pop`](../document.lm2#L6775):**

```lm2
document\binary\mpack\mpack_builder_compound_pop(input_writer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-writer.h:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-719)

Source: [mpack-writer.h:719](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L719)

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

**Call shape [`mpack_builder_compound_push`](../document.lm2#L6780):**

```lm2
document\binary\mpack\mpack_builder_compound_push(input_writer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-writer.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-708)

Source: [mpack-writer.h:708](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L708)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2f54a3195e816cc1"></a>
## `mpack_complete_array`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@struct_mpack_writer_t` | MessagePack writer and its encoding state. † |

```c
void mpack_complete_array ( struct mpack_writer_t * writer )
```

Completes an array being built.

**Native result:** `void`.

see: mpack_build_array()

**Call shape [`mpack_complete_array`](../document.lm2#L6856):**

```lm2
document\binary\mpack\mpack_complete_array(input_writer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:1823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1823)

Source: [mpack-writer.h:823](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L823) · [mpack-writer.h:828](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L828)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2e869dc675c38adb"></a>
## `mpack_complete_map`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@struct_mpack_writer_t` | MessagePack writer and its encoding state. † |

```c
void mpack_complete_map ( struct mpack_writer_t * writer )
```

Completes a map being built.

**Native result:** `void`.

see: mpack_build_map()

**Call shape [`mpack_complete_map`](../document.lm2#L6862):**

```lm2
document\binary\mpack\mpack_complete_map(input_writer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:1819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1819)

Source: [mpack-writer.h:830](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L830) · [mpack-writer.h:835](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L835)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_46747a9af8028c51"></a>
## `mpack_discard`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

```c
void mpack_discard ( mpack_reader_t * reader )
```

Reads and discards the next object. This will read and discard all contained data as well if it is a compound type.

**Native result:** `void`.

**Call shape [`mpack_discard`](../document.lm2#L6477):**

```lm2
document\binary\mpack\mpack_discard(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-reader.c:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-991)

Source: [mpack-reader.h:813](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L813) · [mpack-reader.h:817](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L817)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_b5547c56cca24bd5"></a>
## `mpack_done_array`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

```c
MPACK_INLINE void mpack_done_array ( mpack_reader_t * reader )
```

Finishes reading an array.

This will track reads to ensure that the correct number of elements are read.

**Native result:** `void`.

**Call shape [`mpack_done_array`](../document.lm2#L6483):**

```lm2
document\binary\mpack\mpack_done_array(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-reader.h:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-761)

Source: [mpack-reader.h:756](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L756) · [mpack-reader.h:761](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L761)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_76e486aef97526b1"></a>
## `mpack_done_bin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

```c
MPACK_INLINE void mpack_done_bin ( mpack_reader_t * reader )
```

mpack_done_bin(mpack_reader_t* reader)

Finishes reading a binary data blob.

This will track reads to ensure that the correct number of bytes are read.

**Native result:** `void`.

**Call shape [`mpack_done_bin`](../document.lm2#L6489):**

```lm2
document\binary\mpack\mpack_done_bin(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-reader.h:794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-794)

Source: [mpack-reader.h:787](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L787) · [mpack-reader.h:794](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L794)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_d9269ae8662241ac"></a>
## `mpack_done_ext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

```c
MPACK_INLINE void mpack_done_ext ( mpack_reader_t * reader )
```

mpack_done_ext(mpack_reader_t* reader)

Finishes reading an extended type binary data blob.

This will track reads to ensure that the correct number of bytes are read.

**Native result:** `void`.

note: This requires `MPACK_EXTENSIONS`.

**Call shape [`mpack_done_ext`](../document.lm2#L6495):**

```lm2
document\binary\mpack\mpack_done_ext(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-reader.h:808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-808)

Source: [mpack-reader.h:799](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L799) · [mpack-reader.h:808](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L808)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_aa81a29cab74ad25"></a>
## `mpack_done_map`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

```c
MPACK_INLINE void mpack_done_map ( mpack_reader_t * reader )
```

mpack_done_map(mpack_reader_t* reader)

Finishes reading a map.

This will track reads to ensure that the correct number of elements are read.

**Native result:** `void`.

**Call shape [`mpack_done_map`](../document.lm2#L6501):**

```lm2
document\binary\mpack\mpack_done_map(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-reader.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-772)

Source: [mpack-reader.h:765](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L765) · [mpack-reader.h:772](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L772)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_8d5c5547070ece5b"></a>
## `mpack_done_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

```c
MPACK_INLINE void mpack_done_str ( mpack_reader_t * reader )
```

mpack_done_str(mpack_reader_t* reader)

Finishes reading a string.

This will track reads to ensure that the correct number of bytes are read.

**Native result:** `void`.

**Call shape [`mpack_done_str`](../document.lm2#L6507):**

```lm2
document\binary\mpack\mpack_done_str(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-reader.h:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-783)

Source: [mpack-reader.h:776](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L776) · [mpack-reader.h:783](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L783)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_90826e0023519bcc"></a>
## `mpack_done_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `type` | `mpack_type_t` | MessagePack container or payload type whose open/close state is tracked. † |

```c
void mpack_done_type ( mpack_reader_t * reader , mpack_type_t type )
```

Finishes reading the given type.

This will track reads to ensure that the correct number of elements
or bytes are read.

**Native result:** `void`.

**Call shape [`mpack_done_type`](../document.lm2#L3887):**

```lm2
document\binary\mpack\mpack_done_type(input_reader input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-reader.c:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-1082)

**Implementation in header:** [mpack-reader.h:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-750)

Source: [mpack-reader.h:742](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L742) · [mpack-reader.h:748](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L748)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_f23c0e829806d130"></a>
## `mpack_error_to_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `error` | `mpack_error_t` | MPack error code to describe or record in the object's error state. † |

**LMX result type:** `const_char_ptr`.

```c
const char * mpack_error_to_string ( mpack_error_t error )
```

Converts an MPack error to a string. This function returns an empty string when MPACK_DEBUG is not set.

**Native result:** `const char *`.

**Call shape [`mpack_error_to_string`](../document.lm2#L5545):**

```lm2
document\binary\mpack\mpack_error_to_string(input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-common.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-28)

Source: [mpack-common.h:174](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L174) · [mpack-common.h:178](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L178)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_error_to_string](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L178)


<a id="method-capi_9f6760b4349cb649"></a>
## `mpack_expect_array`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `uint32_t`.

```c
uint32_t mpack_expect_array ( mpack_reader_t * reader )
```

Reads the start of an array, returning its element count.

A number of values follow equal to the element count of the array.
mpack_done_array() must be called once all elements have been read.

**Native result:** `uint32_t`.

warning: This call is dangerous! It does not have a size limit, and it
does not have any way of checking whether there is enough data in the
message (since the data could be coming from a stream.) When looping
through the array's contents, you must check for errors on each iteration
of the loop. Otherwise an attacker could craft a message declaring an array
of a billion elements which would throw your parsing code into an
infinite loop! You should strongly consider using mpack_expect_array_max()
with a safe maximum size instead.

**Call shape [`mpack_expect_array`](../document.lm2#L6411):**

```lm2
document\binary\mpack\mpack_expect_array(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-411)

Source: [mpack-expect.h:758](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L758) · [mpack-expect.h:773](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L773)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_array](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L773)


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

**Call shape [`mpack_expect_array_alloc_impl`](../document.lm2#L4366):**

```lm2
document\binary\mpack\mpack_expect_array_alloc_impl(input_reader input_element_size input_max_count input_out_count input_allow_nil)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-454)

Source: [mpack-expect.h:912](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L912) · [mpack-expect.h:914](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L914)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_array_alloc_impl](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L914)


<a id="method-capi_d2dfe3f11d0f4cc4"></a>
## `mpack_expect_array_match`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `count` | `uint32_t` | Number of array elements declared or required for this MessagePack container. † |

```c
void mpack_expect_array_match ( mpack_reader_t * reader , uint32_t count )
```

Reads the start of an array of the exact size given.

A number of values follow equal to the element count of the array.
mpack_done_array() must be called once all elements have been read.

mpack_error_type if the value is not an array or if its size does
not match the given count.

**Native result:** `void`.

**Call shape [`mpack_expect_array_match`](../document.lm2#L4419):**

```lm2
document\binary\mpack\mpack_expect_array_match(input_reader input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-419)

Source: [mpack-expect.h:805](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L805) · [mpack-expect.h:814](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L814)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_array_match](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L814)


<a id="method-capi_6da1293e72cb83a7"></a>
## `mpack_expect_array_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `max_count` | `uint32_t` | Largest accepted number of array elements. † |

**LMX result type:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_expect_array_max ( mpack_reader_t * reader , uint32_t max_count )
```

Reads the start of an array with a number of elements at most `max_count`, returning its element count.

A number of values follow equal to the element count of the array.
mpack_done_array() must be called once all elements have been read.

Zero is returned if an error occurs.

mpack_error_type if the value is not an array or if its size is
greater than max_count.

**Native result:** `uint32_t`.

**Call shape [`mpack_expect_array_max`](../document.lm2#L4453):**

```lm2
document\binary\mpack\mpack_expect_array_max(input_reader input_max_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-expect.h:801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-801)

Source: [mpack-expect.h:789](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L789) · [mpack-expect.h:801](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L801)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_array_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L801)


<a id="method-capi_fb47e23f4183e06d"></a>
## `mpack_expect_array_max_or_nil`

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

Reads a nil node or the start of an array with a number of elements at most max_count, returning whether an array was read and placing its number of key/value pairs in count.

If an array was read, a number of values follow equal to the element count
of the array. `mpack_done_array`() should also be called once all elements
have been read (only if an array was read.)

mpack_error_type if the value is not a nil or array.

**Result:** `true` if an array was read successfully; `false` if nil was read
or an error occurred.

**Call shape [`mpack_expect_array_max_or_nil`](../document.lm2#L4509):**

```lm2
document\binary\mpack\mpack_expect_array_max_or_nil(input_reader input_max_count input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-441)

Source: [mpack-expect.h:839](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L839) · [mpack-expect.h:852](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L852)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_array_max_or_nil](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L852)


<a id="method-capi_1e82a50ef8dea3e4"></a>
## `mpack_expect_array_or_nil`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `count` | `@uint32_t` | Receives the decoded number of array elements; the nil variant reports no container contents. † |

**LMX result type:** `native_bool`.

```c
bool mpack_expect_array_or_nil ( mpack_reader_t * reader , uint32_t * count )
```

Reads a nil node or the start of an array, returning whether an array was read and placing its number of elements in count.

If an array was read, a number of values follow equal to the element count
of the array. `mpack_done_array`() should also be called once all elements
have been read (only if an array was read.)

mpack_error_type if the value is not a nil or array.

**Result:** `true` if an array was read successfully; `false` if nil was read
or an error occurred.

warning: This call is dangerous! It does not have a size limit, and it
does not have any way of checking whether there is enough data in the
message (since the data could be coming from a stream.) When looping
through the array's contents, you must check for errors on each iteration
of the loop. Otherwise an attacker could craft a message declaring an array
of a billion elements which would throw your parsing code into an
infinite loop! You should strongly consider using mpack_expect_array_max_or_nil()
with a safe maximum size instead.

**Call shape [`mpack_expect_array_or_nil`](../document.lm2#L4183):**

```lm2
document\binary\mpack\mpack_expect_array_or_nil(input_reader input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-424)

Source: [mpack-expect.h:816](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L816) · [mpack-expect.h:837](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L837)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_array_or_nil](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L837)


<a id="method-capi_5c3868ed453f38fb"></a>
## `mpack_expect_array_range`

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

Reads the start of an array with a number of elements in the given range, returning its element count.

A number of values follow equal to the element count of the array.
mpack_done_array() must be called once all elements have been read.

min_count is returned if an error occurs.

mpack_error_type if the value is not an array or if its size does
not fall within the given range.

**Native result:** `uint32_t`.

**Call shape [`mpack_expect_array_range`](../document.lm2#L4534):**

```lm2
document\binary\mpack\mpack_expect_array_range(input_reader input_min_count input_max_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-304)

Source: [mpack-expect.h:775](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L775) · [mpack-expect.h:787](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L787)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_array_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L787)


<a id="method-capi_61ba915b28277fbb"></a>
## `mpack_expect_bin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `uint32_t`.

```c
uint32_t mpack_expect_bin ( mpack_reader_t * reader )
```

Reads the start of a binary blob, returning its size in bytes.

The bytes follow and must be read separately with mpack_read_bytes()
or mpack_read_bytes_inplace(). `mpack_done_bin`() must be called
once all bytes have been read.

mpack_error_type is raised if the value is not a binary blob.

**Native result:** `uint32_t`.

**Call shape [`mpack_expect_bin`](../document.lm2#L6417):**

```lm2
document\binary\mpack\mpack_expect_bin(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-555)

Source: [mpack-expect.h:1093](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1093) · [mpack-expect.h:1102](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1102)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_bin](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1102)


<a id="method-capi_4bec8d8708d6a29a"></a>
## `mpack_expect_bin_alloc`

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

Reads a binary blob with the given total maximum size, allocating storage for it.

**Native result:** `char *`.

**Call shape [`mpack_expect_bin_alloc`](../document.lm2#L4348):**

```lm2
document\binary\mpack\mpack_expect_bin_alloc(input_reader input_maxsize input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-717)

Source: [mpack-expect.h:1161](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1161) · [mpack-expect.h:1164](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1164)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_bin_alloc](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1164)


<a id="method-capi_80f6b11f7740e8a4"></a>
## `mpack_expect_bin_buf`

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

Reads a binary blob into the given buffer, returning its size in bytes.

For compatibility, this will accept if the underlying type is string or
binary (since in MessagePack 1.0, strings and binary data were combined
under the "raw" type which became string in 1.1.)

**Native result:** `size_t`.

**Call shape [`mpack_expect_bin_buf`](../document.lm2#L3968):**

```lm2
document\binary\mpack\mpack_expect_bin_buf(input_reader input_buf input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-563)

Source: [mpack-expect.h:1140](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1140) · [mpack-expect.h:1147](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1147)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_bin_buf](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1147)


<a id="method-capi_9df0f8b5a44253a4"></a>
## `mpack_expect_bin_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `maxsize` | `uint32_t` | Maximum permitted payload or allocated string size in bytes; C-string allocation includes the terminating zero. † |

**LMX result type:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_expect_bin_max ( mpack_reader_t * reader , uint32_t maxsize )
```

Reads the start of a binary blob, raising an error if its length is not at most the given number of bytes.

The bytes follow and must be read separately with mpack_read_bytes()
or mpack_read_bytes_inplace(). `mpack_done_bin`() must be called
once all bytes have been read.

mpack_error_type is raised if the value is not a binary blob or if its
length does not match.

**Native result:** `uint32_t`.

**Call shape [`mpack_expect_bin_max`](../document.lm2#L4484):**

```lm2
document\binary\mpack\mpack_expect_bin_max(input_reader input_maxsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-expect.h:1115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1115)

Source: [mpack-expect.h:1104](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1104) · [mpack-expect.h:1115](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1115)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_bin_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1115)


<a id="method-capi_cda85440eb3820c2"></a>
## `mpack_expect_bin_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `count` | `uint32_t` | Required exact payload length in bytes. † |

```c
MPACK_INLINE void mpack_expect_bin_size ( mpack_reader_t * reader , uint32_t count )
```

Reads the start of a binary blob, raising an error if its length is not exactly the given number of bytes.

The bytes follow and must be read separately with mpack_read_bytes()
or mpack_read_bytes_inplace(). `mpack_done_bin`() must be called
once all bytes have been read.

mpack_error_type if the value is not a binary blob or if its size
does not match.

**Native result:** `void`.

**Call shape [`mpack_expect_bin_size`](../document.lm2#L4426):**

```lm2
document\binary\mpack\mpack_expect_bin_size(input_reader input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-expect.h:1135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1135)

Source: [mpack-expect.h:1124](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1124) · [mpack-expect.h:1135](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1135)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_bin_size](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1135)


<a id="method-capi_0d3fce4a8d03949e"></a>
## `mpack_expect_bin_size_buf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `buf` | `@char` | Destination for decoded payload bytes; C-string variants append a terminating zero. † |
| `size` | `uint32_t` | Required exact length of the binary payload, in bytes, also the number of bytes written to buf. † |

```c
void mpack_expect_bin_size_buf ( mpack_reader_t * reader , char * buf , uint32_t size )
```

Reads a binary blob with the exact given size into the given buffer.

For compatibility, this will accept if the underlying type is string or
binary (since in MessagePack 1.0, strings and binary data were combined
under the "raw" type which became string in 1.1.)

mpack_error_type if the value is not a binary blob or if its size
does not match.

**Native result:** `void`.

**Call shape [`mpack_expect_bin_size_buf`](../document.lm2#L4090):**

```lm2
document\binary\mpack\mpack_expect_bin_size_buf(input_reader input_buf input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-580)

Source: [mpack-expect.h:1149](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1149) · [mpack-expect.h:1159](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1159)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_bin_size_buf](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1159)


<a id="method-capi_f7b8a7cc8e78cdb5"></a>
## `mpack_expect_bool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `native_bool`.

```c
bool mpack_expect_bool ( mpack_reader_t * reader )
```

Reads a boolean.

**Native result:** `bool`.

note: Integers will raise mpack_error_type; the value must be strictly a boolean.

**Call shape [`mpack_expect_bool`](../document.lm2#L6371):**

```lm2
document\binary\mpack\mpack_expect_bool(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-327)

Source: [mpack-expect.h:580](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L580) · [mpack-expect.h:585](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L585)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_bool](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L585)


<a id="method-capi_091135d7919d9047"></a>
## `mpack_expect_cstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `buf` | `@char` | Destination for decoded payload bytes; C-string variants append a terminating zero. † |
| `size` | `size_t` | Capacity of the destination buffer in bytes; C-string variants reserve room for the terminating zero. † |

```c
void mpack_expect_cstr ( mpack_reader_t * reader , char * buf , size_t size )
```

Reads a string into the given buffer, ensures it has no null bytes, and adds a null-terminator at the end.

Raises mpack_error_too_big if there is not enough room for the string and null-terminator.
Raises mpack_error_type if the value is not a string or contains a null byte.

**Native result:** `void`.

**Call shape [`mpack_expect_cstr`](../document.lm2#L3981):**

```lm2
document\binary\mpack\mpack_expect_cstr(input_reader input_buf input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-620)

Source: [mpack-expect.h:1010](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1010) · [mpack-expect.h:1017](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1017)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_cstr](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1017)


<a id="method-capi_41830da222113804"></a>
## `mpack_expect_cstr_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `maxsize` | `size_t` | Maximum permitted payload or allocated string size in bytes; C-string allocation includes the terminating zero. † |

**LMX result type:** `@char`.

```c
char * mpack_expect_cstr_alloc ( mpack_reader_t * reader , size_t maxsize )
```

Reads a string with the given total maximum size (including space for a null-terminator), allocates storage for it, ensures it has no null-bytes, and adds a null-terminator at the end. You assume ownership of the returned pointer if reading succeeds.

The allocated string must be freed with MPACK_FREE() (or simply free()
if MPack's allocator hasn't been customized.)

mpack_error_too_big If the string plus null-terminator is larger than the given maxsize.
mpack_error_type If the value is not a string or contains a null byte.

**Native result:** `char *`.

**Call shape [`mpack_expect_cstr_alloc`](../document.lm2#L4296):**

```lm2
document\binary\mpack\mpack_expect_cstr_alloc(input_reader input_maxsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-661)

Source: [mpack-expect.h:1033](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1033) · [mpack-expect.h:1045](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1045)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_cstr_alloc](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1045)


<a id="method-capi_0bd03dc4b30e7eec"></a>
## `mpack_expect_cstr_match`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `cstr` | `const_char_ptr` | Character data processed by this text operation. † |

```c
MPACK_INLINE void mpack_expect_cstr_match ( mpack_reader_t * reader , const char * cstr )
```

Reads a string, ensuring it exactly matches the given null-terminated string.

Remember that maps are unordered in JSON. Don't use this for map keys
unless the map has only a single key!

**Native result:** `void`.

**Call shape [`mpack_expect_cstr_match`](../document.lm2#L3495):**

```lm2
document\binary\mpack\mpack_expect_cstr_match(input_reader input_cstr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-expect.h:1079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1079)

Source: [mpack-expect.h:1072](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1072) · [mpack-expect.h:1079](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1079)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_cstr_match](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1079)


<a id="method-capi_0c1f15de022dd6ca"></a>
## `mpack_expect_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `double`.

```c
double mpack_expect_double ( mpack_reader_t * reader )
```

Reads a number, returning the value as a double. The underlying value can be an integer, float or double; the value is converted to a double.

mpack_error_type if the underlying value is not a float, double or integer.

**Native result:** `double`.

note: Reading a very large integer with this function can incur a
loss of precision.

**Call shape [`mpack_expect_double`](../document.lm2#L6227):**

```lm2
document\binary\mpack\mpack_expect_double(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-202)

Source: [mpack-expect.h:163](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L163) · [mpack-expect.h:172](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L172)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_double](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L172)


<a id="method-capi_014fbbff67a8ec84"></a>
## `mpack_expect_double_range`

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

Reads a number, ensuring that it falls within the given range and returning the value as a double. The underlying value can be an integer, float or double; the value is converted to a double.

mpack_error_type if the underlying value is not a float, double or integer.

**Native result:** `double`.

note: Reading a very large integer with this function can incur a
loss of precision.

**Call shape [`mpack_expect_double_range`](../document.lm2#L3615):**

```lm2
document\binary\mpack\mpack_expect_double_range(input_reader input_min_value input_max_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-300)

Source: [mpack-expect.h:475](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L475) · [mpack-expect.h:485](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L485)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_double_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L485)


<a id="method-capi_3d75b5d0d87914cc"></a>
## `mpack_expect_double_strict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `double`.

```c
double mpack_expect_double_strict ( mpack_reader_t * reader )
```

Reads a double. The underlying value must be a float or double, not an integer. This ensures no loss of precision can occur.

mpack_error_type if the underlying value is not a float or double.

**Native result:** `double`.

**Call shape [`mpack_expect_double_strict`](../document.lm2#L6234):**

```lm2
document\binary\mpack\mpack_expect_double_strict(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-228)

Source: [mpack-expect.h:186](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L186) · [mpack-expect.h:192](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L192)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_double_strict](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L192)


<a id="method-capi_a7aff0bee924c185"></a>
## `mpack_expect_enum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | The reader |
| `strings` | `const_char_ptr_array_parameter` | An array of expected strings of length count |
| `count` | `size_t` | The number of strings |

**LMX result type:** `size_t`.

```c
size_t mpack_expect_enum ( mpack_reader_t * reader , const char * strings [ ] , size_t count )
```

Expects a string matching one of the strings in the given array, returning its array index.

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

**Result:** The index of the matched string, or `count` in case of error

**Upstream example:**

```c
typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
const char* fruits[] = {"apple", "banana", "orange"};

fruit_t fruit = (fruit_t)mpack_expect_enum(reader, fruits, COUNT);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`mpack_expect_enum`](../document.lm2#L3547):**

```lm2
document\binary\mpack\mpack_expect_enum(input_reader input_strings input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-771)

Source: [mpack-expect.h:1349](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1349) · [mpack-expect.h:1381](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1381)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_enum](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1381)


<a id="method-capi_d666452d7ad60b87"></a>
## `mpack_expect_enum_optional`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | The reader |
| `strings` | `const_char_ptr_array_parameter` | An array of expected strings of length count |
| `count` | `size_t` | The number of strings |

**LMX result type:** `size_t`.

```c
size_t mpack_expect_enum_optional ( mpack_reader_t * reader , const char * strings [ ] , size_t count )
```

Expects a string matching one of the strings in the given array returning its array index, or `count` if no strings match.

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

**Result:** The index of the matched string, or `count` if it does not
match or an error occurs

**Upstream example:**

```c
typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
const char* fruits[] = {"apple", "banana", "orange"};

fruit_t fruit = (fruit_t)mpack_expect_enum_optional(reader, fruits, COUNT);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`mpack_expect_enum_optional`](../document.lm2#L3557):**

```lm2
document\binary\mpack\mpack_expect_enum_optional(input_reader input_strings input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-794)

Source: [mpack-expect.h:1383](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1383) · [mpack-expect.h:1416](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1416)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_enum_optional](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1416)


<a id="method-capi_a8726fbcbe222ffa"></a>
## `mpack_expect_ext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `type` | `@int8_t` | Receives the signed MessagePack extension type identifier. † |

**LMX result type:** `uint32_t`.

```c
uint32_t mpack_expect_ext ( mpack_reader_t * reader , int8_t * type )
```

Reads the start of an extension blob, returning its size in bytes and placing the type into `type.`

The bytes follow and must be read separately with mpack_read_bytes()
or mpack_read_bytes_inplace(). `mpack_done_ext`() must be called
once all bytes have been read.

type will be a user-defined type in the range [0,127] or a reserved type
in the range [-128,-2].

mpack_error_type is raised if the value is not an extension blob. The @p
type value is zero if an error occurs.

**Native result:** `uint32_t`.

note: This cannot be used to match a timestamp. `mpack_error_type` will
be flagged if the value is a timestamp. Use mpack_expect_timestamp() or
mpack_expect_timestamp_truncate() instead.

note: This requires `MPACK_EXTENSIONS`.

warning: Be careful when using reserved types. They may no longer be ext
types in the future, and previously valid data containing reserved types may
become invalid in the future.

**Call shape [`mpack_expect_ext`](../document.lm2#L4103):**

```lm2
document\binary\mpack\mpack_expect_ext(input_reader input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-588)

Source: [mpack-expect.h:1176](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1176) · [mpack-expect.h:1200](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1200)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_ext](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1200)


<a id="method-capi_4361cac24b2e205b"></a>
## `mpack_expect_ext_alloc`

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

Reads an extension blob with the given total maximum size, allocating storage for it, and placing the type into `type.`

mpack_error_type is raised if the value is not an extension blob or if its
length does not match. The `type` value is zero if an error is raised.

type will be a user-defined type in the range [0,127] or a reserved type
in the range [-128,-2].

**Native result:** `char *`.

note: This cannot be used to match a timestamp. `mpack_error_type` will
be flagged if the value is a timestamp. Use mpack_expect_timestamp() or
mpack_expect_timestamp_truncate() instead.

warning: Be careful when using reserved types. They may no longer be ext
types in the future, and previously valid data containing reserved types may
become invalid in the future.

note: This requires `MPACK_EXTENSIONS` and `MPACK_MALLOC`.

see: mpack_expect_ext()

**Call shape [`mpack_expect_ext_alloc`](../document.lm2#L4138):**

```lm2
document\binary\mpack\mpack_expect_ext_alloc(input_reader input_type input_maxsize input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-743)

Source: [mpack-expect.h:1296](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1296) · [mpack-expect.h:1318](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1318)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_ext_alloc](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1318)


<a id="method-capi_fc65c45bc0a16276"></a>
## `mpack_expect_ext_buf`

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

Reads an extension blob into the given buffer, returning its size in bytes and placing the type into `type.`

mpack_error_type is raised if the value is not an extension blob or if its
length does not match. The `type` value is zero if an error is raised.

type will be a user-defined type in the range [0,127] or a reserved type
in the range [-128,-2].

**Native result:** `size_t`.

note: This cannot be used to match a timestamp. `mpack_error_type` will
be flagged if the value is a timestamp. Use mpack_expect_timestamp() or
mpack_expect_timestamp_truncate() instead.

warning: Be careful when using reserved types. They may no longer be ext
types in the future, and previously valid data containing reserved types may
become invalid in the future.

note: This requires `MPACK_EXTENSIONS`.

see: mpack_expect_ext()

**Call shape [`mpack_expect_ext_buf`](../document.lm2#L4120):**

```lm2
document\binary\mpack\mpack_expect_ext_buf(input_reader input_type input_buf input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-599)

Source: [mpack-expect.h:1270](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1270) · [mpack-expect.h:1292](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1292)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_ext_buf](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1292)


<a id="method-capi_48979184e1fc201f"></a>
## `mpack_expect_ext_max`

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

Reads the start of an extension blob, raising an error if its length is not at most the given number of bytes and placing the type into `type.`

The bytes follow and must be read separately with mpack_read_bytes()
or mpack_read_bytes_inplace(). `mpack_done_ext`() must be called
once all bytes have been read.

mpack_error_type is raised if the value is not an extension blob or if its
length does not match. The `type` value is zero if an error is raised.

type will be a user-defined type in the range [0,127] or a reserved type
in the range [-128,-2].

**Native result:** `uint32_t`.

note: This cannot be used to match a timestamp. `mpack_error_type` will
be flagged if the value is a timestamp. Use mpack_expect_timestamp() or
mpack_expect_timestamp_truncate() instead.

note: This requires `MPACK_EXTENSIONS`.

warning: Be careful when using reserved types. They may no longer be ext
types in the future, and previously valid data containing reserved types may
become invalid in the future.

see: mpack_expect_ext()

**Call shape [`mpack_expect_ext_max`](../document.lm2#L4168):**

```lm2
document\binary\mpack\mpack_expect_ext_max(input_reader input_type input_maxsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-expect.h:1228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1228)

Source: [mpack-expect.h:1202](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1202) · [mpack-expect.h:1228](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1228)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_ext_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1228)


<a id="method-capi_35c52940cbb864c7"></a>
## `mpack_expect_ext_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `type` | `@int8_t` | Receives the signed MessagePack extension type identifier. † |
| `count` | `uint32_t` | Required exact payload length in bytes. † |

```c
MPACK_INLINE void mpack_expect_ext_size ( mpack_reader_t * reader , int8_t * type , uint32_t count )
```

Reads the start of an extension blob, raising an error if its length is not exactly the given number of bytes and placing the type into `type.`

The bytes follow and must be read separately with mpack_read_bytes()
or mpack_read_bytes_inplace(). `mpack_done_ext`() must be called
once all bytes have been read.

mpack_error_type is raised if the value is not an extension blob or if its
length does not match. The `type` value is zero if an error is raised.

type will be a user-defined type in the range [0,127] or a reserved type
in the range [-128,-2].

**Native result:** `void`.

note: This cannot be used to match a timestamp. `mpack_error_type` will
be flagged if the value is a timestamp. Use mpack_expect_timestamp() or
mpack_expect_timestamp_truncate() instead.

note: This requires `MPACK_EXTENSIONS`.

warning: Be careful when using reserved types. They may no longer be ext
types in the future, and previously valid data containing reserved types may
become invalid in the future.

see: mpack_expect_ext()

**Call shape [`mpack_expect_ext_size`](../document.lm2#L4153):**

```lm2
document\binary\mpack\mpack_expect_ext_size(input_reader input_type input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-expect.h:1263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-1263)

Source: [mpack-expect.h:1237](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1237) · [mpack-expect.h:1263](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1263)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_ext_size](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1263)


<a id="method-capi_1463c23e7fbfb69b"></a>
## `mpack_expect_false`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

```c
void mpack_expect_false ( mpack_reader_t * reader )
```

Reads a boolean, raising `mpack_error_type` if its value is not `false.`

**Native result:** `void`.

**Call shape [`mpack_expect_false`](../document.lm2#L6513):**

```lm2
document\binary\mpack\mpack_expect_false(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-339)

Source: [mpack-expect.h:592](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L592) · [mpack-expect.h:595](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L595)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_false](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L595)


<a id="method-capi_5c7c5c8dc24cefdd"></a>
## `mpack_expect_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `float`.

```c
float mpack_expect_float ( mpack_reader_t * reader )
```

Reads a number, returning the value as a float. The underlying value can be an integer, float or double; the value is converted to a float.

mpack_error_type if the underlying value is not a float, double or integer.

**Native result:** `float`.

note: Reading a double or a large integer with this function can incur a
loss of precision.

**Call shape [`mpack_expect_float`](../document.lm2#L6245):**

```lm2
document\binary\mpack\mpack_expect_float(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-179)

Source: [mpack-expect.h:150](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L150) · [mpack-expect.h:159](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L159)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_float](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L159)


<a id="method-capi_037a3434d1c147ad"></a>
## `mpack_expect_float_range`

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

Reads a number, ensuring that it falls within the given range and returning the value as a float. The underlying value can be an integer, float or double; the value is converted to a float.

mpack_error_type if the underlying value is not a float, double or integer.

**Native result:** `float`.

note: Reading a double or a large integer with this function can incur a
loss of precision.

**Call shape [`mpack_expect_float_range`](../document.lm2#L3631):**

```lm2
document\binary\mpack\mpack_expect_float_range(input_reader input_min_value input_max_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-297)

Source: [mpack-expect.h:461](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L461) · [mpack-expect.h:471](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L471)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_float_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L471)


<a id="method-capi_d4af8c0353aa4bdd"></a>
## `mpack_expect_float_strict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `float`.

```c
float mpack_expect_float_strict ( mpack_reader_t * reader )
```

Reads a float. The underlying value must be a float, not a double or an integer. This ensures no loss of precision can occur.

mpack_error_type if the underlying value is not a float.

**Native result:** `float`.

**Call shape [`mpack_expect_float_strict`](../document.lm2#L6252):**

```lm2
document\binary\mpack\mpack_expect_float_strict(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-218)

Source: [mpack-expect.h:176](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L176) · [mpack-expect.h:182](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L182)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_float_strict](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L182)


<a id="method-capi_a3a6feee3452cf2c"></a>
## `mpack_expect_i16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `int16_t`.

```c
int16_t mpack_expect_i16 ( mpack_reader_t * reader )
```

Reads a 16-bit signed integer.

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 16-bit signed int.

Returns zero if an error occurs.

**Native result:** `int16_t`.

**Call shape [`mpack_expect_i16`](../document.lm2#L6272):**

```lm2
document\binary\mpack\mpack_expect_i16(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-140)

Source: [mpack-expect.h:119](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L119) · [mpack-expect.h:127](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L127)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_i16](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L127)


<a id="method-capi_87e689fb634e9887"></a>
## `mpack_expect_i16_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `max_value` | `int16_t` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `int16_t`.

```c
MPACK_INLINE int16_t mpack_expect_i16_max ( mpack_reader_t * reader , int16_t max_value )
```

Reads a 16-bit signed integer, ensuring that it is at least zero and at most `max_value.`

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 16-bit signed int.

Returns 0 if an error occurs.

**Native result:** `int16_t`.

**Call shape [`mpack_expect_i16_max`](../document.lm2#L3657):**

```lm2
document\binary\mpack\mpack_expect_i16_max(input_reader input_max_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-expect.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-418)

Source: [mpack-expect.h:409](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L409) · [mpack-expect.h:418](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L418)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_i16_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L418)


<a id="method-capi_6047ed46ee3f45d2"></a>
## `mpack_expect_i16_range`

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

Reads a 16-bit signed integer, ensuring that it falls within the given range.

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 16-bit signed int.

Returns min_value if an error occurs.

**Native result:** `int16_t`.

**Call shape [`mpack_expect_i16_range`](../document.lm2#L3672):**

```lm2
document\binary\mpack\mpack_expect_i16_range(input_reader input_min_value input_max_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-292)

Source: [mpack-expect.h:350](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L350) · [mpack-expect.h:358](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L358)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_i16_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L358)


<a id="method-capi_bb4ab89d1895a207"></a>
## `mpack_expect_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `int32_t`.

```c
int32_t mpack_expect_i32 ( mpack_reader_t * reader )
```

Reads a 32-bit signed integer.

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 32-bit signed int.

Returns zero if an error occurs.

**Native result:** `int32_t`.

**Call shape [`mpack_expect_i32`](../document.lm2#L6282):**

```lm2
document\binary\mpack\mpack_expect_i32(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-153)

Source: [mpack-expect.h:129](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L129) · [mpack-expect.h:137](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L137)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_i32](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L137)


<a id="method-capi_9d4a18b8308423c7"></a>
## `mpack_expect_i32_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `max_value` | `int32_t` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `int32_t`.

```c
MPACK_INLINE int32_t mpack_expect_i32_max ( mpack_reader_t * reader , int32_t max_value )
```

Reads a 32-bit signed integer, ensuring that it is at least zero and at most `max_value.`

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 32-bit signed int.

Returns 0 if an error occurs.

**Native result:** `int32_t`.

**Call shape [`mpack_expect_i32_max`](../document.lm2#L3685):**

```lm2
document\binary\mpack\mpack_expect_i32_max(input_reader input_max_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-expect.h:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-431)

Source: [mpack-expect.h:422](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L422) · [mpack-expect.h:431](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L431)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_i32_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L431)


<a id="method-capi_667c1e9bbb335a78"></a>
## `mpack_expect_i32_range`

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

Reads a 32-bit signed integer, ensuring that it falls within the given range.

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 32-bit signed int.

Returns min_value if an error occurs.

**Native result:** `int32_t`.

**Call shape [`mpack_expect_i32_range`](../document.lm2#L3700):**

```lm2
document\binary\mpack\mpack_expect_i32_range(input_reader input_min_value input_max_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-293)

Source: [mpack-expect.h:360](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L360) · [mpack-expect.h:368](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L368)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_i32_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L368)


<a id="method-capi_20876c501cd88a1d"></a>
## `mpack_expect_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `int64_t`.

```c
int64_t mpack_expect_i64 ( mpack_reader_t * reader )
```

Reads a 64-bit signed integer.

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 64-bit signed int.

Returns zero if an error occurs.

**Native result:** `int64_t`.

**Call shape [`mpack_expect_i64`](../document.lm2#L6292):**

```lm2
document\binary\mpack\mpack_expect_i64(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-166)

Source: [mpack-expect.h:139](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L139) · [mpack-expect.h:147](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L147)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_i64](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L147)


<a id="method-capi_1570642d089f3d89"></a>
## `mpack_expect_i64_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `max_value` | `int64_t` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `int64_t`.

```c
MPACK_INLINE int64_t mpack_expect_i64_max ( mpack_reader_t * reader , int64_t max_value )
```

Reads a 64-bit signed integer, ensuring that it is at least zero and at most `max_value.`

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 64-bit signed int.

Returns 0 if an error occurs.

**Native result:** `int64_t`.

**Call shape [`mpack_expect_i64_max`](../document.lm2#L3713):**

```lm2
document\binary\mpack\mpack_expect_i64_max(input_reader input_max_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-expect.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-444)

Source: [mpack-expect.h:435](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L435) · [mpack-expect.h:444](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L444)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_i64_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L444)


<a id="method-capi_cb257899bf67ab6f"></a>
## `mpack_expect_i64_range`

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

Reads a 64-bit signed integer, ensuring that it falls within the given range.

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 64-bit signed int.

Returns min_value if an error occurs.

**Native result:** `int64_t`.

**Call shape [`mpack_expect_i64_range`](../document.lm2#L3739):**

```lm2
document\binary\mpack\mpack_expect_i64_range(input_reader input_min_value input_max_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-294)

Source: [mpack-expect.h:370](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L370) · [mpack-expect.h:378](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L378)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_i64_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L378)


<a id="method-capi_506a0204980a8777"></a>
## `mpack_expect_i8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `int8_t`.

```c
int8_t mpack_expect_i8 ( mpack_reader_t * reader )
```

Reads an 8-bit signed integer.

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in an 8-bit signed int.

Returns zero if an error occurs.

**Native result:** `int8_t`.

**Call shape [`mpack_expect_i8`](../document.lm2#L6308):**

```lm2
document\binary\mpack\mpack_expect_i8(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-127)

Source: [mpack-expect.h:109](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L109) · [mpack-expect.h:117](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L117)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_i8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L117)


<a id="method-capi_314b963af18503c1"></a>
## `mpack_expect_i8_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `max_value` | `int8_t` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `int8_t`.

```c
MPACK_INLINE int8_t mpack_expect_i8_max ( mpack_reader_t * reader , int8_t max_value )
```

Reads an 8-bit signed integer, ensuring that it is at least zero and at most `max_value.`

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in an 8-bit signed int.

Returns 0 if an error occurs.

**Native result:** `int8_t`.

**Call shape [`mpack_expect_i8_max`](../document.lm2#L3752):**

```lm2
document\binary\mpack\mpack_expect_i8_max(input_reader input_max_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-expect.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-405)

Source: [mpack-expect.h:396](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L396) · [mpack-expect.h:405](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L405)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_i8_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L405)


<a id="method-capi_5a3e8af6a0752132"></a>
## `mpack_expect_i8_range`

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

Reads an 8-bit signed integer, ensuring that it falls within the given range.

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in an 8-bit signed int.

Returns min_value if an error occurs.

**Native result:** `int8_t`.

**Call shape [`mpack_expect_i8_range`](../document.lm2#L3767):**

```lm2
document\binary\mpack\mpack_expect_i8_range(input_reader input_min_value input_max_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-291)

Source: [mpack-expect.h:340](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L340) · [mpack-expect.h:348](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L348)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_i8_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L348)


<a id="method-capi_f2bf8284f9403728"></a>
## `mpack_expect_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `int`.

```c
MPACK_INLINE int mpack_expect_int ( mpack_reader_t * reader )
```

Reads a signed int.

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a signed int.

Returns zero if an error occurs.

**Native result:** `int`.

**Call shape [`mpack_expect_int`](../document.lm2#L6262):**

```lm2
document\binary\mpack\mpack_expect_int(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-expect.h:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-528)

Source: [mpack-expect.h:520](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L520) · [mpack-expect.h:528](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L528)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_int](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L528)


<a id="method-capi_a081dd9a25a06bbd"></a>
## `mpack_expect_int_match`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `value` | `int64_t` | Scalar value encoded in the MessagePack output. † |

```c
void mpack_expect_int_match ( mpack_reader_t * reader , int64_t value )
```

Reads a signed integer, ensuring that it exactly matches the given value.

mpack_error_type is raised if the value is not representable as a signed
integer or if it does not exactly match the given value.

**Native result:** `void`.

**Call shape [`mpack_expect_int_match`](../document.lm2#L3724):**

```lm2
document\binary\mpack\mpack_expect_int_match(input_reader input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-314)

Source: [mpack-expect.h:558](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L558) · [mpack-expect.h:564](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L564)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_int_match](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L564)


<a id="method-capi_25ec711bdab9964b"></a>
## `mpack_expect_int_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `max_value` | `int` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `int`.

```c
MPACK_INLINE int mpack_expect_int_max ( mpack_reader_t * reader , int max_value )
```

Reads an int, ensuring that it is at least zero and at most `max_value.`

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a signed int.

Returns 0 if an error occurs.

**Native result:** `int`.

**Call shape [`mpack_expect_int_max`](../document.lm2#L3644):**

```lm2
document\binary\mpack\mpack_expect_int_max(input_reader input_max_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-expect.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-456)

Source: [mpack-expect.h:448](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L448) · [mpack-expect.h:456](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L456)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_int_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L456)


<a id="method-capi_00ca852fbe767f76"></a>
## `mpack_expect_int_range`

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

Reads a signed integer, ensuring that it falls within the given range.

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a signed int.

Returns min_value if an error occurs.

**Native result:** `int`.

**Call shape [`mpack_expect_int_range`](../document.lm2#L3782):**

```lm2
document\binary\mpack\mpack_expect_int_range(input_reader input_min_value input_max_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-expect.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-388)

Source: [mpack-expect.h:380](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L380) · [mpack-expect.h:388](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L388)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_int_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L388)


<a id="method-capi_728bef234dd6cd2e"></a>
## `mpack_expect_key_cstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | The reader |
| `keys` | `const_char_ptr_array_parameter` | An array of expected string keys of length count |
| `found` | `native_bool_array_parameter` | An array of bool flags of length count |
| `count` | `size_t` | The number of values in the keys and found arrays |

**LMX result type:** `size_t`.

```c
size_t mpack_expect_key_cstr ( mpack_reader_t * reader , const char * keys [ ] , bool found [ ] , size_t count )
```

Expects a string map key matching one of the strings in the given key list, marking it as found in the given bool array and returning its index.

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

**Native result:** `size_t`.

see: `docs`/expect.md

**Call shape [`mpack_expect_key_cstr`](../document.lm2#L3531):**

```lm2
document\binary\mpack\mpack_expect_key_cstr(input_reader input_keys input_found input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-863)

Source: [mpack-expect.h:1445](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1445) · [mpack-expect.h:1471](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1471)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_key_cstr](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1471)


<a id="method-capi_ffe428eb0d09b6d3"></a>
## `mpack_expect_key_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | The reader |
| `found` | `native_bool_array_parameter` | An array of bool flags of length count |
| `count` | `size_t` | The number of values in the found array, and one more than the maximum allowed key |

**LMX result type:** `size_t`.

```c
size_t mpack_expect_key_uint ( mpack_reader_t * reader , bool found [ ] , size_t count )
```

Expects an unsigned integer map key between 0 and count-1, marking it as found in the given bool array and returning it.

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

**Native result:** `size_t`.

see: `docs`/expect.md

**Call shape [`mpack_expect_key_uint`](../document.lm2#L3903):**

```lm2
document\binary\mpack\mpack_expect_key_uint(input_reader input_found input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-827)

Source: [mpack-expect.h:1418](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1418) · [mpack-expect.h:1443](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1443)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_key_uint](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1443)


<a id="method-capi_2695176d71d17b37"></a>
## `mpack_expect_map`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `uint32_t`.

```c
uint32_t mpack_expect_map ( mpack_reader_t * reader )
```

Reads the start of a map, returning its element count.

A number of values follow equal to twice the element count of the map,
alternating between keys and values. `mpack_done_map`() must be called
once all elements have been read.

mpack_error_type if the value is not a map.

Compound Types

**Native result:** `uint32_t`.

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

**Call shape [`mpack_expect_map`](../document.lm2#L6423):**

```lm2
document\binary\mpack\mpack_expect_map(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-369)

Source: [mpack-expect.c:367](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.c#L367) · [mpack-expect.h:631](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L631) · [mpack-expect.h:653](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L653)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_map](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L653)


<a id="method-capi_ebcda0a4de06fc59"></a>
## `mpack_expect_map_match`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `count` | `uint32_t` | Number of key/value pairs declared or required for this MessagePack container. † |

```c
void mpack_expect_map_match ( mpack_reader_t * reader , uint32_t count )
```

Reads the start of a map of the exact size given.

A number of values follow equal to twice the element count of the map,
alternating between keys and values. `mpack_done_map`() must be called
once all elements have been read.

mpack_error_type if the value is not a map or if its size
does not match the given count.

**Native result:** `void`.

note: Maps in JSON are unordered, so it is recommended not to expect
a specific ordering for your map values in case your data is converted
to/from JSON.

**Call shape [`mpack_expect_map_match`](../document.lm2#L4433):**

```lm2
document\binary\mpack\mpack_expect_map_match(input_reader input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-377)

Source: [mpack-expect.h:695](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L695) · [mpack-expect.h:709](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L709)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_map_match](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L709)


<a id="method-capi_a9c8835183203dd0"></a>
## `mpack_expect_map_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `max_count` | `uint32_t` | Largest accepted number of key/value pairs. † |

**LMX result type:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_expect_map_max ( mpack_reader_t * reader , uint32_t max_count )
```

Reads the start of a map with a number of elements at most `max_count`, returning its element count.

A number of values follow equal to twice the element count of the map,
alternating between keys and values. `mpack_done_map`() must be called
once all elements have been read.

mpack_error_type if the value is not a map or if its size is
greater than max_count.

**Native result:** `uint32_t`.

note: Maps in JSON are unordered, so it is recommended not to expect
a specific ordering for your map values in case your data is converted
to/from JSON.

Zero is returned if an error occurs.

**Call shape [`mpack_expect_map_max`](../document.lm2#L4460):**

```lm2
document\binary\mpack\mpack_expect_map_max(input_reader input_max_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-expect.h:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-691)

Source: [mpack-expect.h:674](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L674) · [mpack-expect.h:691](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L691)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_map_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L691)


<a id="method-capi_83f1122d9b0e9f9f"></a>
## `mpack_expect_map_max_or_nil`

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

Reads a nil node or the start of a map with a number of elements at most max_count, returning whether a map was read and placing its number of key/value pairs in count.

If a map was read, a number of values follow equal to twice the element count
of the map, alternating between keys and values. `mpack_done_map`() should
anlso be called once all elements have been read (only if a map was read.)

mpack_error_type if the value is not a nil or map.

**Result:** `true` if a map was read successfully; `false` if nil was read
or an error occurred.

note: Maps in JSON are unordered, so it is recommended not to expect
a specific ordering for your map values in case your data is converted
to/from JSON. Consider using mpack_expect_key_cstr() or mpack_expect_key_uint()
to switch on the key; see `docs`/expect.md for examples.

**Call shape [`mpack_expect_map_max_or_nil`](../document.lm2#L4519):**

```lm2
document\binary\mpack\mpack_expect_map_max_or_nil(input_reader input_max_count input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-399)

Source: [mpack-expect.h:738](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L738) · [mpack-expect.h:756](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L756)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_map_max_or_nil](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L756)


<a id="method-capi_e6daeed1dae0a129"></a>
## `mpack_expect_map_or_nil`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `count` | `@uint32_t` | Receives the decoded number of key/value pairs; the nil variant reports no container contents. † |

**LMX result type:** `native_bool`.

```c
bool mpack_expect_map_or_nil ( mpack_reader_t * reader , uint32_t * count )
```

Reads a nil node or the start of a map, returning whether a map was read and placing its number of key/value pairs in count.

If a map was read, a number of values follow equal to twice the element count
of the map, alternating between keys and values. `mpack_done_map`() should
also be called once all elements have been read (only if a map was read.)

mpack_error_type if the value is not a nil or map.

**Result:** `true` if a map was read successfully; `false` if nil was read
or an error occurred.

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

**Call shape [`mpack_expect_map_or_nil`](../document.lm2#L4192):**

```lm2
document\binary\mpack\mpack_expect_map_or_nil(input_reader input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-382)

Source: [mpack-expect.h:711](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L711) · [mpack-expect.h:736](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L736)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_map_or_nil](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L736)


<a id="method-capi_fe34f26774ae497e"></a>
## `mpack_expect_map_range`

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

Reads the start of a map with a number of elements in the given range, returning its element count.

A number of values follow equal to twice the element count of the map,
alternating between keys and values. `mpack_done_map`() must be called
once all elements have been read.

mpack_error_type if the value is not a map or if its size does
not fall within the given range.

**Native result:** `uint32_t`.

note: Maps in JSON are unordered, so it is recommended not to expect
a specific ordering for your map values in case your data is converted
to/from JSON.

min_count is returned if an error occurs.

**Call shape [`mpack_expect_map_range`](../document.lm2#L4542):**

```lm2
document\binary\mpack\mpack_expect_map_range(input_reader input_min_count input_max_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-303)

Source: [mpack-expect.h:655](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L655) · [mpack-expect.h:672](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L672)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_map_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L672)


<a id="method-capi_8e8b572be8ba15ca"></a>
## `mpack_expect_nil`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

```c
void mpack_expect_nil ( mpack_reader_t * reader )
```

Reads a nil, raising `mpack_error_type` if the value is not nil.

Other Basic Types

**Native result:** `void`.

**Call shape [`mpack_expect_nil`](../document.lm2#L6519):**

```lm2
document\binary\mpack\mpack_expect_nil(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-322)

Source: [mpack-expect.c:320](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.c#L320) · [mpack-expect.h:575](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L575) · [mpack-expect.h:578](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L578)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_nil](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L578)


<a id="method-capi_2d6645d0c452875a"></a>
## `mpack_expect_raw_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `uint64_t`.

```c
uint64_t mpack_expect_raw_double ( mpack_reader_t * reader )
```

Reads a double as a raw uint64_t. The underlying value must be a double, not a float or an integer.

mpack_error_type if the underlying value is not a double.

**Native result:** `uint64_t`.

**Call shape [`mpack_expect_raw_double`](../document.lm2#L6451):**

```lm2
document\binary\mpack\mpack_expect_raw_double(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-250)

Source: [mpack-expect.h:206](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L206) · [mpack-expect.h:212](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L212)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_raw_double](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L212)


<a id="method-capi_a4c9af48cacde3dd"></a>
## `mpack_expect_raw_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `uint32_t`.

```c
uint32_t mpack_expect_raw_float ( mpack_reader_t * reader )
```

Reads a float as a raw uint32_t. The underlying value must be a float, not a double or an integer.

mpack_error_type if the underlying value is not a float.

**Native result:** `uint32_t`.

**Call shape [`mpack_expect_raw_float`](../document.lm2#L6429):**

```lm2
document\binary\mpack\mpack_expect_raw_float(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-240)

Source: [mpack-expect.h:196](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L196) · [mpack-expect.h:202](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L202)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_raw_float](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L202)


<a id="method-capi_53a88264dfa354b5"></a>
## `mpack_expect_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `uint32_t`.

```c
uint32_t mpack_expect_str ( mpack_reader_t * reader )
```

Reads the start of a string, returning its size in bytes.

The bytes follow and must be read separately with mpack_read_bytes()
or mpack_read_bytes_inplace(). mpack_done_str() must be called
once all bytes have been read.

NUL bytes are allowed in the string, and no encoding checks are done.

mpack_error_type is raised if the value is not a string.

Str, Bin and Ext Functions

**Native result:** `uint32_t`.

**Call shape [`mpack_expect_str`](../document.lm2#L6435):**

```lm2
document\binary\mpack\mpack_expect_str(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-491)

Source: [mpack-expect.c:489](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.c#L489) · [mpack-expect.h:925](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L925) · [mpack-expect.h:936](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L936)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_str](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L936)


<a id="method-capi_af21388162d283a7"></a>
## `mpack_expect_str_buf`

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

Reads a string of at most the given size, writing it into the given buffer and returning its size in bytes.

This does not add a null-terminator! Use mpack_expect_cstr() to
add a null-terminator.

NUL bytes are allowed in the string, and no encoding checks are done.

**Native result:** `size_t`.

**Call shape [`mpack_expect_str_buf`](../document.lm2#L3946):**

```lm2
document\binary\mpack\mpack_expect_str_buf(input_reader input_buf input_bufsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-522)

Source: [mpack-expect.h:938](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L938) · [mpack-expect.h:947](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L947)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_str_buf](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L947)


<a id="method-capi_b74af754eae42b81"></a>
## `mpack_expect_str_length`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `count` | `uint32_t` | Required exact payload length in bytes. † |

```c
MPACK_INLINE void mpack_expect_str_length ( mpack_reader_t * reader , uint32_t count )
```

Reads the start of a string, raising an error if its length is not exactly the given number of bytes (not including any null-terminator.)

The bytes follow and must be read separately with mpack_read_bytes()
or mpack_read_bytes_inplace(). `mpack_done_str`() must be called
once all bytes have been read.

mpack_error_type is raised if the value is not a string or if its
length does not match.

**Native result:** `void`.

**Call shape [`mpack_expect_str_length`](../document.lm2#L4441):**

```lm2
document\binary\mpack\mpack_expect_str_length(input_reader input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-expect.h:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-997)

Source: [mpack-expect.h:986](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L986) · [mpack-expect.h:997](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L997)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_str_length](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L997)


<a id="method-capi_bae4a17def543ac5"></a>
## `mpack_expect_str_match`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `length` | `size_t` | Length of the payload or compared string in bytes, excluding any C-string terminator. † |

```c
void mpack_expect_str_match ( mpack_reader_t * reader , const char * str , size_t length )
```

Reads a string, ensuring it exactly matches the given string.

Remember that maps are unordered in JSON. Don't use this for map keys
unless the map has only a single key!

**Native result:** `void`.

**Call shape [`mpack_expect_str_match`](../document.lm2#L3599):**

```lm2
document\binary\mpack\mpack_expect_str_match(input_reader input_str input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-688)

Source: [mpack-expect.h:1002](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1002) · [mpack-expect.h:1008](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1008)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_str_match](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1008)


<a id="method-capi_566153917c9bf9ac"></a>
## `mpack_expect_str_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `maxsize` | `uint32_t` | Maximum permitted payload or allocated string size in bytes; C-string allocation includes the terminating zero. † |

**LMX result type:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_expect_str_max ( mpack_reader_t * reader , uint32_t maxsize )
```

Reads the start of a string, raising an error if its length is not at most the given number of bytes (not including any null-terminator.)

The bytes follow and must be read separately with mpack_read_bytes()
or mpack_read_bytes_inplace(). `mpack_done_str`() must be called
once all bytes have been read.

mpack_error_type If the value is not a string.
mpack_error_too_big If the string's length in bytes is larger than the given maximum size.

**Native result:** `uint32_t`.

**Call shape [`mpack_expect_str_max`](../document.lm2#L4492):**

```lm2
document\binary\mpack\mpack_expect_str_max(input_reader input_maxsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-expect.h:977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-977)

Source: [mpack-expect.h:966](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L966) · [mpack-expect.h:977](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L977)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_str_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L977)


<a id="method-capi_5fa7a2d8d2b5f434"></a>
## `mpack_expect_tag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `tag` | `mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

```c
void mpack_expect_tag ( mpack_reader_t * reader , mpack_tag_t tag )
```

Reads a MessagePack object header (an MPack tag), expecting it to exactly match the given tag.

If the type is compound (i.e. is a map, array, string, binary or
extension type), additional reads are required to get the contained
data, and the corresponding done function must be called when done.

mpack_error_type if the tag does not match

**Native result:** `void`.

see: mpack_read_bytes()
see: mpack_done_array()
see: mpack_done_map()
see: mpack_done_str()
see: mpack_done_bin()
see: mpack_done_ext()

**Call shape [`mpack_expect_tag`](../document.lm2#L3875):**

```lm2
document\binary\mpack\mpack_expect_tag(input_reader input_tag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-710)

Source: [mpack-expect.h:1330](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1330) · [mpack-expect.h:1347](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1347)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_tag](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1347)


<a id="method-capi_e1b2d28b4599b0a6"></a>
## `mpack_expect_timestamp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `mpack_timestamp_t`.

```c
mpack_timestamp_t mpack_expect_timestamp ( mpack_reader_t * reader )
```

Reads a timestamp.

**Native result:** `mpack_timestamp_t`.

note: This requires `MPACK_EXTENSIONS`.

**Call shape [`mpack_expect_timestamp`](../document.lm2#L6361):**

```lm2
document\binary\mpack\mpack_expect_timestamp(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-345)

Source: [mpack-expect.h:607](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L607) · [mpack-expect.h:612](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L612)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_timestamp](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L612)


<a id="method-capi_3fc710510143c7a5"></a>
## `mpack_expect_timestamp_truncate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `int64_t`.

```c
int64_t mpack_expect_timestamp_truncate ( mpack_reader_t * reader )
```

Reads a timestamp in seconds, truncating the nanoseconds (if any).

**Native result:** `int64_t`.

note: This requires `MPACK_EXTENSIONS`.

**Call shape [`mpack_expect_timestamp_truncate`](../document.lm2#L6298):**

```lm2
document\binary\mpack\mpack_expect_timestamp_truncate(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-361)

Source: [mpack-expect.h:614](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L614) · [mpack-expect.h:619](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L619)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_timestamp_truncate](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L619)


<a id="method-capi_79f2e7587c7af157"></a>
## `mpack_expect_true`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

```c
void mpack_expect_true ( mpack_reader_t * reader )
```

Reads a boolean, raising `mpack_error_type` if its value is not `true.`

**Native result:** `void`.

**Call shape [`mpack_expect_true`](../document.lm2#L6525):**

```lm2
document\binary\mpack\mpack_expect_true(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-334)

Source: [mpack-expect.h:587](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L587) · [mpack-expect.h:590](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L590)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_true](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L590)


<a id="method-capi_09bab1f53ec43ac3"></a>
## `mpack_expect_u16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `uint16_t`.

```c
uint16_t mpack_expect_u16 ( mpack_reader_t * reader )
```

Reads a 16-bit unsigned integer.

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 16-bit unsigned int.

Returns zero if an error occurs.

**Native result:** `uint16_t`.

**Call shape [`mpack_expect_u16`](../document.lm2#L6401):**

```lm2
document\binary\mpack\mpack_expect_u16(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-89)

Source: [mpack-expect.h:79](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L79) · [mpack-expect.h:87](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L87)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_u16](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L87)


<a id="method-capi_47fd46011a639476"></a>
## `mpack_expect_u16_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `max_value` | `uint16_t` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `uint16_t`.

```c
MPACK_INLINE uint16_t mpack_expect_u16_max ( mpack_reader_t * reader , uint16_t max_value )
```

Reads a 16-bit unsigned integer, ensuring that it is at most `max_value.`

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 16-bit unsigned int.

Returns 0 if an error occurs.

**Native result:** `uint16_t`.

**Call shape [`mpack_expect_u16_max`](../document.lm2#L4392):**

```lm2
document\binary\mpack\mpack_expect_u16_max(input_reader input_max_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-expect.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-300)

Source: [mpack-expect.h:292](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L292) · [mpack-expect.h:300](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L300)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_u16_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L300)


<a id="method-capi_4bac13dc6229960b"></a>
## `mpack_expect_u16_range`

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

Reads a 16-bit unsigned integer, ensuring that it falls within the given range.

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 16-bit unsigned int.

Returns min_value if an error occurs.

**Native result:** `uint16_t`.

**Call shape [`mpack_expect_u16_range`](../document.lm2#L4407):**

```lm2
document\binary\mpack\mpack_expect_u16_range(input_reader input_min_value input_max_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-287)

Source: [mpack-expect.h:234](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L234) · [mpack-expect.h:242](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L242)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_u16_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L242)


<a id="method-capi_75d3b006576e23e5"></a>
## `mpack_expect_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `uint32_t`.

```c
uint32_t mpack_expect_u32 ( mpack_reader_t * reader )
```

Reads a 32-bit unsigned integer.

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 32-bit unsigned int.

Returns zero if an error occurs.

**Native result:** `uint32_t`.

**Call shape [`mpack_expect_u32`](../document.lm2#L6441):**

```lm2
document\binary\mpack\mpack_expect_u32(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-102)

Source: [mpack-expect.h:89](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L89) · [mpack-expect.h:97](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L97)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_u32](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L97)


<a id="method-capi_84737ce81f332b69"></a>
## `mpack_expect_u32_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `max_value` | `uint32_t` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_expect_u32_max ( mpack_reader_t * reader , uint32_t max_value )
```

Reads a 32-bit unsigned integer, ensuring that it is at most `max_value.`

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 32-bit unsigned int.

Returns 0 if an error occurs.

**Native result:** `uint32_t`.

**Call shape [`mpack_expect_u32_max`](../document.lm2#L4472):**

```lm2
document\binary\mpack\mpack_expect_u32_max(input_reader input_max_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-expect.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-312)

Source: [mpack-expect.h:304](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L304) · [mpack-expect.h:312](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L312)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_u32_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L312)


<a id="method-capi_f72275830625a29c"></a>
## `mpack_expect_u32_range`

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

Reads a 32-bit unsigned integer, ensuring that it falls within the given range.

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 32-bit unsigned int.

Returns min_value if an error occurs.

**Native result:** `uint32_t`.

**Call shape [`mpack_expect_u32_range`](../document.lm2#L4556):**

```lm2
document\binary\mpack\mpack_expect_u32_range(input_reader input_min_value input_max_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-288)

Source: [mpack-expect.h:244](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L244) · [mpack-expect.h:252](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L252)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_u32_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L252)


<a id="method-capi_a84ea7f7ebec7c62"></a>
## `mpack_expect_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `uint64_t`.

```c
uint64_t mpack_expect_u64 ( mpack_reader_t * reader )
```

Reads a 64-bit unsigned integer.

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 64-bit unsigned int.

Returns zero if an error occurs.

**Native result:** `uint64_t`.

**Call shape [`mpack_expect_u64`](../document.lm2#L6457):**

```lm2
document\binary\mpack\mpack_expect_u64(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-115)

Source: [mpack-expect.h:99](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L99) · [mpack-expect.h:107](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L107)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_u64](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L107)


<a id="method-capi_b750c55b3350c29e"></a>
## `mpack_expect_u64_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `max_value` | `uint64_t` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `uint64_t`.

```c
MPACK_INLINE uint64_t mpack_expect_u64_max ( mpack_reader_t * reader , uint64_t max_value )
```

Reads a 64-bit unsigned integer, ensuring that it is at most `max_value.`

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 64-bit unsigned int.

Returns 0 if an error occurs.

**Native result:** `uint64_t`.

**Call shape [`mpack_expect_u64_max`](../document.lm2#L4569):**

```lm2
document\binary\mpack\mpack_expect_u64_max(input_reader input_max_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-expect.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-324)

Source: [mpack-expect.h:316](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L316) · [mpack-expect.h:324](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L324)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_u64_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L324)


<a id="method-capi_f7491fc550158fc5"></a>
## `mpack_expect_u64_range`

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

Reads a 64-bit unsigned integer, ensuring that it falls within the given range.

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in a 64-bit unsigned int.

Returns min_value if an error occurs.

**Native result:** `uint64_t`.

**Call shape [`mpack_expect_u64_range`](../document.lm2#L4595):**

```lm2
document\binary\mpack\mpack_expect_u64_range(input_reader input_min_value input_max_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-289)

Source: [mpack-expect.h:254](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L254) · [mpack-expect.h:262](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L262)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_u64_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L262)


<a id="method-capi_d570d5884efe3c5d"></a>
## `mpack_expect_u8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `uint8_t`.

```c
MPACK_SILENCE_WARNINGS_BEGIN MPACK_EXTERN_C_BEGIN uint8_t mpack_expect_u8 ( mpack_reader_t * reader )
```

Reads an 8-bit unsigned integer.

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in an 8-bit unsigned int.

Returns zero if an error occurs.

Basic Number Functions

**Native result:** `uint8_t`.

**Call shape [`mpack_expect_u8`](../document.lm2#L6467):**

```lm2
document\binary\mpack\mpack_expect_u8(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-76)

Source: [mpack-expect.c:74](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.c#L74) · [mpack-expect.h:69](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L69) · [mpack-expect.h:77](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L77)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_u8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L77)


<a id="method-capi_6403a3d0fc9843b4"></a>
## `mpack_expect_u8_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `max_value` | `uint8_t` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `uint8_t`.

```c
MPACK_INLINE uint8_t mpack_expect_u8_max ( mpack_reader_t * reader , uint8_t max_value )
```

Reads an 8-bit unsigned integer, ensuring that it is at most `max_value.`

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in an 8-bit unsigned int.

Returns 0 if an error occurs.

**Native result:** `uint8_t`.

**Call shape [`mpack_expect_u8_max`](../document.lm2#L4608):**

```lm2
document\binary\mpack\mpack_expect_u8_max(input_reader input_max_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-expect.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-288)

Source: [mpack-expect.h:280](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L280) · [mpack-expect.h:288](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L288)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_u8_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L288)


<a id="method-capi_9054a6c98d5921b6"></a>
## `mpack_expect_u8_range`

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

Reads an 8-bit unsigned integer, ensuring that it falls within the given range.

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in an 8-bit unsigned int.

Returns min_value if an error occurs.

**Native result:** `uint8_t`.

**Call shape [`mpack_expect_u8_range`](../document.lm2#L4623):**

```lm2
document\binary\mpack\mpack_expect_u8_range(input_reader input_min_value input_max_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-286)

Source: [mpack-expect.h:224](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L224) · [mpack-expect.h:232](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L232)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_u8_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L232)


<a id="method-capi_fc299a26c547ba2b"></a>
## `mpack_expect_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `uint`.

```c
MPACK_INLINE unsigned int mpack_expect_uint ( mpack_reader_t * reader )
```

Reads an unsigned int.

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in an unsigned int.

Returns zero if an error occurs.

**Native result:** `unsigned int`.

**Call shape [`mpack_expect_uint`](../document.lm2#L6391):**

```lm2
document\binary\mpack\mpack_expect_uint(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-expect.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-509)

Source: [mpack-expect.h:501](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L501) · [mpack-expect.h:509](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L509)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_uint](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L509)


<a id="method-capi_628b53b4d678f805"></a>
## `mpack_expect_uint_match`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `value` | `uint64_t` | Scalar value encoded in the MessagePack output. † |

```c
void mpack_expect_uint_match ( mpack_reader_t * reader , uint64_t value )
```

Reads an unsigned integer, ensuring that it exactly matches the given value.

mpack_error_type is raised if the value is not representable as an unsigned
integer or if it does not exactly match the given value.

Matching Number Functions

**Native result:** `void`.

**Call shape [`mpack_expect_uint_match`](../document.lm2#L4580):**

```lm2
document\binary\mpack\mpack_expect_uint_match(input_reader input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-309)

Source: [mpack-expect.c:307](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.c#L307) · [mpack-expect.h:550](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L550) · [mpack-expect.h:556](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L556)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_uint_match](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L556)


<a id="method-capi_02a4967853584783"></a>
## `mpack_expect_uint_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `max_value` | `uint` | Upper bound accepted for the MessagePack numeric value. † |

**LMX result type:** `uint`.

```c
MPACK_INLINE unsigned int mpack_expect_uint_max ( mpack_reader_t * reader , unsigned int max_value )
```

Reads an unsigned integer, ensuring that it is at most `max_value.`

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in an unsigned int.

Returns 0 if an error occurs.

**Native result:** `unsigned int`.

**Call shape [`mpack_expect_uint_max`](../document.lm2#L4379):**

```lm2
document\binary\mpack\mpack_expect_uint_max(input_reader input_max_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-expect.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-336)

Source: [mpack-expect.h:328](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L328) · [mpack-expect.h:336](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L336)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_uint_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L336)


<a id="method-capi_9304db0c9d430523"></a>
## `mpack_expect_uint_range`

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

Reads an unsigned integer, ensuring that it falls within the given range.

The underlying type may be an integer type of any size and signedness,
as long as the value can be represented in an unsigned int.

Returns min_value if an error occurs.

**Native result:** `unsigned int`.

**Call shape [`mpack_expect_uint_range`](../document.lm2#L4638):**

```lm2
document\binary\mpack\mpack_expect_uint_range(input_reader input_min_value input_max_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-expect.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=en#line-272)

Source: [mpack-expect.h:264](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L264) · [mpack-expect.h:272](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L272)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_uint_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L272)


<a id="method-capi_d6ca39c32a2b0212"></a>
## `mpack_expect_utf8`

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

Reads a string into the given buffer, ensuring it is a valid UTF-8 string and returning its size in bytes.

This does not add a null-terminator! Use mpack_expect_utf8_cstr() to
add a null-terminator.

This does not accept any UTF-8 variant such as Modified UTF-8, CESU-8 or
WTF-8. Only pure UTF-8 is allowed.

NUL bytes are allowed in the string (as they are in UTF-8.)

Raises mpack_error_too_big if there is not enough room for the string.
Raises mpack_error_type if the value is not a string or is not a valid UTF-8 string.

**Native result:** `size_t`.

**Call shape [`mpack_expect_utf8`](../document.lm2#L3954):**

```lm2
document\binary\mpack\mpack_expect_utf8(input_reader input_buf input_bufsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-542)

Source: [mpack-expect.h:949](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L949) · [mpack-expect.h:964](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L964)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_utf8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L964)


<a id="method-capi_fe8a49510e768682"></a>
## `mpack_expect_utf8_cstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `buf` | `@char` | Destination for decoded payload bytes; C-string variants append a terminating zero. † |
| `size` | `size_t` | Capacity of the destination buffer in bytes; C-string variants reserve room for the terminating zero. † |

```c
void mpack_expect_utf8_cstr ( mpack_reader_t * reader , char * buf , size_t size )
```

Reads a string into the given buffer, ensures it is a valid UTF-8 string without NUL characters, and adds a null-terminator at the end.

This does not accept any UTF-8 variant such as Modified UTF-8, CESU-8 or
WTF-8. Only pure UTF-8 is allowed, but without the NUL character, since
it cannot be represented in a null-terminated string.

Raises mpack_error_too_big if there is not enough room for the string and null-terminator.
Raises mpack_error_type if the value is not a string or is not a valid UTF-8 string.

**Native result:** `void`.

**Call shape [`mpack_expect_utf8_cstr`](../document.lm2#L3990):**

```lm2
document\binary\mpack\mpack_expect_utf8_cstr(input_reader input_buf input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-626)

Source: [mpack-expect.h:1019](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1019) · [mpack-expect.h:1030](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1030)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_utf8_cstr](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1030)


<a id="method-capi_56d5a1ef07d611bb"></a>
## `mpack_expect_utf8_cstr_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `maxsize` | `size_t` | Maximum permitted payload or allocated string size in bytes; C-string allocation includes the terminating zero. † |

**LMX result type:** `@char`.

```c
char * mpack_expect_utf8_cstr_alloc ( mpack_reader_t * reader , size_t maxsize )
```

Reads a string with the given total maximum size (including space for a null-terminator), allocates storage for it, ensures it is valid UTF-8 with no null-bytes, and adds a null-terminator at the end. You assume ownership of the returned pointer if reading succeeds.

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

**Native result:** `char *`.

**Call shape [`mpack_expect_utf8_cstr_alloc`](../document.lm2#L4305):**

```lm2
document\binary\mpack\mpack_expect_utf8_cstr_alloc(input_reader input_maxsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-expect.c:674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=en#line-674)

Source: [mpack-expect.h:1047](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1047) · [mpack-expect.h:1069](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1069)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_expect_utf8_cstr_alloc](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1069)


<a id="method-capi_d71cbb29de71125c"></a>
## `mpack_finish_array`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

```c
MPACK_INLINE void mpack_finish_array ( mpack_writer_t * writer )
```

Finishes writing an array.

This should be called only after a corresponding call to mpack_start_array()
and after the array contents are written.

In debug mode (or if MPACK_WRITE_TRACKING is not 0), this will track writes
to ensure that the correct number of elements are written.

**Native result:** `void`.

see: mpack_start_array()

**Call shape [`mpack_finish_array`](../document.lm2#L6786):**

```lm2
document\binary\mpack\mpack_finish_array(input_writer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-writer.h:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-742)

Source: [mpack-writer.h:731](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L731) · [mpack-writer.h:742](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L742)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_7ccd7367ff5cd067"></a>
## `mpack_finish_bin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

```c
MPACK_INLINE void mpack_finish_bin ( mpack_writer_t * writer )
```

Finishes writing a binary blob.

This should be called only after a corresponding call to mpack_start_bin()
and after the binary bytes are written with mpack_write_bytes().

This will track writes to ensure that the correct number of bytes are written.

**Native result:** `void`.

see: mpack_start_bin()
see: mpack_write_bytes()

**Call shape [`mpack_finish_bin`](../document.lm2#L6792):**

```lm2
document\binary\mpack\mpack_finish_bin(input_writer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-writer.h:1050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1050)

Source: [mpack-writer.h:1039](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1039) · [mpack-writer.h:1050](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1050)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2a8809877d0dec24"></a>
## `mpack_finish_ext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

```c
MPACK_INLINE void mpack_finish_ext ( mpack_writer_t * writer )
```

Finishes writing an extended type binary data blob.

This should be called only after a corresponding call to mpack_start_bin()
and after the binary bytes are written with mpack_write_bytes().

This will track writes to ensure that the correct number of bytes are written.

**Native result:** `void`.

note: This requires `MPACK_EXTENSIONS`.

see: mpack_start_ext()
see: mpack_write_bytes()

**Call shape [`mpack_finish_ext`](../document.lm2#L6798):**

```lm2
document\binary\mpack\mpack_finish_ext(input_writer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-writer.h:1068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1068)

Source: [mpack-writer.h:1055](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1055) · [mpack-writer.h:1068](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1068)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_9e61dcedef2fc997"></a>
## `mpack_finish_map`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

```c
MPACK_INLINE void mpack_finish_map ( mpack_writer_t * writer )
```

Finishes writing a map.

This should be called only after a corresponding call to mpack_start_map()
and after the map contents are written.

In debug mode (or if MPACK_WRITE_TRACKING is not 0), this will track writes
to ensure that the correct number of elements are written.

**Native result:** `void`.

see: mpack_start_map()

**Call shape [`mpack_finish_map`](../document.lm2#L6804):**

```lm2
document\binary\mpack\mpack_finish_map(input_writer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-writer.h:758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-758)

Source: [mpack-writer.h:747](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L747) · [mpack-writer.h:758](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L758)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_9b51951e7af6ef4c"></a>
## `mpack_finish_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

```c
MPACK_INLINE void mpack_finish_str ( mpack_writer_t * writer )
```

Finishes writing a string.

This should be called only after a corresponding call to mpack_start_str()
and after the string bytes are written with mpack_write_bytes().

This will track writes to ensure that the correct number of elements are written.

**Native result:** `void`.

see: mpack_start_str()
see: mpack_write_bytes()

**Call shape [`mpack_finish_str`](../document.lm2#L6810):**

```lm2
document\binary\mpack\mpack_finish_str(input_writer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-writer.h:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1035)

Source: [mpack-writer.h:1024](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1024) · [mpack-writer.h:1035](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1035)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_614d576dd6da1bd1"></a>
## `mpack_finish_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `type` | `mpack_type_t` | MessagePack container or payload type whose open/close state is tracked. † |

```c
MPACK_INLINE void mpack_finish_type ( mpack_writer_t * writer , mpack_type_t type )
```

Finishes writing the given compound type.

This will track writes to ensure that the correct number of elements
or bytes are written.

This can be called with the appropriate type instead the corresponding
mpack_finish_*() function if you want to finish a dynamic type.

**Native result:** `void`.

**Call shape [`mpack_finish_type`](../document.lm2#L5241):**

```lm2
document\binary\mpack\mpack_finish_type(input_writer input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-writer.h:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1082)

Source: [mpack-writer.h:1073](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1073) · [mpack-writer.h:1082](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1082)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_ac084f2e86f8c33d"></a>
## `mpack_load_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const_char_ptr` | Source bytes containing the MessagePack numeric representation to load. † |

**LMX result type:** `double`.

```c
MPACK_INLINE double mpack_load_double ( const char * p )
```

**Native result:** `double`.

**Call shape [`mpack_load_double`](../document.lm2#L2600):**

```lm2
document\binary\mpack\mpack_load_double(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-961)

Source: [mpack-common.h:961](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L961)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_load_double](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L961)


<a id="method-capi_d6ad5b8b18ae7ae7"></a>
## `mpack_load_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const_char_ptr` | Source bytes containing the MessagePack numeric representation to load. † |

**LMX result type:** `float`.

```c
MPACK_INLINE float mpack_load_float ( const char * p )
```

**Native result:** `float`.

**Call shape [`mpack_load_float`](../document.lm2#L2609):**

```lm2
document\binary\mpack\mpack_load_float(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-948)

Source: [mpack-common.h:948](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L948)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_load_float](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L948)


<a id="method-capi_ea1d35da5185199d"></a>
## `mpack_load_i16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const_char_ptr` | Source bytes containing the MessagePack numeric representation to load. † |

**LMX result type:** `int16_t`.

```c
MPACK_INLINE int16_t mpack_load_i16 ( const char * p )
```

**Native result:** `int16_t`.

**Call shape [`mpack_load_i16`](../document.lm2#L2618):**

```lm2
document\binary\mpack\mpack_load_i16(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-939)

Source: [mpack-common.h:939](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L939)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_load_i16](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L939)


<a id="method-capi_81dc0dbe66d1c079"></a>
## `mpack_load_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const_char_ptr` | Source bytes containing the MessagePack numeric representation to load. † |

**LMX result type:** `int32_t`.

```c
MPACK_INLINE int32_t mpack_load_i32 ( const char * p )
```

**Native result:** `int32_t`.

**Call shape [`mpack_load_i32`](../document.lm2#L2627):**

```lm2
document\binary\mpack\mpack_load_i32(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-940)

Source: [mpack-common.h:940](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L940)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_load_i32](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L940)


<a id="method-capi_807438a07dbf2212"></a>
## `mpack_load_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const_char_ptr` | Source bytes containing the MessagePack numeric representation to load. † |

**LMX result type:** `int64_t`.

```c
MPACK_INLINE int64_t mpack_load_i64 ( const char * p )
```

**Native result:** `int64_t`.

**Call shape [`mpack_load_i64`](../document.lm2#L2636):**

```lm2
document\binary\mpack\mpack_load_i64(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-941)

Source: [mpack-common.h:941](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L941)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_load_i64](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L941)


<a id="method-capi_596d455ce88dd80c"></a>
## `mpack_load_i8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const_char_ptr` | Source bytes containing the MessagePack numeric representation to load. † |

**LMX result type:** `int8_t`.

```c
MPACK_INLINE int8_t mpack_load_i8 ( const char * p )
```

**Native result:** `int8_t`.

**Call shape [`mpack_load_i8`](../document.lm2#L2645):**

```lm2
document\binary\mpack\mpack_load_i8(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-938)

Source: [mpack-common.h:938](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L938)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_load_i8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L938)


<a id="method-capi_ee5b3617036a9f8a"></a>
## `mpack_load_u16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const_char_ptr` | Source bytes containing the MessagePack numeric representation to load. † |

**LMX result type:** `uint16_t`.

```c
MPACK_INLINE uint16_t mpack_load_u16 ( const char * p )
```

**Native result:** `uint16_t`.

**Call shape [`mpack_load_u16`](../document.lm2#L2654):**

```lm2
document\binary\mpack\mpack_load_u16(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-851)

Source: [mpack-common.h:851](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L851)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_load_u16](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L851)


<a id="method-capi_fabc9d138d370636"></a>
## `mpack_load_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const_char_ptr` | Source bytes containing the MessagePack numeric representation to load. † |

**LMX result type:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_load_u32 ( const char * p )
```

**Native result:** `uint32_t`.

**Call shape [`mpack_load_u32`](../document.lm2#L2663):**

```lm2
document\binary\mpack\mpack_load_u32(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-862)

Source: [mpack-common.h:862](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L862)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_load_u32](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L862)


<a id="method-capi_ea2de03725d4048e"></a>
## `mpack_load_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const_char_ptr` | Source bytes containing the MessagePack numeric representation to load. † |

**LMX result type:** `uint64_t`.

```c
MPACK_INLINE uint64_t mpack_load_u64 ( const char * p )
```

**Native result:** `uint64_t`.

**Call shape [`mpack_load_u64`](../document.lm2#L2672):**

```lm2
document\binary\mpack\mpack_load_u64(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-875)

Source: [mpack-common.h:875](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L875)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_load_u64](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L875)


<a id="method-capi_64e6d84257f9a2fe"></a>
## `mpack_load_u8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const_char_ptr` | Source bytes containing the MessagePack numeric representation to load. † |

**LMX result type:** `uint8_t`.

```c
MPACK_INLINE uint8_t mpack_load_u8 ( const char * p )
```

Helpers to perform unaligned network-endian loads and stores at arbitrary addresses. Byte-swapping builtins are used if they are available and if they improve performance.

These will remain available in the public API so feel free to
use them for other purposes, but they are undocumented.

**Native result:** `uint8_t`.

**Call shape [`mpack_load_u8`](../document.lm2#L2683):**

```lm2
document\binary\mpack\mpack_load_u8(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-847)

Source: [mpack-common.h:838](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L838) · [mpack-common.h:847](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L847)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_load_u8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L847)


<a id="method-capi_7f3c487420302135"></a>
## `mpack_memcmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s1` | `const_void_ptr` | One of the two byte regions compared lexicographically. † |
| `s2` | `const_void_ptr` | One of the two byte regions compared lexicographically. † |
| `n` | `size_t` | Number of bytes to compare, copy, move, or fill. † |

**LMX result type:** `int`.

```c
int mpack_memcmp ( const void * s1 , const void * s2 , size_t n )
```

If we don't have these stdlib functions, we need to define them ourselves. Either way we give them a lowercase name to make the code a bit nicer.

The below are adapted from the C wikibook:
https://en.wikibooks.org/wiki/C_Programming/Strings

**Native result:** `int`.

**Call shape [`mpack_memcmp`](../document.lm2#L2876):**

```lm2
document\binary\mpack\mpack_memcmp(input_s1 input_s2 input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-platform.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-143)

Source: [mpack-platform.c:139](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.c#L139) · [mpack-platform.h:1744](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1744) · [mpack-platform.h:1750](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1750)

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

**Call shape [`mpack_memcpy`](../document.lm2#L5524):**

```lm2
document\binary\mpack\mpack_memcpy(input_s1 input_s2 input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-platform.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-157)

Source: [mpack-platform.h:1756](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1756)

**Further reading:** [DevDocs: memcpy (related C operation)](https://devdocs.io/c/string/byte/memcpy) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2fcbb0bef9570f2f"></a>
## `mpack_memmove`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s1` | `@` | Destination byte region. † |
| `s2` | `const_void_ptr` | Source byte region. † |
| `n` | `size_t` | Number of bytes to compare, copy, move, or fill. † |

**LMX result type:** `@`.

```c
void * mpack_memmove ( void * s1 , const void * s2 , size_t n )
```

**Native result:** `void *`.

**Call shape [`mpack_memmove`](../document.lm2#L3321):**

```lm2
document\binary\mpack\mpack_memmove(input_s1 input_s2 input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-platform.c:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-167)

Source: [mpack-platform.h:1762](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1762)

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

**Call shape [`mpack_memset`](../document.lm2#L3335):**

```lm2
document\binary\mpack\mpack_memset(input_s input_c input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-platform.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-183)

Source: [mpack-platform.h:1768](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1768)

**Further reading:** [DevDocs: memset (related C operation)](https://devdocs.io/c/string/byte/memset) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_9ba97b3760a75dc0"></a>
## `mpack_node`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | Parsed MessagePack tree containing the message and its nodes. † |
| `data` | `@mpack_node_data_t` | Parsed node data containing its MessagePack type and scalar value or child references. † |

**LMX result type:** `mpack_node_t`.

```c
MPACK_INLINE mpack_node_t mpack_node ( mpack_tree_t * tree , mpack_node_data_t * data )
```

internal functions

**Native result:** `mpack_node_t`.

**Call shape [`mpack_node`](../document.lm2#L4894):**

```lm2
document\binary\mpack\mpack_node(input_tree input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-node.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-277)

Source: [mpack-node.h:275](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L275) · [mpack-node.h:277](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L277)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L277)


<a id="method-capi_79df40cf6e596f3c"></a>
## `mpack_node_array_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `index` | `size_t` | Zero-based index of the array element to access. † |

**LMX result type:** `mpack_node_t`.

```c
mpack_node_t mpack_node_array_at ( mpack_node_t node , size_t index )
```

Returns the node in the given array at the given index. If the node is not an array, `mpack_error_type` is raised and a nil node is returned. If the given index is out of bounds, `mpack_error_data` is raised and a nil node is returned.

**Native result:** `mpack_node_t`.

**Call shape [`mpack_node_array_at`](../document.lm2#L3168):**

```lm2
document\binary\mpack\mpack_node_array_at(input_node input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:2347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2347)

Source: [mpack-node.h:1241](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1241) · [mpack-node.h:1247](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1247)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_array_at](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1247)


<a id="method-capi_7dae45329ca425ed"></a>
## `mpack_node_array_length`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `size_t`.

```c
size_t mpack_node_array_length ( mpack_node_t node )
```

Returns the length of the given array node. Raises mpack_error_type and returns 0 if the given node is not an array.

**Native result:** `size_t`.

**Call shape [`mpack_node_array_length`](../document.lm2#L5764):**

```lm2
document\binary\mpack\mpack_node_array_length(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:2335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2335)

Source: [mpack-node.h:1235](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1235) · [mpack-node.h:1239](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1239)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_array_length](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1239)


<a id="method-capi_93f14c8e733b5d77"></a>
## `mpack_node_bin_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `const_char_ptr`.

```c
const char * mpack_node_bin_data ( mpack_node_t node )
```

Returns a pointer to the data contained by this bin node.

The pointer is valid as long as the data backing the tree is valid.

If this node is not a bin, `mpack_error_type` is raised and `NULL` is
returned.

**Native result:** `const char *`.

**Call shape [`mpack_node_bin_data`](../document.lm2#L5576):**

```lm2
document\binary\mpack\mpack_node_bin_data(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:2313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2313)

Source: [mpack-node.h:1037](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1037) · [mpack-node.h:1045](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1045)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_bin_data](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1045)


<a id="method-capi_af3c39b2306fc97e"></a>
## `mpack_node_bin_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `size_t`.

```c
size_t mpack_node_bin_size ( mpack_node_t node )
```

Returns the number of bytes in the given bin node.

This returns zero if the tree is in an error state.

If this node is not a bin, `mpack_error_type` is raised and zero is returned.

**Native result:** `size_t`.

**Call shape [`mpack_node_bin_size`](../document.lm2#L5770):**

```lm2
document\binary\mpack\mpack_node_bin_size(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:2324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2324)

Source: [mpack-node.h:974](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L974) · [mpack-node.h:981](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L981)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_bin_size](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L981)


<a id="method-capi_ce02b7a2c86b3c41"></a>
## `mpack_node_bool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `native_bool`.

```c
bool mpack_node_bool ( mpack_node_t node )
```

Returns the bool value of the node. If this node is not of the correct type, false is returned and mpack_error_type is raised.

**Native result:** `bool`.

**Call shape [`mpack_node_bool`](../document.lm2#L5741):**

```lm2
document\binary\mpack\mpack_node_bool(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1970)

Source: [mpack-node.h:733](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L733) · [mpack-node.h:737](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L737)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_bool](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L737)


<a id="method-capi_b2b9103f80b2e8fb"></a>
## `mpack_node_check_utf8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | The string node to test |

```c
void mpack_node_check_utf8 ( mpack_node_t node )
```

Checks that the given node contains a valid UTF-8 string.

If the string is invalid, this flags an error, which would cause subsequent calls
to mpack_node_str() to return NULL and mpack_node_strlen() to return zero. So you
can check the node for error immediately after calling this, or you can call those
functions to use the data anyway and check for errors later.

mpack_error_type If this node is not a string or does not contain valid UTF-8.

Node Data Functions

**Native result:** `void`.

see: mpack_node_str()
see: mpack_node_strlen()

**Call shape [`mpack_node_check_utf8`](../document.lm2#L5873):**

```lm2
document\binary\mpack\mpack_node_check_utf8(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1488)

Source: [mpack-node.c:1484](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.c#L1484) · [mpack-node.h:923](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L923) · [mpack-node.h:938](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L938)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_check_utf8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L938)


<a id="method-capi_cb484e513fece29f"></a>
## `mpack_node_check_utf8_cstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | The string node to test |

```c
void mpack_node_check_utf8_cstr ( mpack_node_t node )
```

Checks that the given node contains a valid UTF-8 string with no NUL bytes.

This does not check that the string has a null-terminator! It only checks whether
the string could safely be represented as a C-string by appending a null-terminator.
(If the string does already contain a null-terminator, this will flag an error.)

This is performed automatically by other UTF-8 cstr helper functions. Only
call this if you will do something else with the data directly, but you still
want to ensure it will be valid as a UTF-8 C-string.

mpack_error_type If this node is not a string, does not contain valid UTF-8,
or contains a NUL byte.

**Native result:** `void`.

see: mpack_node_str()
see: mpack_node_strlen()
see: mpack_node_copy_utf8_cstr()
see: mpack_node_utf8_cstr_alloc()

**Call shape [`mpack_node_check_utf8_cstr`](../document.lm2#L5879):**

```lm2
document\binary\mpack\mpack_node_check_utf8_cstr(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1496)

Source: [mpack-node.h:940](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L940) · [mpack-node.h:961](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L961)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_check_utf8_cstr](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L961)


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

**Call shape [`mpack_node_child`](../document.lm2#L3154):**

```lm2
document\binary\mpack\mpack_node_child(input_node input_child)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-node.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-284)

Source: [mpack-node.h:284](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L284)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_child](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L284)


<a id="method-capi_ffdfde5972b41143"></a>
## `mpack_node_copy_cstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | The string node from which to copy data |
| `buffer` | `@char` | A buffer in which to copy the node's string |
| `size` | `size_t` | The size of the given buffer |

```c
void mpack_node_copy_cstr ( mpack_node_t node , char * buffer , size_t size )
```

Checks that the given node contains a string with no NUL bytes, copies the string into the given buffer, and adds a null terminator.

If this node is not of a string type, `mpack_error_type` is raised. If the string
does not fit, `mpack_error_data` is raised.

If any error occurs, the buffer will contain an empty null-terminated string.

**Native result:** `void`.

**Call shape [`mpack_node_copy_cstr`](../document.lm2#L3133):**

```lm2
document\binary\mpack\mpack_node_copy_cstr(input_node input_buffer input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1555)

Source: [mpack-node.h:1077](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1077) · [mpack-node.h:1090](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1090)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_copy_cstr](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1090)


<a id="method-capi_c8a4f37271c30ed7"></a>
## `mpack_node_copy_data`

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

Copies the bytes contained by this node into the given buffer, returning the number of bytes in the node.

mpack_error_type If this node is not a str, bin or ext type
mpack_error_too_big If the string does not fit in the given buffer

**Result:** The number of bytes in the node, or zero if an error occurs.

**Call shape [`mpack_node_copy_data`](../document.lm2#L3109):**

```lm2
document\binary\mpack\mpack_node_copy_data(input_node input_buffer input_bufsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1504)

Source: [mpack-node.h:1047](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1047) · [mpack-node.h:1060](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1060)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_copy_data](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1060)


<a id="method-capi_8f9c982eb98e40a3"></a>
## `mpack_node_copy_utf8`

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

Checks that the given node contains a valid UTF-8 string and copies the string into the given buffer, returning the number of bytes in the string.

mpack_error_type If this node is not a string
mpack_error_too_big If the string does not fit in the given buffer

**Result:** The number of bytes in the node, or zero if an error occurs.

**Call shape [`mpack_node_copy_utf8`](../document.lm2#L3119):**

```lm2
document\binary\mpack\mpack_node_copy_utf8(input_node input_buffer input_bufsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1529)

Source: [mpack-node.h:1062](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1062) · [mpack-node.h:1075](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1075)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_copy_utf8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1075)


<a id="method-capi_480aa80db5d7062f"></a>
## `mpack_node_copy_utf8_cstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | The string node from which to copy data |
| `buffer` | `@char` | A buffer in which to copy the node's string |
| `size` | `size_t` | The size of the given buffer |

```c
void mpack_node_copy_utf8_cstr ( mpack_node_t node , char * buffer , size_t size )
```

Checks that the given node contains a valid UTF-8 string with no NUL bytes, copies the string into the given buffer, and adds a null terminator.

If this node is not of a string type, `mpack_error_type` is raised. If the string
does not fit, `mpack_error_data` is raised.

If any error occurs, the buffer will contain an empty null-terminated string.

**Native result:** `void`.

**Call shape [`mpack_node_copy_utf8_cstr`](../document.lm2#L3142):**

```lm2
document\binary\mpack\mpack_node_copy_utf8_cstr(input_node input_buffer input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1589)

Source: [mpack-node.h:1092](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1092) · [mpack-node.h:1105](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1105)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_copy_utf8_cstr](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1105)


<a id="method-capi_8d0c2fe08085358d"></a>
## `mpack_node_cstr_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | The node from which to allocate and copy string data |
| `maxsize` | `size_t` | The maximum size to allocate, including the null-terminator |

**LMX result type:** `@char`.

```c
char * mpack_node_cstr_alloc ( mpack_node_t node , size_t maxsize )
```

Allocates a new null-terminated string using MPACK_MALLOC() with the string contained by this node.

The allocated string must be freed with MPACK_FREE() (or simply free()
if MPack's allocator hasn't been customized.)

mpack_error_type If this node is not a string or contains NUL bytes
mpack_error_too_big If the size of the string plus null-terminator
is larger than the given maximum size
mpack_error_memory If an allocation failure occurs

**Result:** The allocated string, or NULL if any error occurs.

**Call shape [`mpack_node_cstr_alloc`](../document.lm2#L3195):**

```lm2
document\binary\mpack\mpack_node_cstr_alloc(input_node input_maxsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1654)

Source: [mpack-node.h:1127](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1127) · [mpack-node.h:1144](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1144)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_cstr_alloc](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1144)


<a id="method-capi_f4196c915908a2a7"></a>
## `mpack_node_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `const_char_ptr`.

```c
const char * mpack_node_data ( mpack_node_t node )
```

Returns a pointer to the data contained by this node.

NULL is returned.

**Native result:** `const char *`.

note: Strings are not null-terminated! Use one of the cstr functions
to get a null-terminated string.

The pointer is valid as long as the data backing the tree is valid.

If this node is not of a str, bin or ext, `mpack_error_type` is raised, and
see: mpack_node_copy_cstr()
see: mpack_node_cstr_alloc()
see: mpack_node_utf8_cstr_alloc()

**Call shape [`mpack_node_data`](../document.lm2#L5582):**

```lm2
document\binary\mpack\mpack_node_data(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:2297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2297)

Source: [mpack-node.h:1020](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1020) · [mpack-node.h:1035](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1035)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_data](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1035)


<a id="method-capi_ccd7288e2051b7f7"></a>
## `mpack_node_data_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | The node from which to allocate and copy data |
| `maxsize` | `size_t` | The maximum size to allocate |

**LMX result type:** `@char`.

```c
char * mpack_node_data_alloc ( mpack_node_t node , size_t maxsize )
```

Allocates a new chunk of data using MPACK_MALLOC() with the bytes contained by this node.

The allocated data must be freed with MPACK_FREE() (or simply free()
if MPack's allocator hasn't been customized.)

mpack_error_type If this node is not a str, bin or ext type
mpack_error_too_big If the size of the data is larger than the
given maximum size
mpack_error_memory If an allocation failure occurs

**Result:** The allocated data, or NULL if any error occurs.

**Call shape [`mpack_node_data_alloc`](../document.lm2#L3203):**

```lm2
document\binary\mpack\mpack_node_data_alloc(input_node input_maxsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1624)

Source: [mpack-node.h:1108](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1108) · [mpack-node.h:1125](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1125)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_data_alloc](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1125)


<a id="method-capi_20f98a896add7a56"></a>
## `mpack_node_data_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `uint32_t`.

```c
uint32_t mpack_node_data_len ( mpack_node_t node )
```

Returns the length of the given str, bin or ext node.

This returns zero if the tree is in an error state.

If this node is not a str, bin or ext, `mpack_error_type` is raised and zero
is returned.

**Native result:** `uint32_t`.

**Call shape [`mpack_node_data_len`](../document.lm2#L5814):**

```lm2
document\binary\mpack\mpack_node_data_len(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:2258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2258)

Source: [mpack-node.h:983](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L983) · [mpack-node.h:991](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L991)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_data_len](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L991)


<a id="method-capi_6aac51c75d0f5278"></a>
## `mpack_node_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `double`.

```c
double mpack_node_double ( mpack_node_t node )
```

Returns the double value of the node. The underlying value can be an integer, float or double; the value is converted to a double.

mpack_error_type if the underlying value is not a float, double or integer.

**Native result:** `double`.

note: Reading a very large integer with this function can incur a
loss of precision.

**Call shape [`mpack_node_double`](../document.lm2#L5599):**

```lm2
document\binary\mpack\mpack_node_double(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:2173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2173)

Source: [mpack-node.h:831](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L831) · [mpack-node.h:840](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L840)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_double](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L840)


<a id="method-capi_6bb53feff265e377"></a>
## `mpack_node_double_strict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `double`.

```c
double mpack_node_double_strict ( mpack_node_t node )
```

Returns the double value of the node. The underlying value must be a float or double, not an integer. This ensures no loss of precision can occur.

mpack_error_type if the underlying value is not a float or double.

**Native result:** `double`.

**Call shape [`mpack_node_double_strict`](../document.lm2#L5606):**

```lm2
document\binary\mpack\mpack_node_double_strict(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:2205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2205)

Source: [mpack-node.h:854](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L854) · [mpack-node.h:860](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L860)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_double_strict](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L860)


<a id="method-capi_16ca5f6cda78d682"></a>
## `mpack_node_enum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | The node |
| `strings` | `const_char_ptr_array_parameter` | An array of expected strings of length count |
| `count` | `size_t` | The number of strings |

**LMX result type:** `size_t`.

```c
size_t mpack_node_enum ( mpack_node_t node , const char * strings [ ] , size_t count )
```

Searches the given string array for a string matching the given node and returns its index.

If the node does not match any of the given strings,
mpack_error_type is flagged. Use mpack_node_enum_optional()
if you want to allow values other than the given strings.

If any error occurs or if the tree is in an error state, `count`
is returned.

This can be used to quickly parse a string into an enum when the
enum values range from 0 to `count`-1. If the last value in the
enum is a special "count" value, it can be passed as the count,
and the return value can be cast directly to the enum type.

**Result:** The index of the matched string, or `count` in case of error

**Upstream example:**

```c
typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
const char* fruits[] = {"apple", "banana", "orange"};

fruit_t fruit = (fruit_t)mpack_node_enum(node, fruits, COUNT);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`mpack_node_enum`](../document.lm2#L2953):**

```lm2
document\binary\mpack\mpack_node_enum(input_node input_strings input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1927)

Source: [mpack-node.h:1167](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1167) · [mpack-node.h:1195](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1195)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_enum](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1195)


<a id="method-capi_6f94fe316114a355"></a>
## `mpack_node_enum_optional`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | The node |
| `strings` | `const_char_ptr_array_parameter` | An array of expected strings of length count |
| `count` | `size_t` | The number of strings |

**LMX result type:** `size_t`.

```c
size_t mpack_node_enum_optional ( mpack_node_t node , const char * strings [ ] , size_t count )
```

Searches the given string array for a string matching the given node, returning its index or `count` if no strings match.

If the value is not a string, or it does not match any of the
given strings, `count` is returned and no error is flagged.

If any error occurs or if the tree is in an error state, `count`
is returned.

This can be used to quickly parse a string into an enum when the
enum values range from 0 to `count`-1. If the last value in the
enum is a special "count" value, it can be passed as the count,
and the return value can be cast directly to the enum type.

**Result:** The index of the matched string, or `count` in case of error

**Upstream example:**

```c
typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
const char* fruits[] = {"apple", "banana", "orange"};

fruit_t fruit = (fruit_t)mpack_node_enum_optional(node, fruits, COUNT);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`mpack_node_enum_optional`](../document.lm2#L2963):**

```lm2
document\binary\mpack\mpack_node_enum_optional(input_node input_strings input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1901)

Source: [mpack-node.h:1197](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1197) · [mpack-node.h:1224](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1224)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_enum_optional](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1224)


<a id="method-capi_530e32f60811d25b"></a>
## `mpack_node_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `mpack_error_t`.

```c
MPACK_INLINE mpack_error_t mpack_node_error ( mpack_node_t node )
```

Returns the error state of the node's tree.

**Native result:** `mpack_error_t`.

**Call shape [`mpack_node_error`](../document.lm2#L5700):**

```lm2
document\binary\mpack\mpack_node_error(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-node.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-619)

Source: [mpack-node.h:616](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L616) · [mpack-node.h:619](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L619)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_error](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L619)


<a id="method-capi_16da897cde454de5"></a>
## `mpack_node_exttype`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `int8_t`.

```c
int8_t mpack_node_exttype ( mpack_node_t node )
```

Returns the extension type of the given ext node.

This returns zero if the tree is in an error state.

**Native result:** `int8_t`.

note: This requires `MPACK_EXTENSIONS`.

**Call shape [`mpack_node_exttype`](../document.lm2#L5683):**

```lm2
document\binary\mpack\mpack_node_exttype(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:2246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2246)

Source: [mpack-node.h:964](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L964) · [mpack-node.h:971](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L971)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_exttype](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L971)


<a id="method-capi_164f4814c9a716d7"></a>
## `mpack_node_false`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

```c
void mpack_node_false ( mpack_node_t node )
```

Checks if the given node is of bool type with value false, raising mpack_error_type otherwise.

**Native result:** `void`.

**Call shape [`mpack_node_false`](../document.lm2#L5885):**

```lm2
document\binary\mpack\mpack_node_false(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1986)

Source: [mpack-node.h:745](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L745) · [mpack-node.h:749](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L749)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_false](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L749)


<a id="method-capi_287311ae38ac5d6a"></a>
## `mpack_node_flag_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `error` | `mpack_error_t` | MPack error code to describe or record in the object's error state. † |

```c
void mpack_node_flag_error ( mpack_node_t node , mpack_error_t error )
```

Places the node's tree in the given error state, calling the error callback if one is set.

This allows you to externally flag errors, for example if you are validating
data as you read it.

If the tree is already in an error state, this call is ignored and no
error callback is called.

Node misc functions

**Native result:** `void`.

**Call shape [`mpack_node_flag_error`](../document.lm2#L3052):**

```lm2
document\binary\mpack\mpack_node_flag_error(input_node input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1249)

Source: [mpack-node.c:1245](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.c#L1245) · [mpack-node.h:604](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L604) · [mpack-node.h:614](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L614)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_flag_error](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L614)


<a id="method-capi_af0b15b7790bbe91"></a>
## `mpack_node_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `float`.

```c
float mpack_node_float ( mpack_node_t node )
```

Returns the float value of the node. The underlying value can be an integer, float or double; the value is converted to a float.

mpack_error_type if the underlying value is not a float, double or integer.

**Native result:** `float`.

note: Reading a double or a large integer with this function can incur a
loss of precision.

**Call shape [`mpack_node_float`](../document.lm2#L5617):**

```lm2
document\binary\mpack\mpack_node_float(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:2148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2148)

Source: [mpack-node.h:818](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L818) · [mpack-node.h:827](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L827)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_float](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L827)


<a id="method-capi_4b04ad0b331df716"></a>
## `mpack_node_float_strict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `float`.

```c
float mpack_node_float_strict ( mpack_node_t node )
```

Returns the float value of the node. The underlying value must be a float, not a double or an integer. This ensures no loss of precision can occur.

mpack_error_type if the underlying value is not a float.

**Native result:** `float`.

**Call shape [`mpack_node_float_strict`](../document.lm2#L5624):**

```lm2
document\binary\mpack\mpack_node_float_strict(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:2192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2192)

Source: [mpack-node.h:844](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L844) · [mpack-node.h:850](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L850)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_float_strict](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L850)


<a id="method-capi_a7ed9dadfaab1940"></a>
## `mpack_node_i16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `int16_t`.

```c
int16_t mpack_node_i16 ( mpack_node_t node )
```

Returns the 16-bit signed value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

**Native result:** `int16_t`.

**Call shape [`mpack_node_i16`](../document.lm2#L5645):**

```lm2
document\binary\mpack\mpack_node_i16(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:2039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2039)

Source: [mpack-node.h:769](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L769) · [mpack-node.h:773](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L773)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_i16](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L773)


<a id="method-capi_7630c3d72d5f80c0"></a>
## `mpack_node_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `int32_t`.

```c
int32_t mpack_node_i32 ( mpack_node_t node )
```

Returns the 32-bit signed value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

**Native result:** `int32_t`.

**Call shape [`mpack_node_i32`](../document.lm2#L5656):**

```lm2
document\binary\mpack\mpack_node_i32(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:2071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2071)

Source: [mpack-node.h:781](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L781) · [mpack-node.h:785](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L785)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_i32](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L785)


<a id="method-capi_12a442d19496eb1d"></a>
## `mpack_node_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `int64_t`.

```c
int64_t mpack_node_i64 ( mpack_node_t node )
```

Returns the 64-bit signed value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

**Native result:** `int64_t`.

**Call shape [`mpack_node_i64`](../document.lm2#L5667):**

```lm2
document\binary\mpack\mpack_node_i64(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:2102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2102)

Source: [mpack-node.h:793](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L793) · [mpack-node.h:797](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L797)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_i64](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L797)


<a id="method-capi_ae4c26f8b0f7656c"></a>
## `mpack_node_i8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `int8_t`.

```c
int8_t mpack_node_i8 ( mpack_node_t node )
```

Returns the 8-bit signed value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

**Native result:** `int8_t`.

**Call shape [`mpack_node_i8`](../document.lm2#L5690):**

```lm2
document\binary\mpack\mpack_node_i8(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:2007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2007)

Source: [mpack-node.h:757](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L757) · [mpack-node.h:761](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L761)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_i8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L761)


<a id="method-capi_cd7a806da6e72490"></a>
## `mpack_node_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `int`.

```c
int mpack_node_int ( mpack_node_t node )
```

Returns the int value of the node.

Returns zero if an error occurs.

mpack_error_type If the node is not an integer type or does not fit in the range of an int

**Native result:** `int`.

**Call shape [`mpack_node_int`](../document.lm2#L5634):**

```lm2
document\binary\mpack\mpack_node_int(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:2132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2132)

Source: [mpack-node.h:808](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L808) · [mpack-node.h:815](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L815)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_int](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L815)


<a id="method-capi_80aa5a21cf072030"></a>
## `mpack_node_is_missing`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `native_bool`.

```c
bool mpack_node_is_missing ( mpack_node_t node )
```

Returns true if the given node handle indicates a missing node; false otherwise.

To ensure that a node is missing and flag an error otherwise, use
mpack_node_missing().

**Native result:** `bool`.

**Call shape [`mpack_node_is_missing`](../document.lm2#L5747):**

```lm2
document\binary\mpack\mpack_node_is_missing(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1948)

Source: [mpack-node.h:709](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L709) · [mpack-node.h:715](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L715)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_is_missing](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L715)


<a id="method-capi_e215a315c702297c"></a>
## `mpack_node_is_nil`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `native_bool`.

```c
bool mpack_node_is_nil ( mpack_node_t node )
```

Returns true if the given node is a nil node; false otherwise.

To ensure that a node is nil and flag an error otherwise, use
mpack_node_nil().

**Native result:** `bool`.

**Call shape [`mpack_node_is_nil`](../document.lm2#L5753):**

```lm2
document\binary\mpack\mpack_node_is_nil(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1940)

Source: [mpack-node.h:701](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L701) · [mpack-node.h:707](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L707)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_is_nil](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L707)


<a id="method-capi_7aee2ef055431f3a"></a>
## `mpack_node_map_contains_cstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `cstr` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `native_bool`.

```c
bool mpack_node_map_contains_cstr ( mpack_node_t node , const char * cstr )
```

Returns true if the given node map contains exactly one entry with the given null-terminated string key.

The key must be unique. An error is flagged if the node has multiple
entries with the given key.

mpack_error_type If the node is not a map
mpack_error_data If the node contains more than one entry with the given key

**Native result:** `bool`.

**Call shape [`mpack_node_map_contains_cstr`](../document.lm2#L2937):**

```lm2
document\binary\mpack\mpack_node_map_contains_cstr(input_node input_cstr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1896)

Source: [mpack-node.h:1444](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1444) · [mpack-node.h:1454](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1454)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_map_contains_cstr](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1454)


<a id="method-capi_49d24221fa5ea29c"></a>
## `mpack_node_map_contains_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `num` | `int64_t` | Integer map key to look up. † |

**LMX result type:** `native_bool`.

```c
bool mpack_node_map_contains_int ( mpack_node_t node , int64_t num )
```

Returns true if the given node map contains exactly one entry with the given integer key.

The key must be unique. An error is flagged if the node has multiple
entries with the given key.

mpack_error_type If the node is not a map
mpack_error_data If the node contains more than one entry with the given key

**Native result:** `bool`.

**Call shape [`mpack_node_map_contains_int`](../document.lm2#L3040):**

```lm2
document\binary\mpack\mpack_node_map_contains_int(input_node input_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1884)

Source: [mpack-node.h:1408](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1408) · [mpack-node.h:1418](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1418)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_map_contains_int](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1418)


<a id="method-capi_9b48f7ccf16fea57"></a>
## `mpack_node_map_contains_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `length` | `size_t` | Byte length of the string key, excluding a C-string terminator. † |

**LMX result type:** `native_bool`.

```c
bool mpack_node_map_contains_str ( mpack_node_t node , const char * str , size_t length )
```

Returns true if the given node map contains exactly one entry with the given string key.

The key must be unique. An error is flagged if the node has multiple
entries with the given key.

mpack_error_type If the node is not a map
mpack_error_data If the node contains more than one entry with the given key

**Native result:** `bool`.

**Call shape [`mpack_node_map_contains_str`](../document.lm2#L3004):**

```lm2
document\binary\mpack\mpack_node_map_contains_str(input_node input_str input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1892)

Source: [mpack-node.h:1432](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1432) · [mpack-node.h:1442](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1442)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_map_contains_str](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1442)


<a id="method-capi_cc8771a224cf82b3"></a>
## `mpack_node_map_contains_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `num` | `uint64_t` | Integer map key to look up. † |

**LMX result type:** `native_bool`.

```c
bool mpack_node_map_contains_uint ( mpack_node_t node , uint64_t num )
```

Returns true if the given node map contains exactly one entry with the given unsigned integer key.

The key must be unique. An error is flagged if the node has multiple
entries with the given key.

mpack_error_type If the node is not a map
mpack_error_data If the node contains more than one entry with the given key

**Native result:** `bool`.

**Call shape [`mpack_node_map_contains_uint`](../document.lm2#L3247):**

```lm2
document\binary\mpack\mpack_node_map_contains_uint(input_node input_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1888)

Source: [mpack-node.h:1420](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1420) · [mpack-node.h:1430](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1430)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_map_contains_uint](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1430)


<a id="method-capi_e1688af0beb96e2f"></a>
## `mpack_node_map_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `size_t`.

```c
size_t mpack_node_map_count ( mpack_node_t node )
```

Returns the number of key/value pairs in the given map node. Raises mpack_error_type and returns 0 if the given node is not a map.

**Native result:** `size_t`.

**Call shape [`mpack_node_map_count`](../document.lm2#L5777):**

```lm2
document\binary\mpack\mpack_node_map_count(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:2364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2364)

Source: [mpack-node.h:1249](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1249) · [mpack-node.h:1253](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1253)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_map_count](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1253)


<a id="method-capi_62e5d3015c2fde2a"></a>
## `mpack_node_map_cstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `cstr` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_cstr ( mpack_node_t node , const char * cstr )
```

Returns the value node in the given map for the given null-terminated string key.

The key must exist within the map. Use mpack_node_map_cstr_optional() to
check for optional keys.

The key must be unique. An error is flagged if the node has multiple
entries with the given key.

mpack_error_type If the node is not a map
mpack_error_data If the node does not contain exactly one entry with the given key

**Result:** The value node for the given key, or a nil node in case of error

**Call shape [`mpack_node_map_cstr`](../document.lm2#L2915):**

```lm2
document\binary\mpack\mpack_node_map_cstr(input_node input_cstr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1874)

Source: [mpack-node.h:1374](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1374) · [mpack-node.h:1389](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1389)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_map_cstr](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1389)


<a id="method-capi_5dbf72629ba11efd"></a>
## `mpack_node_map_cstr_optional`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `cstr` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_cstr_optional ( mpack_node_t node , const char * cstr )
```

Returns the value node in the given map for the given null-terminated string key, or a missing node if the map does not contain the given key.

The key must be unique. An error is flagged if the node has multiple
entries with the given key.

mpack_error_type If the node is not a map
mpack_error_data If the node contains more than one entry with the given key

**Result:** The value node for the given key, or a missing node if the key does
not exist, or a nil node in case of error

see: mpack_node_is_missing()

**Call shape [`mpack_node_map_cstr_optional`](../document.lm2#L2925):**

```lm2
document\binary\mpack\mpack_node_map_cstr_optional(input_node input_cstr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1879)

Source: [mpack-node.h:1391](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1391) · [mpack-node.h:1406](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1406)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_map_cstr_optional](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1406)


<a id="method-capi_267a029e11ae0277"></a>
## `mpack_node_map_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `num` | `int64_t` | Integer map key to look up. † |

**LMX result type:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_int ( mpack_node_t node , int64_t num )
```

Returns the value node in the given map for the given integer key.

The key must exist within the map. Use mpack_node_map_int_optional() to
check for optional keys.

The key must be unique. An error is flagged if the node has multiple
entries with the given key.

mpack_error_type If the node is not a map
mpack_error_data If the node does not contain exactly one entry with the given key

**Result:** The value node for the given key, or a nil node in case of error

**Call shape [`mpack_node_map_int`](../document.lm2#L3018):**

```lm2
document\binary\mpack\mpack_node_map_int(input_node input_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1850)

Source: [mpack-node.h:1275](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1275) · [mpack-node.h:1289](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1289)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_map_int](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1289)


<a id="method-capi_14c75f56627f68b5"></a>
## `mpack_node_map_int_optional`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `num` | `int64_t` | Integer map key to look up. † |

**LMX result type:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_int_optional ( mpack_node_t node , int64_t num )
```

Returns the value node in the given map for the given integer key, or a missing node if the map does not contain the given key.

The key must be unique. An error is flagged if the node has multiple
entries with the given key.

mpack_error_type If the node is not a map
mpack_error_data If the node contains more than one entry with the given key

**Result:** The value node for the given key, or a missing node if the key does
not exist, or a nil node in case of error

see: mpack_node_is_missing()

**Call shape [`mpack_node_map_int_optional`](../document.lm2#L3028):**

```lm2
document\binary\mpack\mpack_node_map_int_optional(input_node input_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1854)

Source: [mpack-node.h:1291](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1291) · [mpack-node.h:1306](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1306)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_map_int_optional](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1306)


<a id="method-capi_50280feed42a49a1"></a>
## `mpack_node_map_key_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `index` | `size_t` | Zero-based index of a key/value pair in the map. † |

**LMX result type:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_key_at ( mpack_node_t node , size_t index )
```

Returns the key node in the given map at the given index.

A nil node is returned in case of error.

mpack_error_type if the node is not a map
mpack_error_data if the given index is out of bounds

**Native result:** `mpack_node_t`.

**Call shape [`mpack_node_map_key_at`](../document.lm2#L3175):**

```lm2
document\binary\mpack\mpack_node_map_key_at(input_node input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:2394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2394)

Source: [mpack-node.h:1255](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1255) · [mpack-node.h:1263](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1263)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_map_key_at](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1263)


<a id="method-capi_be5967df3d5709d6"></a>
## `mpack_node_map_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `length` | `size_t` | Byte length of the string key, excluding a C-string terminator. † |

**LMX result type:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_str ( mpack_node_t node , const char * str , size_t length )
```

Returns the value node in the given map for the given string key.

The key must exist within the map. Use mpack_node_map_str_optional() to
check for optional keys.

The key must be unique. An error is flagged if the node has multiple
entries with the given key.

mpack_error_type If the node is not a map
mpack_error_data If the node does not contain exactly one entry with the given key

**Result:** The value node for the given key, or a nil node in case of error

**Call shape [`mpack_node_map_str`](../document.lm2#L2979):**

```lm2
document\binary\mpack\mpack_node_map_str(input_node input_str input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1866)

Source: [mpack-node.h:1341](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1341) · [mpack-node.h:1355](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1355)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_map_str](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1355)


<a id="method-capi_3bc6b4d00a11c600"></a>
## `mpack_node_map_str_optional`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `length` | `size_t` | Byte length of the string key, excluding a C-string terminator. † |

**LMX result type:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_str_optional ( mpack_node_t node , const char * str , size_t length )
```

Returns the value node in the given map for the given string key, or a missing node if the map does not contain the given key.

The key must be unique. An error is flagged if the node has multiple
entries with the given key.

mpack_error_type If the node is not a map
mpack_error_data If the node contains more than one entry with the given key

**Result:** The value node for the given key, or a missing node if the key does
not exist, or a nil node in case of error

see: mpack_node_is_missing()

**Call shape [`mpack_node_map_str_optional`](../document.lm2#L2990):**

```lm2
document\binary\mpack\mpack_node_map_str_optional(input_node input_str input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1870)

Source: [mpack-node.h:1357](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1357) · [mpack-node.h:1372](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1372)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_map_str_optional](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1372)


<a id="method-capi_29dfc06e65708c01"></a>
## `mpack_node_map_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `num` | `uint64_t` | Integer map key to look up. † |

**LMX result type:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_uint ( mpack_node_t node , uint64_t num )
```

Returns the value node in the given map for the given unsigned integer key.

The key must exist within the map. Use mpack_node_map_uint_optional() to
check for optional keys.

The key must be unique. An error is flagged if the node has multiple
entries with the given key.

mpack_error_type If the node is not a map
mpack_error_data If the node does not contain exactly one entry with the given key

**Result:** The value node for the given key, or a nil node in case of error

**Call shape [`mpack_node_map_uint`](../document.lm2#L3225):**

```lm2
document\binary\mpack\mpack_node_map_uint(input_node input_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1858)

Source: [mpack-node.h:1308](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1308) · [mpack-node.h:1322](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1322)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_map_uint](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1322)


<a id="method-capi_52ed19c92f1e2d73"></a>
## `mpack_node_map_uint_optional`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `num` | `uint64_t` | Integer map key to look up. † |

**LMX result type:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_uint_optional ( mpack_node_t node , uint64_t num )
```

Returns the value node in the given map for the given unsigned integer key, or a missing node if the map does not contain the given key.

The key must be unique. An error is flagged if the node has multiple
entries with the given key.

mpack_error_type If the node is not a map
mpack_error_data If the node contains more than one entry with the given key

**Result:** The value node for the given key, or a missing node if the key does
not exist, or a nil node in case of error

see: mpack_node_is_missing()

**Call shape [`mpack_node_map_uint_optional`](../document.lm2#L3235):**

```lm2
document\binary\mpack\mpack_node_map_uint_optional(input_node input_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1862)

Source: [mpack-node.h:1324](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1324) · [mpack-node.h:1339](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1339)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_map_uint_optional](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1339)


<a id="method-capi_7e696fc0231a534e"></a>
## `mpack_node_map_value_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `index` | `size_t` | Zero-based index of a key/value pair in the map. † |

**LMX result type:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_value_at ( mpack_node_t node , size_t index )
```

Returns the value node in the given map at the given index.

A nil node is returned in case of error.

mpack_error_type if the node is not a map
mpack_error_data if the given index is out of bounds

**Native result:** `mpack_node_t`.

**Call shape [`mpack_node_map_value_at`](../document.lm2#L3182):**

```lm2
document\binary\mpack\mpack_node_map_value_at(input_node input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:2398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2398)

Source: [mpack-node.h:1265](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1265) · [mpack-node.h:1273](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1273)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_map_value_at](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1273)


<a id="method-capi_2ac2e5d68a7d174d"></a>
## `mpack_node_missing`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

```c
void mpack_node_missing ( mpack_node_t node )
```

Checks that the given node indicates a missing node, raising @ref mpack_error_type otherwise.

Use mpack_node_is_missing() to return whether the node is missing.

**Native result:** `void`.

**Call shape [`mpack_node_missing`](../document.lm2#L5891):**

```lm2
document\binary\mpack\mpack_node_missing(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1963)

Source: [mpack-node.h:725](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L725) · [mpack-node.h:731](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L731)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_missing](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L731)


<a id="method-capi_33554f47e6c5a28f"></a>
## `mpack_node_nil`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

```c
void mpack_node_nil ( mpack_node_t node )
```

Checks that the given node is of nil type, raising `mpack_error_type` otherwise.

Use mpack_node_is_nil() to return whether the node is nil.

**Native result:** `void`.

**Call shape [`mpack_node_nil`](../document.lm2#L5897):**

```lm2
document\binary\mpack\mpack_node_nil(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1956)

Source: [mpack-node.h:717](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L717) · [mpack-node.h:723](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L723)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_nil](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L723)


<a id="method-capi_e76dfc26f5fe8800"></a>
## `mpack_node_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

```c
MPACK_INLINE void mpack_node_print ( mpack_node_t node )
```

Deprecated.

**Native result:** `void`.

deprecated: Renamed to mpack_node_print_to_stdout().

**Call shape [`mpack_node_print`](../document.lm2#L5903):**

```lm2
document\binary\mpack\mpack_node_print(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-node.h:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-680)

Source: [mpack-node.h:675](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L675) · [mpack-node.h:680](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L680)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_print](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L680)


<a id="method-capi_2851b6ad43af7e3c"></a>
## `mpack_node_print_to_buffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `buffer` | `@char` | Destination for the formatted diagnostic text. † |
| `buffer_size` | `size_t` | Length or extent of the data referenced by `buffer`. † |

```c
void mpack_node_print_to_buffer ( mpack_node_t node , char * buffer , size_t buffer_size )
```

Converts a node to a pseudo-JSON string for debugging purposes, placing the result in the given buffer with a null-terminator.

If the buffer does not have enough space, the result will be truncated (but
it is guaranteed to be null-terminated.)

This is only available in debug mode, and only if stdio is available (since
it uses snprintf().) It's strictly for debugging purposes.

**Native result:** `void`.

**Call shape [`mpack_node_print_to_buffer`](../document.lm2#L3094):**

```lm2
document\binary\mpack\mpack_node_print_to_buffer(input_node input_buffer input_buffer_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1370)

Source: [mpack-node.h:632](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L632) · [mpack-node.h:642](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L642)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_print_to_buffer](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L642)


<a id="method-capi_3ba239ecef69a9a5"></a>
## `mpack_node_print_to_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `callback` | `mpack_print_callback_t` | Receives successive chunks of the formatted diagnostic text. † |
| `context` | `@` | Application context passed unchanged to the print callback. † |

```c
void mpack_node_print_to_callback ( mpack_node_t node , mpack_print_callback_t callback , void * context )
```

Converts a node to pseudo-JSON for debugging purposes, calling the given callback as many times as is necessary to output the character data.

No null-terminator or trailing newline will be written.

This is only available in debug mode, and only if stdio is available (since
it uses snprintf().) It's strictly for debugging purposes.

**Native result:** `void`.

**Call shape [`mpack_node_print_to_callback`](../document.lm2#L3067):**

```lm2
document\binary\mpack\mpack_node_print_to_callback(input_node input_callback input_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1389)

Source: [mpack-node.h:644](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L644) · [mpack-node.h:653](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L653)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_print_to_callback](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L653)


<a id="method-capi_2acf1e6dcb89e3d6"></a>
## `mpack_node_print_to_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |
| `file` | `@FILE` | C file stream used by the operation. † |

```c
void mpack_node_print_to_file ( mpack_node_t node , FILE * file )
```

Converts a node to pseudo-JSON for debugging purposes and pretty-prints it to the given file.

This is only available in debug mode, and only if stdio is available (since
it uses snprintf().) It's strictly for debugging purposes.

**Native result:** `void`.

**Call shape [`mpack_node_print_to_file`](../document.lm2#L3079):**

```lm2
document\binary\mpack\mpack_node_print_to_file(input_node input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1401)

Source: [mpack-node.h:655](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L655) · [mpack-node.h:662](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L662)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_print_to_file](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L662)


<a id="method-capi_70c1eb797761d023"></a>
## `mpack_node_print_to_stdout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

```c
MPACK_INLINE void mpack_node_print_to_stdout ( mpack_node_t node )
```

Converts a node to pseudo-JSON for debugging purposes and pretty-prints it to stdout.

This is only available in debug mode, and only if stdio is available (since
it uses snprintf().) It's strictly for debugging purposes.

**Native result:** `void`.

**Call shape [`mpack_node_print_to_stdout`](../document.lm2#L5909):**

```lm2
document\binary\mpack\mpack_node_print_to_stdout(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-node.h:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-671)

Source: [mpack-node.h:664](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L664) · [mpack-node.h:671](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L671)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_print_to_stdout](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L671)


<a id="method-capi_a819f082658d0cf9"></a>
## `mpack_node_raw_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `uint64_t`.

```c
uint64_t mpack_node_raw_double ( mpack_node_t node )
```

Returns the double value of the node as a raw uint64_t. The underlying value must be a double, not a float or an integer.

mpack_error_type if the underlying value is not a float or double.

**Native result:** `uint64_t`.

**Call shape [`mpack_node_raw_double`](../document.lm2#L5846):**

```lm2
document\binary\mpack\mpack_node_raw_double(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:2233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2233)

Source: [mpack-node.h:874](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L874) · [mpack-node.h:880](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L880)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_raw_double](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L880)


<a id="method-capi_20cdfb6b3cc0bdbd"></a>
## `mpack_node_raw_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `uint32_t`.

```c
uint32_t mpack_node_raw_float ( mpack_node_t node )
```

Returns the float value of the node as a raw uint32_t. The underlying value must be a float, not a double or an integer.

mpack_error_type if the underlying value is not a float.

**Native result:** `uint32_t`.

**Call shape [`mpack_node_raw_float`](../document.lm2#L5821):**

```lm2
document\binary\mpack\mpack_node_raw_float(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:2220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2220)

Source: [mpack-node.h:864](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L864) · [mpack-node.h:870](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L870)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_raw_float](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L870)


<a id="method-capi_2a24971eefa6d957"></a>
## `mpack_node_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `const_char_ptr`.

```c
const char * mpack_node_str ( mpack_node_t node )
```

Returns a pointer to the data contained by this node, ensuring the node is a string.

**Native result:** `const char *`.

warning: Strings are not null-terminated! Use one of the cstr functions
to get a null-terminated string.

The pointer is valid as long as the data backing the tree is valid.

If this node is not a string, `mpack_error_type` is raised and `NULL` is returned.

see: mpack_node_copy_cstr()
see: mpack_node_cstr_alloc()
see: mpack_node_utf8_cstr_alloc()

**Call shape [`mpack_node_str`](../document.lm2#L5588):**

```lm2
document\binary\mpack\mpack_node_str(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:2285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2285)

Source: [mpack-node.h:1003](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1003) · [mpack-node.h:1018](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1018)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_str](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1018)


<a id="method-capi_f0d4c2e1e347c765"></a>
## `mpack_node_strlen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `size_t`.

```c
size_t mpack_node_strlen ( mpack_node_t node )
```

Returns the length in bytes of the given string node. This does not include any null-terminator.

This returns zero if the tree is in an error state.

If this node is not a str, `mpack_error_type` is raised and zero is returned.

**Native result:** `size_t`.

**Call shape [`mpack_node_strlen`](../document.lm2#L5783):**

```lm2
document\binary\mpack\mpack_node_strlen(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:2274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2274)

Source: [mpack-node.h:993](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L993) · [mpack-node.h:1001](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1001)

**Further reading:** [DevDocs: strlen (related C operation)](https://devdocs.io/c/string/byte/strlen) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_strlen](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1001)


<a id="method-capi_7656a7bc88de37c1"></a>
## `mpack_node_tag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `mpack_tag_t`.

```c
mpack_tag_t mpack_node_tag ( mpack_node_t node )
```

Returns a tag describing the given node, or a nil tag if the tree is in an error state.

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_node_tag`](../document.lm2#L5710):**

```lm2
document\binary\mpack\mpack_node_tag(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1253)

Source: [mpack-node.h:623](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L623) · [mpack-node.h:627](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L627)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_tag](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L627)


<a id="method-capi_f6d20468db03edfc"></a>
## `mpack_node_timestamp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `mpack_timestamp_t`.

```c
mpack_timestamp_t mpack_node_timestamp ( mpack_node_t node )
```

Returns a timestamp.

mpack_error_type if the underlying value is not a timestamp.

Node Value Functions

**Native result:** `mpack_timestamp_t`.

note: This requires `MPACK_EXTENSIONS`.

**Call shape [`mpack_node_timestamp`](../document.lm2#L5720):**

```lm2
document\binary\mpack\mpack_node_timestamp(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1429)

Source: [mpack-node.c:1424](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.c#L1424) · [mpack-node.h:885](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L885) · [mpack-node.h:892](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L892)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_timestamp](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L892)


<a id="method-capi_0a65e8900c78fc0e"></a>
## `mpack_node_timestamp_nanoseconds`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `uint32_t`.

```c
uint32_t mpack_node_timestamp_nanoseconds ( mpack_node_t node )
```

Returns a timestamp's additional nanoseconds.

mpack_error_type if the underlying value is not a timestamp.

**Result:** A nanosecond count between 0 and 999,999,999 inclusive.

note: This requires `MPACK_EXTENSIONS`.

**Call shape [`mpack_node_timestamp_nanoseconds`](../document.lm2#L5828):**

```lm2
document\binary\mpack\mpack_node_timestamp_nanoseconds(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1477)

Source: [mpack-node.h:903](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L903) · [mpack-node.h:911](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L911)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_timestamp_nanoseconds](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L911)


<a id="method-capi_6aa02392b4941388"></a>
## `mpack_node_timestamp_seconds`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `int64_t`.

```c
int64_t mpack_node_timestamp_seconds ( mpack_node_t node )
```

Returns a timestamp's (signed) seconds since 1970-01-01T00:00:00Z.

mpack_error_type if the underlying value is not a timestamp.

**Native result:** `int64_t`.

note: This requires `MPACK_EXTENSIONS`.

**Call shape [`mpack_node_timestamp_seconds`](../document.lm2#L5673):**

```lm2
document\binary\mpack\mpack_node_timestamp_seconds(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1473)

Source: [mpack-node.h:894](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L894) · [mpack-node.h:901](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L901)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_timestamp_seconds](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L901)


<a id="method-capi_1fb98c999c4a5648"></a>
## `mpack_node_true`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

```c
void mpack_node_true ( mpack_node_t node )
```

Checks if the given node is of bool type with value true, raising mpack_error_type otherwise.

**Native result:** `void`.

**Call shape [`mpack_node_true`](../document.lm2#L5915):**

```lm2
document\binary\mpack\mpack_node_true(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1981)

Source: [mpack-node.h:739](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L739) · [mpack-node.h:743](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L743)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_true](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L743)


<a id="method-capi_7de0e2ff9825e9f5"></a>
## `mpack_node_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `mpack_type_t`.

```c
mpack_type_t mpack_node_type ( mpack_node_t node )
```

Returns the type of the node.

**Native result:** `mpack_type_t`.

**Call shape [`mpack_node_type`](../document.lm2#L5730):**

```lm2
document\binary\mpack\mpack_node_type(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1934)

Source: [mpack-node.h:696](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L696) · [mpack-node.h:699](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L699)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_type](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L699)


<a id="method-capi_73c41ffaea13c991"></a>
## `mpack_node_u16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `uint16_t`.

```c
uint16_t mpack_node_u16 ( mpack_node_t node )
```

Returns the 16-bit unsigned value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

**Native result:** `uint16_t`.

**Call shape [`mpack_node_u16`](../document.lm2#L5804):**

```lm2
document\binary\mpack\mpack_node_u16(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:2023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2023)

Source: [mpack-node.h:763](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L763) · [mpack-node.h:767](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L767)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_u16](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L767)


<a id="method-capi_73cc9837de91176b"></a>
## `mpack_node_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `uint32_t`.

```c
uint32_t mpack_node_u32 ( mpack_node_t node )
```

Returns the 32-bit unsigned value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

**Native result:** `uint32_t`.

**Call shape [`mpack_node_u32`](../document.lm2#L5835):**

```lm2
document\binary\mpack\mpack_node_u32(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:2055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2055)

Source: [mpack-node.h:775](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L775) · [mpack-node.h:779](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L779)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_u32](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L779)


<a id="method-capi_fa11fb96ebcf9c2c"></a>
## `mpack_node_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `uint64_t`.

```c
uint64_t mpack_node_u64 ( mpack_node_t node )
```

Returns the 64-bit unsigned value of the node. If this node is not of a compatible type, `mpack_error_type` is raised, and zero is returned.

**Native result:** `uint64_t`.

**Call shape [`mpack_node_u64`](../document.lm2#L5853):**

```lm2
document\binary\mpack\mpack_node_u64(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:2087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2087)

Source: [mpack-node.h:787](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L787) · [mpack-node.h:791](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L791)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_u64](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L791)


<a id="method-capi_5e5a3dff5f1d9352"></a>
## `mpack_node_u8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `uint8_t`.

```c
uint8_t mpack_node_u8 ( mpack_node_t node )
```

Returns the 8-bit unsigned value of the node. If this node is not of a compatible type, `mpack_error_type` is raised and zero is returned.

**Native result:** `uint8_t`.

**Call shape [`mpack_node_u8`](../document.lm2#L5864):**

```lm2
document\binary\mpack\mpack_node_u8(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1991)

Source: [mpack-node.h:751](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L751) · [mpack-node.h:755](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L755)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_u8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L755)


<a id="method-capi_9b568e7f7aa5d815"></a>
## `mpack_node_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | Node in a parsed MessagePack value tree. † |

**LMX result type:** `uint`.

```c
unsigned int mpack_node_uint ( mpack_node_t node )
```

Returns the unsigned int value of the node.

Returns zero if an error occurs.

mpack_error_type If the node is not an integer type or does not fit in the range of an unsigned int

**Native result:** `unsigned int`.

**Call shape [`mpack_node_uint`](../document.lm2#L5793):**

```lm2
document\binary\mpack\mpack_node_uint(input_node)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:2117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-2117)

Source: [mpack-node.h:799](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L799) · [mpack-node.h:806](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L806)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_uint](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L806)


<a id="method-capi_b23aef466c03bc40"></a>
## `mpack_node_utf8_cstr_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `node` | `mpack_node_t` | The node from which to allocate and copy string data |
| `maxsize` | `size_t` | The maximum size to allocate, including the null-terminator |

**LMX result type:** `@char`.

```c
char * mpack_node_utf8_cstr_alloc ( mpack_node_t node , size_t maxsize )
```

Allocates a new null-terminated string using MPACK_MALLOC() with the UTF-8 string contained by this node.

The allocated string must be freed with MPACK_FREE() (or simply free()
if MPack's allocator hasn't been customized.)

mpack_error_type If this node is not a string, is not valid UTF-8,
or contains NUL bytes
mpack_error_too_big If the size of the string plus null-terminator
is larger than the given maximum size
mpack_error_memory If an allocation failure occurs

**Result:** The allocated string, or NULL if any error occurs.

**Call shape [`mpack_node_utf8_cstr_alloc`](../document.lm2#L3211):**

```lm2
document\binary\mpack\mpack_node_utf8_cstr_alloc(input_node input_maxsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1691)

Source: [mpack-node.h:1146](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1146) · [mpack-node.h:1164](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1164)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_node_utf8_cstr_alloc](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1164)


<a id="method-capi_863d677abecce32f"></a>
## `mpack_peek_tag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `mpack_tag_t`.

```c
mpack_tag_t mpack_peek_tag ( mpack_reader_t * reader )
```

Parses the next MessagePack object header (an MPack tag) without advancing the reader.

If an error occurs, the reader is placed in an error state and a
nil tag is returned. If the reader is already in an error state,
a nil tag is returned.

**Native result:** `mpack_tag_t`.

note: Maps in JSON are unordered, so it is recommended not to expect
a specific ordering for your map values in case your data is converted
to/from JSON.

see: mpack_read_tag()
see: mpack_discard()

**Call shape [`mpack_peek_tag`](../document.lm2#L6345):**

```lm2
document\binary\mpack\mpack_peek_tag(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-reader.c:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-976)

Source: [mpack-reader.h:467](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L467) · [mpack-reader.h:482](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L482)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_5adc8578eaba33c6"></a>
## `mpack_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_char_ptr` | Encoded MessagePack data to parse and display as diagnostic text. † |
| `len` | `size_t` | Length in bytes of the encoded MessagePack input. † |

```c
MPACK_INLINE void mpack_print ( const char * data , size_t len )
```

Deprecated.

**Native result:** `void`.

deprecated: Renamed to mpack_print_data_to_stdout().

**Call shape [`mpack_print`](../document.lm2#L2779):**

```lm2
document\binary\mpack\mpack_print(input_data input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-reader.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-879)

Source: [mpack-reader.h:874](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L874) · [mpack-reader.h:879](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L879)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_09c5fbd06acc061d"></a>
## `mpack_print_append`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `print` | `@mpack_print_t` | Diagnostic printer state with its text buffer, callback, and callback context. † |
| `data` | `const_char_ptr` | Diagnostic text bytes to append or send to the output file. † |
| `count` | `size_t` | Number of diagnostic text bytes. † |

```c
void mpack_print_append ( mpack_print_t * print , const char * data , size_t count )
```

**Native result:** `void`.

**Call shape [`mpack_print_append`](../document.lm2#L3483):**

```lm2
document\binary\mpack\mpack_print_append(input_print input_data input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-common.c:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-708)

Source: [mpack-common.h:728](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L728)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_print_append](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L728)


<a id="method-capi_efe7902cc6c20e57"></a>
## `mpack_print_append_cstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `print` | `@mpack_print_t` | Diagnostic printer state with its text buffer, callback, and callback context. † |
| `cstr` | `const_char_ptr` | Character data processed by this text operation. † |

```c
MPACK_INLINE void mpack_print_append_cstr ( mpack_print_t * print , const char * cstr )
```

**Native result:** `void`.

**Call shape [`mpack_print_append_cstr`](../document.lm2#L3470):**

```lm2
document\binary\mpack\mpack_print_append_cstr(input_print input_cstr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-730)

Source: [mpack-common.h:730](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L730)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_print_append_cstr](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L730)


<a id="method-capi_0dfc6ec159c6765e"></a>
## `mpack_print_data_to_buffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_char_ptr` | Encoded MessagePack data to parse and display as diagnostic text. † |
| `data_size` | `size_t` | Length or extent of the data referenced by `data`. † |
| `buffer` | `@char` | Destination for the formatted diagnostic text. † |
| `buffer_size` | `size_t` | Length or extent of the data referenced by `buffer`. † |

```c
void mpack_print_data_to_buffer ( const char * data , size_t data_size , char * buffer , size_t buffer_size )
```

Converts a blob of MessagePack to a pseudo-JSON string for debugging purposes, placing the result in the given buffer with a null-terminator.

If the buffer does not have enough space, the result will be truncated (but
it is guaranteed to be null-terminated.)

This is only available in debug mode, and only if stdio is available (since
it uses snprintf().) It's strictly for debugging purposes.

**Native result:** `void`.

**Call shape [`mpack_print_data_to_buffer`](../document.lm2#L2860):**

```lm2
document\binary\mpack\mpack_print_data_to_buffer(input_data input_data_size input_buffer input_buffer_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-reader.c:1221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-1221)

Source: [mpack-reader.h:830](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L830) · [mpack-reader.h:840](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L840)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_e4ff647658d9177c"></a>
## `mpack_print_data_to_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_char_ptr` | Encoded MessagePack data to parse and display as diagnostic text. † |
| `size` | `size_t` | Length in bytes of the encoded MessagePack input. † |
| `callback` | `mpack_print_callback_t` | Receives successive chunks of the formatted diagnostic text. † |
| `context` | `@` | Application context passed unchanged to the print callback. † |

```c
void mpack_print_data_to_callback ( const char * data , size_t size , mpack_print_callback_t callback , void * context )
```

Converts a node to pseudo-JSON for debugging purposes, calling the given callback as many times as is necessary to output the character data.

No null-terminator or trailing newline will be written.

This is only available in debug mode, and only if stdio is available (since
it uses snprintf().) It's strictly for debugging purposes.

**Native result:** `void`.

**Call shape [`mpack_print_data_to_callback`](../document.lm2#L2829):**

```lm2
document\binary\mpack\mpack_print_data_to_callback(input_data input_size input_callback input_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-reader.c:1240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-1240)

Source: [mpack-reader.h:842](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L842) · [mpack-reader.h:851](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L851)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_ec8e994b6b825516"></a>
## `mpack_print_data_to_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_char_ptr` | Encoded MessagePack data to parse and display as diagnostic text. † |
| `len` | `size_t` | Length in bytes of the encoded MessagePack input. † |
| `file` | `@FILE` | C file stream used by the operation. † |

```c
void mpack_print_data_to_file ( const char * data , size_t len , FILE * file )
```

Converts a blob of MessagePack to pseudo-JSON for debugging purposes and pretty-prints it to the given file.

**Native result:** `void`.

**Call shape [`mpack_print_data_to_file`](../document.lm2#L2843):**

```lm2
document\binary\mpack\mpack_print_data_to_file(input_data input_len input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-reader.c:1252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-1252)

Source: [mpack-reader.h:853](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L853) · [mpack-reader.h:857](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L857)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_1f760cb728faa6ab"></a>
## `mpack_print_data_to_stdout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_char_ptr` | Encoded MessagePack data to parse and display as diagnostic text. † |
| `len` | `size_t` | Length in bytes of the encoded MessagePack input. † |

```c
MPACK_INLINE void mpack_print_data_to_stdout ( const char * data , size_t len )
```

Converts a blob of MessagePack to pseudo-JSON for debugging purposes and pretty-prints it to stdout.

**Native result:** `void`.

**Call shape [`mpack_print_data_to_stdout`](../document.lm2#L2786):**

```lm2
document\binary\mpack\mpack_print_data_to_stdout(input_data input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-reader.h:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-863)

Source: [mpack-reader.h:859](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L859) · [mpack-reader.h:863](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L863)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_fb9c78e4683bccee"></a>
## `mpack_print_file_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@` | FILE stream receiving the diagnostic text. † |
| `data` | `const_char_ptr` | Diagnostic text bytes to append or send to the output file. † |
| `count` | `size_t` | Number of diagnostic text bytes. † |

```c
void mpack_print_file_callback ( void * context , const char * data , size_t count )
```

**Native result:** `void`.

**Call shape [`mpack_print_file_callback`](../document.lm2#L3307):**

```lm2
document\binary\mpack\mpack_print_file_callback(input_context input_data input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-common.c:745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-745)

Source: [mpack-common.h:736](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L736)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_print_file_callback](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L736)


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

**Call shape [`mpack_print_flush`](../document.lm2#L6215):**

```lm2
document\binary\mpack\mpack_print_flush(input_print)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-common.c:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-738)

Source: [mpack-common.h:734](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L734)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_print_flush](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L734)


<a id="method-capi_de464fa28dbcde42"></a>
## `mpack_print_stdfile_to_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@FILE` | C file stream used by the operation. † |
| `callback` | `mpack_print_callback_t` | Receives successive chunks of the formatted diagnostic text. † |
| `context` | `@` | Application context passed unchanged to the print callback. † |

```c
void mpack_print_stdfile_to_callback ( FILE * file , mpack_print_callback_t callback , void * context )
```

Converts the MessagePack contained in the given `FILE*` to pseudo-JSON for debugging purposes, calling the given callback as many times as is necessary to output the character data.

**Native result:** `void`.

**Call shape [`mpack_print_stdfile_to_callback`](../document.lm2#L3294):**

```lm2
document\binary\mpack\mpack_print_stdfile_to_callback(input_file input_callback input_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-reader.c:1269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-1269)

Source: [mpack-reader.h:867](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L867) · [mpack-reader.h:872](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L872)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_675fd5820161b808"></a>
## `mpack_read_bytes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | The MPack reader |
| `p` | `@char` | The buffer in which to copy the bytes |
| `count` | `size_t` | The number of bytes to read |

```c
void mpack_read_bytes ( mpack_reader_t * reader , char * p , size_t count )
```

Reads bytes from a string, binary blob or extension object, copying them into the given buffer.

A str, bin or ext must have been opened by a call to mpack_read_tag()
which yielded one of these types, or by a call to an expect function
such as mpack_expect_str() or mpack_expect_bin().

If an error occurs, the buffer contents are undefined.

This can be called multiple times for a single str, bin or ext
to read the data in chunks. The total data read must add up
to the size of the object.

**Native result:** `void`.

**Call shape [`mpack_read_bytes`](../document.lm2#L4016):**

```lm2
document\binary\mpack\mpack_read_bytes(input_reader input_p input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-reader.c:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-441)

Source: [mpack-reader.h:499](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L499) · [mpack-reader.h:517](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L517)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_a1ec6f051041eb91"></a>
## `mpack_read_bytes_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `count` | `size_t` | Number of payload bytes to read, skip, or test for an in-place read. † |

**LMX result type:** `@char`.

```c
MPACK_INLINE char * mpack_read_bytes_alloc ( mpack_reader_t * reader , size_t count )
```

Reads bytes from a string, binary blob or extension object, allocating storage for them and returning the allocated pointer.

The allocated string must be freed with MPACK_FREE() (or simply free()
if MPack's allocator hasn't been customized.)

Returns NULL if any error occurs, or if count is zero.

**Native result:** `char *`.

**Call shape [`mpack_read_bytes_alloc`](../document.lm2#L4270):**

```lm2
document\binary\mpack\mpack_read_bytes_alloc(input_reader input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-reader.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-621)

Source: [mpack-reader.h:612](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L612) · [mpack-reader.h:621](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L621)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_a4699eac5684a223"></a>
## `mpack_read_bytes_alloc_impl`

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

This can optionally add a null-terminator, but it does not check whether the data contains null bytes. This must be done separately in a cstring read function (possibly as part of a UTF-8 check.)

**Native result:** `char *`.

**Call shape [`mpack_read_bytes_alloc_impl`](../document.lm2#L4333):**

```lm2
document\binary\mpack\mpack_read_bytes_alloc_impl(input_reader input_count input_null_terminated)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-reader.c:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-508)

Source: [mpack-reader.h:606](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L606) · [mpack-reader.h:609](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L609)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_b39737ed81988f2d"></a>
## `mpack_read_bytes_inplace`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `count` | `size_t` | Number of payload bytes to read, skip, or test for an in-place read. † |

**LMX result type:** `const_char_ptr`.

```c
const char * mpack_read_bytes_inplace ( mpack_reader_t * reader , size_t count )
```

Reads bytes from a string, binary blob or extension object in-place in the buffer. This can be used to avoid copying the data.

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

**Native result:** `const char *`.

see: mpack_should_read_bytes_inplace()

**Call shape [`mpack_read_bytes_inplace`](../document.lm2#L4206):**

```lm2
document\binary\mpack\mpack_read_bytes_inplace(input_reader input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-reader.c:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-564)

Source: [mpack-reader.h:626](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L626) · [mpack-reader.h:656](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L656)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_9615a53f959fe922"></a>
## `mpack_read_cstr`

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

Reads bytes from a string, ensures that the string contains no NUL bytes, copies the bytes into the given buffer and adds a null-terminator.

A string must have been opened by a call to mpack_read_tag() which
yielded a string, or by a call to an expect function such as
mpack_expect_str().

The given byte count must match the size of the string as returned
by the tag or expect function. The string will only be copied if
the buffer is large enough to store it.

If an error occurs, the buffer will contain an empty string.

mpack_error_too_big if the string plus null-terminator is larger than the given buffer size
mpack_error_type if the string contains a null byte.

**Native result:** `void`.

note: If you know the object will be a string before reading it,
it is highly recommended to use mpack_expect_cstr() instead.
Alternatively you could use mpack_peek_tag() and call
mpack_expect_cstr() if it's a string.

see: mpack_peek_tag()
see: mpack_expect_cstr()
see: mpack_expect_utf8_cstr()

**Call shape [`mpack_read_cstr`](../document.lm2#L4050):**

```lm2
document\binary\mpack\mpack_read_cstr(input_reader input_buf input_buffer_size input_byte_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-reader.c:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-476)

Source: [mpack-reader.h:544](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L544) · [mpack-reader.h:570](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L570)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_f6cc7b7f97944949"></a>
## `mpack_read_native`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `p` | `@char` | Destination for decoded payload bytes; C-string variants append a terminating zero. † |
| `count` | `size_t` | Number of payload bytes to read, skip, or test for an in-place read. † |

```c
MPACK_INLINE void mpack_read_native ( mpack_reader_t * reader , char * p , size_t count )
```

Reads count bytes into p, deferring to mpack_read_native_straddle() if more bytes are needed than are available in the buffer.

**Native result:** `void`.

**Call shape [`mpack_read_native`](../document.lm2#L4025):**

```lm2
document\binary\mpack\mpack_read_native(input_reader input_p input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-reader.h:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-918)

Source: [mpack-reader.h:916](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L916) · [mpack-reader.h:918](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L918)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_41edf4a40ada7cae"></a>
## `mpack_read_native_straddle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `p` | `@char` | Destination for decoded payload bytes; C-string variants append a terminating zero. † |
| `count` | `size_t` | Number of payload bytes to read, skip, or test for an in-place read. † |

```c
void mpack_read_native_straddle ( mpack_reader_t * reader , char * p , size_t count )
```

Reads count bytes into p. Used when there are not enough bytes left in the buffer to satisfy a read.

**Native result:** `void`.

**Call shape [`mpack_read_native_straddle`](../document.lm2#L4033):**

```lm2
document\binary\mpack\mpack_read_native_straddle(input_reader input_p input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-reader.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-294)

Source: [mpack-reader.c:292](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.c#L292) · [mpack-reader.h:914](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L914)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_927f3a2034dcf784"></a>
## `mpack_read_tag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `mpack_tag_t`.

```c
mpack_tag_t mpack_read_tag ( mpack_reader_t * reader )
```

Reads a MessagePack object header (an MPack tag.)

If an error occurs, the reader is placed in an error state and a
nil tag is returned. If the reader is already in an error state,
a nil tag is returned.

If the type is compound (i.e. is a map, array, string, binary or
extension type), additional reads are required to get the contained
data, and the corresponding done function must be called when done.

**Native result:** `mpack_tag_t`.

note: Maps in JSON are unordered, so it is recommended not to expect
a specific ordering for your map values in case your data is converted
to/from JSON.

see: mpack_read_bytes()
see: mpack_done_array()
see: mpack_done_map()
see: mpack_done_str()
see: mpack_done_bin()
see: mpack_done_ext()

**Call shape [`mpack_read_tag`](../document.lm2#L6351):**

```lm2
document\binary\mpack\mpack_read_tag(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-reader.c:933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-933)

Source: [mpack-reader.h:443](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L443) · [mpack-reader.h:465](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L465)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_fdf53eb3fd9766f4"></a>
## `mpack_read_timestamp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `size` | `size_t` | Length in bytes of the timestamp extension payload already read from its tag. † |

**LMX result type:** `mpack_timestamp_t`.

```c
mpack_timestamp_t mpack_read_timestamp ( mpack_reader_t * reader , size_t size )
```

Reads a timestamp contained in an ext object of the given size, closing the ext type.

An ext object of exttype `MPACK_EXTTYPE_TIMESTAMP` must have been opened
by a call to e.g. mpack_read_tag() or mpack_expect_ext().

You must NOT call mpack_done_ext() after calling this. A timestamp ext
object can only contain a single timestamp value, so this calls
mpack_done_ext() automatically.

mpack_error_invalid if the size is not one of the supported
timestamp sizes, or if the nanoseconds are out of range.

**Native result:** `mpack_timestamp_t`.

note: This requires `MPACK_EXTENSIONS`.

**Call shape [`mpack_read_timestamp`](../document.lm2#L4317):**

```lm2
document\binary\mpack\mpack_read_timestamp(input_reader input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-reader.c:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-1035)

Source: [mpack-reader.h:713](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L713) · [mpack-reader.h:729](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L729)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_cf8a083eca503f7d"></a>
## `mpack_read_utf8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `p` | `@char` | Destination for decoded payload bytes; C-string variants append a terminating zero. † |
| `byte_count` | `size_t` | Amount of data measured in bytes. † |

```c
void mpack_read_utf8 ( mpack_reader_t * reader , char * p , size_t byte_count )
```

Reads bytes from a string, ensures that the string is valid UTF-8, and copies the bytes into the given buffer.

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

**Native result:** `void`.

**Call shape [`mpack_read_utf8`](../document.lm2#L4003):**

```lm2
document\binary\mpack\mpack_read_utf8(input_reader input_p input_byte_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-reader.c:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-447)

Source: [mpack-reader.h:519](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L519) · [mpack-reader.h:542](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L542)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_7bb9e3119a3a22ba"></a>
## `mpack_read_utf8_cstr`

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

Reads bytes from a string, ensures that the string is valid UTF-8 with no NUL bytes, copies the bytes into the given buffer and adds a null-terminator.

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

**Native result:** `void`.

note: If you know the object will be a string before reading it,
it is highly recommended to use mpack_expect_utf8_cstr() instead.
Alternatively you could use mpack_peek_tag() and call
mpack_expect_utf8_cstr() if it's a string.

see: mpack_peek_tag()
see: mpack_expect_utf8_cstr()

**Call shape [`mpack_read_utf8_cstr`](../document.lm2#L4060):**

```lm2
document\binary\mpack\mpack_read_utf8_cstr(input_reader input_buf input_buffer_size input_byte_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-reader.c:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-486)

Source: [mpack-reader.h:572](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L572) · [mpack-reader.h:602](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L602)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_ee785aa1eca1d1da"></a>
## `mpack_read_utf8_inplace`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `count` | `size_t` | Number of payload bytes to read, skip, or test for an in-place read. † |

**LMX result type:** `const_char_ptr`.

```c
const char * mpack_read_utf8_inplace ( mpack_reader_t * reader , size_t count )
```

Reads bytes from a string in-place in the buffer and ensures they are valid UTF-8. This can be used to avoid copying the data.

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

**Native result:** `const char *`.

see: mpack_should_read_bytes_inplace()

**Call shape [`mpack_read_utf8_inplace`](../document.lm2#L4214):**

```lm2
document\binary\mpack\mpack_read_utf8_inplace(input_reader input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-reader.c:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-569)

Source: [mpack-reader.h:658](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L658) · [mpack-reader.h:692](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L692)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_d54be581eb873cb0"></a>
## `mpack_reader_context`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `@`.

```c
MPACK_INLINE void * mpack_reader_context ( mpack_reader_t * reader )
```

Returns the custom context for reader callbacks.

**Native result:** `void *`.

see: mpack_reader_set_context
see: mpack_reader_set_fill
see: mpack_reader_set_skip

**Call shape [`mpack_reader_context`](../document.lm2#L6381):**

```lm2
document\binary\mpack\mpack_reader_context(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-reader.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-305)

Source: [mpack-reader.h:298](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L298) · [mpack-reader.h:305](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L305)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_f0a8fe877c8a9bdb"></a>
## `mpack_reader_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `mpack_error_t`.

```c
mpack_error_t mpack_reader_destroy ( mpack_reader_t * reader )
```

Cleans up the MPack reader, ensuring that all compound elements have been completely read. Returns the final error state of the reader.

This will assert in tracking mode if the reader is not in an error
state and has any incomplete reads. If you want to cancel reading
in the middle of a document, you need to flag an error on the reader
before destroying it (such as mpack_error_data).

**Native result:** `mpack_error_t`.

see: mpack_read_tag()
see: mpack_reader_flag_error()
see: mpack_error_data

**Call shape [`mpack_reader_destroy`](../document.lm2#L6319):**

```lm2
document\binary\mpack\mpack_reader_destroy(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-reader.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-185)

Source: [mpack-reader.h:260](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L260) · [mpack-reader.h:274](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L274)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_02d8d75f5a0de138"></a>
## `mpack_reader_ensure`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `count` | `size_t` | Minimum number of bytes that must be available in the reader buffer. † |

**LMX result type:** `native_bool`.

```c
MPACK_INLINE bool mpack_reader_ensure ( mpack_reader_t * reader , size_t count )
```

Ensures there are at least `count` bytes left in the data, raising an error and returning false if more data cannot be made available.

**Native result:** `bool`.

**Call shape [`mpack_reader_ensure`](../document.lm2#L4244):**

```lm2
document\binary\mpack\mpack_reader_ensure(input_reader input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-reader.h:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-905)

Source: [mpack-reader.h:900](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L900) · [mpack-reader.h:905](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L905)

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

**Call shape [`mpack_reader_ensure_straddle`](../document.lm2#L4250):**

```lm2
document\binary\mpack\mpack_reader_ensure_straddle(input_reader input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mpack-reader.h:898](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L898)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_f54528396792673e"></a>
## `mpack_reader_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |

**LMX result type:** `mpack_error_t`.

```c
MPACK_INLINE mpack_error_t mpack_reader_error ( mpack_reader_t * reader )
```

Queries the error state of the MPack reader.

If a reader is in an error state, you should discard all data since the
last time the error flag was checked. The error flag cannot be cleared.

**Native result:** `mpack_error_t`.

**Call shape [`mpack_reader_error`](../document.lm2#L6325):**

```lm2
document\binary\mpack\mpack_reader_error(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-reader.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-391)

Source: [mpack-reader.h:385](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L385) · [mpack-reader.h:391](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L391)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_a251d440ae43e8b5"></a>
## `mpack_reader_flag_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `error` | `mpack_error_t` | MPack error code to describe or record in the object's error state. † |

```c
void mpack_reader_flag_error ( mpack_reader_t * reader , mpack_error_t error )
```

Places the reader in the given error state, calling the error callback if one is set.

This allows you to externally flag errors, for example if you are validating
data as you read it.

If the reader is already in an error state, this call is ignored and no
error callback is called.

**Native result:** `void`.

**Call shape [`mpack_reader_flag_error`](../document.lm2#L3807):**

```lm2
document\binary\mpack\mpack_reader_flag_error(input_reader input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-reader.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-213)

Source: [mpack-reader.h:395](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L395) · [mpack-reader.h:405](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L405)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_c5c353a24a8ce9ee"></a>
## `mpack_reader_flag_if_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `error` | `mpack_error_t` | MPack error code to describe or record in the object's error state. † |

**LMX result type:** `mpack_error_t`.

```c
MPACK_INLINE mpack_error_t mpack_reader_flag_if_error ( mpack_reader_t * reader , mpack_error_t error )
```

Places the reader in the given error state if the given error is not mpack_ok, returning the resulting error state of the reader.

This allows you to externally flag errors, for example if you are validating
data as you read it.

If the given error is mpack_ok or if the reader is already in an error state,
this call is ignored and the actual error state of the reader is returned.

**Native result:** `mpack_error_t`.

**Call shape [`mpack_reader_flag_if_error`](../document.lm2#L3796):**

```lm2
document\binary\mpack\mpack_reader_flag_if_error(input_reader input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-reader.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-417)

Source: [mpack-reader.h:407](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L407) · [mpack-reader.h:417](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L417)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2e6b4f7e3f7d3a65"></a>
## `mpack_reader_init`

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

Initializes an MPack reader with the given buffer. The reader does not assume ownership of the buffer, but the buffer must be writeable if a fill function will be used to refill it.

**Native result:** `void`.

**Call shape [`mpack_reader_init`](../document.lm2#L4076):**

```lm2
document\binary\mpack\mpack_reader_init(input_reader input_buffer input_size input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-reader.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-32)

Source: [mpack-reader.h:176](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L176) · [mpack-reader.h:186](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L186)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_e21b7ebab4e06978"></a>
## `mpack_reader_init_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | The MPack reader. |
| `data` | `const_char_ptr` | The data to parse. |
| `count` | `size_t` | The number of bytes pointed to by data. |

```c
void mpack_reader_init_data ( mpack_reader_t * reader , const char * data , size_t count )
```

Initializes an MPack reader to parse a pre-loaded contiguous chunk of data. The reader does not assume ownership of the data.

**Native result:** `void`.

**Call shape [`mpack_reader_init_data`](../document.lm2#L3586):**

```lm2
document\binary\mpack\mpack_reader_init_data(input_reader input_data input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-reader.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-57)

Source: [mpack-reader.h:194](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L194) · [mpack-reader.h:202](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L202)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_1d1b2b0177d3cd17"></a>
## `mpack_reader_init_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `error` | `mpack_error_t` | MPack error code to describe or record in the object's error state. † |

```c
void mpack_reader_init_error ( mpack_reader_t * reader , mpack_error_t error )
```

Initializes an MPack reader directly into an error state. Use this if you are writing a wrapper to mpack_reader_init() which can fail its setup.

**Native result:** `void`.

**Call shape [`mpack_reader_init_error`](../document.lm2#L3815):**

```lm2
document\binary\mpack\mpack_reader_init_error(input_reader input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-reader.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-49)

Source: [mpack-reader.h:188](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L188) · [mpack-reader.h:192](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L192)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_ddea6cdbba07c56b"></a>
## `mpack_reader_init_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `filename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

```c
MPACK_INLINE void mpack_reader_init_file ( mpack_reader_t * reader , const char * filename )
```

Deprecated.

**Native result:** `void`.

deprecated: Renamed to mpack_reader_init_filename().

**Call shape [`mpack_reader_init_file`](../document.lm2#L3506):**

```lm2
document\binary\mpack\mpack_reader_init_file(input_reader input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-reader.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-217)

Source: [mpack-reader.h:212](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L212) · [mpack-reader.h:217](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L217)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_a09420e7a56f0e54"></a>
## `mpack_reader_init_filename`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `filename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

```c
void mpack_reader_init_filename ( mpack_reader_t * reader , const char * filename )
```

Initializes an MPack reader that reads from a file.

The file will be automatically opened and closed by the reader.

**Native result:** `void`.

**Call shape [`mpack_reader_init_filename`](../document.lm2#L3513):**

```lm2
document\binary\mpack\mpack_reader_init_filename(input_reader input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-reader.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-172)

Source: [mpack-reader.h:205](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L205) · [mpack-reader.h:210](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L210)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_eb42b1da50ca6f79"></a>
## `mpack_reader_init_stdfile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | The MPack reader. |
| `stdfile` | `@FILE` | The FILE. |
| `close_when_done` | `native_bool` | If true, fclose() will be called on the FILE when it is no longer needed. If false, the file will not be closed when reading is done. |

```c
void mpack_reader_init_stdfile ( mpack_reader_t * reader , FILE * stdfile , bool close_when_done )
```

Initializes an MPack reader that reads from a libc FILE. This can be used to read from stdin, or from a file opened separately.

**Native result:** `void`.

warning: The reader is buffered. It will read data in advance of parsing it,
and it may read more data than it parsed. See mpack_reader_remaining() to
access the extra data.

**Call shape [`mpack_reader_init_stdfile`](../document.lm2#L3931):**

```lm2
document\binary\mpack\mpack_reader_init_stdfile(input_reader input_stdfile input_close_when_done)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-reader.c:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-150)

Source: [mpack-reader.h:221](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L221) · [mpack-reader.h:235](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L235)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2ecef6c77da38e70"></a>
## `mpack_reader_remaining`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | The MPack reader from which to query remaining data. |
| `data` | `const_char_ptr_ptr` | [out] A pointer to the remaining data, or NULL. |

**LMX result type:** `size_t`.

```c
size_t mpack_reader_remaining ( mpack_reader_t * reader , const char * * data )
```

Returns bytes left in the reader's buffer.

If you are done reading MessagePack data but there is other interesting data
following it, the reader may have buffered too much data. The number of bytes
remaining in the buffer and a pointer to the position of those bytes can be
queried here.

If you know the length of the MPack chunk beforehand, it's better to instead
have your fill function limit the data it reads so that the reader does not
have extra data. In this case you can simply check that this returns zero.

Returns 0 if the reader is in an error state.

**Result:** The number of bytes remaining in the buffer.

**Call shape [`mpack_reader_remaining`](../document.lm2#L3571):**

```lm2
document\binary\mpack\mpack_reader_remaining(input_reader input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-reader.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-199)

Source: [mpack-reader.h:423](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L423) · [mpack-reader.h:441](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L441)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_8e4db64feb283ff9"></a>
## `mpack_reader_set_context`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | The MPack reader. |
| `context` | `@` | User data to pass to the reader callbacks. |

```c
MPACK_INLINE void mpack_reader_set_context ( mpack_reader_t * reader , void * context )
```

Sets the custom pointer to pass to the reader callbacks, such as fill or teardown.

**Native result:** `void`.

see: mpack_reader_context()

**Call shape [`mpack_reader_set_context`](../document.lm2#L3915):**

```lm2
document\binary\mpack\mpack_reader_set_context(input_reader input_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-reader.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-294)

Source: [mpack-reader.h:285](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L285) · [mpack-reader.h:294](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L294)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_87144ef21b8a653b"></a>
## `mpack_reader_set_error_handler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | The MPack reader. |
| `error_fn` | `mpack_reader_error_t` | The function to call when an error is flagged on the reader. |

```c
MPACK_INLINE void mpack_reader_set_error_handler ( mpack_reader_t * reader , mpack_reader_error_t error_fn )
```

Sets the error function to call when an error is flagged on the reader.

This should normally be used with mpack_reader_set_context() to register
a custom pointer to pass to the error function.

See the definition of mpack_reader_error_t for more information about
what you can do from an error callback.

**Native result:** `void`.

see: mpack_reader_error_t

**Call shape [`mpack_reader_set_error_handler`](../document.lm2#L3827):**

```lm2
document\binary\mpack\mpack_reader_set_error_handler(input_reader input_error_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-reader.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-359)

Source: [mpack-reader.h:346](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L346) · [mpack-reader.h:359](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L359)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_03394e2272c173ed"></a>
## `mpack_reader_set_fill`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | The MPack reader. |
| `fill` | `mpack_reader_fill_t` | The function to fetch additional data into the buffer. |

```c
void mpack_reader_set_fill ( mpack_reader_t * reader , mpack_reader_fill_t fill )
```

Sets the fill function to refill the data buffer when it runs out of data.

If no fill function is used, truncated MessagePack data results in
mpack_error_invalid (since the buffer is assumed to contain a
complete MessagePack object.)

If a fill function is used, truncated MessagePack data usually
results in mpack_error_io (since the fill function fails to get
the missing data.)

This should normally be used with mpack_reader_set_context() to register
a custom pointer to pass to the fill function.

**Native result:** `void`.

**Call shape [`mpack_reader_set_fill`](../document.lm2#L3839):**

```lm2
document\binary\mpack\mpack_reader_set_fill(input_reader input_fill)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-reader.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-72)

Source: [mpack-reader.h:309](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L309) · [mpack-reader.h:326](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L326)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_c2ba0969be333332"></a>
## `mpack_reader_set_skip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | The MPack reader. |
| `skip` | `mpack_reader_skip_t` | The function to discard bytes from the source stream. |

```c
void mpack_reader_set_skip ( mpack_reader_t * reader , mpack_reader_skip_t skip )
```

Sets the skip function to discard bytes from the source stream.

It's not necessary to implement this function. If the stream is not
seekable, don't set a skip callback. The reader will fall back to
using the fill function instead.

This should normally be used with mpack_reader_set_context() to register
a custom pointer to pass to the skip function.

The skip function is ignored in size-optimized builds to reduce code
size. Data will be skipped with the fill function when necessary.

**Native result:** `void`.

**Call shape [`mpack_reader_set_skip`](../document.lm2#L3851):**

```lm2
document\binary\mpack\mpack_reader_set_skip(input_reader input_skip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-reader.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-92)

Source: [mpack-reader.h:328](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L328) · [mpack-reader.h:344](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L344)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_4809df38bfd0bd91"></a>
## `mpack_reader_set_teardown`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | The MPack reader. |
| `teardown` | `mpack_reader_teardown_t` | The function to call when the reader is destroyed. |

```c
MPACK_INLINE void mpack_reader_set_teardown ( mpack_reader_t * reader , mpack_reader_teardown_t teardown )
```

Sets the teardown function to call when the reader is destroyed.

This should normally be used with mpack_reader_set_context() to register
a custom pointer to pass to the teardown function.

**Native result:** `void`.

**Call shape [`mpack_reader_set_teardown`](../document.lm2#L3863):**

```lm2
document\binary\mpack\mpack_reader_set_teardown(input_reader input_teardown)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-reader.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-372)

Source: [mpack-reader.h:363](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L363) · [mpack-reader.h:372](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L372)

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

**Call shape [`mpack_reader_track_bytes`](../document.lm2#L4225):**

```lm2
document\binary\mpack\mpack_reader_track_bytes(input_reader input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-reader.h:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-944)

Source: [mpack-reader.h:944](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L944)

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

**Call shape [`mpack_reader_track_element`](../document.lm2#L6330):**

```lm2
document\binary\mpack\mpack_reader_track_element(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-reader.h:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-936)

Source: [mpack-reader.h:936](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L936)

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

**Call shape [`mpack_reader_track_peek_element`](../document.lm2#L6335):**

```lm2
document\binary\mpack\mpack_reader_track_peek_element(input_reader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-reader.h:940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-940)

Source: [mpack-reader.h:940](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L940)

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

**Call shape [`mpack_reader_track_str_bytes_all`](../document.lm2#L4231):**

```lm2
document\binary\mpack\mpack_reader_track_str_bytes_all(input_reader input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-reader.h:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-949)

Source: [mpack-reader.h:949](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L949)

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

**Call shape [`mpack_realloc`](../document.lm2#L3349):**

```lm2
document\binary\mpack\mpack_realloc(input_old_ptr input_used_size input_new_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-platform.c:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-204)

**Implementation in header:** [mpack-platform.h:1817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=en#line-1817)

Source: [mpack-platform.h:1822](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1822)

**Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_847b2dbd2ac695ee"></a>
## `mpack_shorten_raw_double_to_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `uint64_t` | Binary64 bit pattern to convert to a binary32 bit pattern. † |

**LMX result type:** `float`.

```c
MPACK_INLINE float mpack_shorten_raw_double_to_float ( uint64_t d )
```

Performs a manual shortening conversion on the raw 64-bit representation of a double. This is useful for parsing doubles on platforms that only support floats (such as AVR.)

The significand is truncated rather than rounded and subnormal numbers are
set to 0 so this may not be quite as accurate as a real double-to-float
conversion.

**Native result:** `float`.

**Call shape [`mpack_shorten_raw_double_to_float`](../document.lm2#L6917):**

```lm2
document\binary\mpack\mpack_shorten_raw_double_to_float(input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:1007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-1007)

Source: [mpack-common.h:998](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L998) · [mpack-common.h:1007](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1007)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_shorten_raw_double_to_float](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1007)


<a id="method-capi_c61408ee6c15329f"></a>
## `mpack_should_read_bytes_inplace`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `count` | `size_t` | Number of payload bytes to read, skip, or test for an in-place read. † |

**LMX result type:** `native_bool`.

```c
MPACK_INLINE bool mpack_should_read_bytes_inplace ( mpack_reader_t * reader , size_t count )
```

Returns true if it's a good idea to read the given number of bytes in-place.

If the read will be larger than some small fraction of the buffer size,
this will return false to avoid shuffling too much data back and forth
in the buffer.

Use this if you're expecting arbitrary size data, and you want to read
in-place for the best performance when possible but will fall back to
a normal read if the data is too large.

**Native result:** `bool`.

see: mpack_read_bytes_inplace()

**Call shape [`mpack_should_read_bytes_inplace`](../document.lm2#L4257):**

```lm2
document\binary\mpack\mpack_should_read_bytes_inplace(input_reader input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-reader.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=en#line-708)

Source: [mpack-reader.h:694](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L694) · [mpack-reader.h:708](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L708)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_8a3379c356e9cefb"></a>
## `mpack_skip_bytes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reader` | `@mpack_reader_t` | MessagePack reader and its decoding state. † |
| `count` | `size_t` | Number of payload bytes to read, skip, or test for an in-place read. † |

```c
void mpack_skip_bytes ( mpack_reader_t * reader , size_t count )
```

Skips bytes from the underlying stream. This is used only to skip the contents of a string, binary blob or extension object.

**Native result:** `void`.

**Call shape [`mpack_skip_bytes`](../document.lm2#L4282):**

```lm2
document\binary\mpack\mpack_skip_bytes(input_reader input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-reader.c:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=en#line-395)

Source: [mpack-reader.h:493](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L493) · [mpack-reader.h:497](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L497)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_fb45552f692c8c72"></a>
## `mpack_start_array`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `count` | `uint32_t` | Number of array elements declared or required for this MessagePack container. † |

```c
void mpack_start_array ( mpack_writer_t * writer , uint32_t count )
```

Opens an array.

`count` elements must follow, and mpack_finish_array() must be called
when done.

If you do not know the number of elements to be written ahead of time, call
mpack_build_array() instead.

**Native result:** `void`.

see: mpack_finish_array()
see: mpack_build_array() to count the number of elements automatically

**Call shape [`mpack_start_array`](../document.lm2#L5423):**

```lm2
document\binary\mpack\mpack_start_array(input_writer input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:1143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1143)

Source: [mpack-writer.h:676](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L676) · [mpack-writer.h:688](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L688)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_ff07501cb1ac410a"></a>
## `mpack_start_bin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `count` | `uint32_t` | Length of the payload or compared string in bytes, excluding any C-string terminator. † |

```c
void mpack_start_bin ( mpack_writer_t * writer , uint32_t count )
```

Opens a binary blob. `count` bytes should be written with calls to mpack_write_bytes(), and mpack_finish_bin() should be called when done.

**Native result:** `void`.

**Call shape [`mpack_start_bin`](../document.lm2#L5431):**

```lm2
document\binary\mpack\mpack_start_bin(input_writer input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:1202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1202)

Source: [mpack-writer.h:979](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L979) · [mpack-writer.h:984](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L984)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_e3ccc3e330654e04"></a>
## `mpack_start_ext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `exttype` | `int8_t` | Signed extension type identifier encoded with this payload. † |
| `count` | `uint32_t` | Length of the payload or compared string in bytes, excluding any C-string terminator. † |

```c
void mpack_start_ext ( mpack_writer_t * writer , int8_t exttype , uint32_t count )
```

Opens an extension type. `count` bytes should be written with calls to mpack_write_bytes(), and mpack_finish_ext() should be called when done.

Extension types [0, 127] are available for application-specific types. Extension
types [-128, -1] are reserved for future extensions of MessagePack.

**Native result:** `void`.

note: This requires `MPACK_EXTENSIONS`.

**Call shape [`mpack_start_ext`](../document.lm2#L5185):**

```lm2
document\binary\mpack\mpack_start_ext(input_writer input_exttype input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:1209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1209)

Source: [mpack-writer.h:987](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L987) · [mpack-writer.h:997](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L997)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_bd2f290699c30e4c"></a>
## `mpack_start_map`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `count` | `uint32_t` | Number of key/value pairs declared or required for this MessagePack container. † |

```c
void mpack_start_map ( mpack_writer_t * writer , uint32_t count )
```

Opens a map.

`count * 2` elements must follow, and mpack_finish_map() must be called
when done.

If you do not know the number of elements to be written ahead of time, call
mpack_build_map() instead.

Remember that while map elements in MessagePack are implicitly ordered,
they are not ordered in JSON. If you need elements to be read back
in the order they are written, consider use an array instead.

**Native result:** `void`.

see: mpack_finish_map()
see: mpack_build_map() to count the number of key/value pairs automatically

**Call shape [`mpack_start_map`](../document.lm2#L5438):**

```lm2
document\binary\mpack\mpack_start_map(input_writer input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:1150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1150)

Source: [mpack-writer.h:690](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L690) · [mpack-writer.h:706](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L706)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_bb8280610c50e2db"></a>
## `mpack_start_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `count` | `uint32_t` | Length of the payload or compared string in bytes, excluding any C-string terminator. † |

```c
void mpack_start_str ( mpack_writer_t * writer , uint32_t count )
```

Opens a string. `count` bytes should be written with calls to mpack_write_bytes(), and mpack_finish_str() should be called when done.

To write an entire string at once, use mpack_write_str() or
mpack_write_cstr() instead.

MPack does not care about the underlying encoding, but UTF-8 is highly
recommended, especially for compatibility with JSON.

**Native result:** `void`.

**Call shape [`mpack_start_str`](../document.lm2#L5446):**

```lm2
document\binary\mpack\mpack_start_str(input_writer input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:1196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1196)

Source: [mpack-writer.h:966](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L966) · [mpack-writer.h:977](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L977)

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

**Call shape [`mpack_store_double`](../document.lm2#L3360):**

```lm2
document\binary\mpack\mpack_store_double(input_p input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-986)

Source: [mpack-common.h:986](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L986)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_store_double](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L986)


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

**Call shape [`mpack_store_float`](../document.lm2#L3371):**

```lm2
document\binary\mpack\mpack_store_float(input_p input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-974)

Source: [mpack-common.h:974](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L974)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_store_float](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L974)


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

**Call shape [`mpack_store_i16`](../document.lm2#L3382):**

```lm2
document\binary\mpack\mpack_store_i16(input_p input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-943)

Source: [mpack-common.h:943](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L943)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_store_i16](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L943)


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

**Call shape [`mpack_store_i32`](../document.lm2#L3393):**

```lm2
document\binary\mpack\mpack_store_i32(input_p input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-944)

Source: [mpack-common.h:944](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L944)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_store_i32](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L944)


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

**Call shape [`mpack_store_i64`](../document.lm2#L3404):**

```lm2
document\binary\mpack\mpack_store_i64(input_p input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-945)

Source: [mpack-common.h:945](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L945)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_store_i64](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L945)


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

**Call shape [`mpack_store_i8`](../document.lm2#L3415):**

```lm2
document\binary\mpack\mpack_store_i8(input_p input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-942)

Source: [mpack-common.h:942](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L942)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_store_i8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L942)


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

**Call shape [`mpack_store_u16`](../document.lm2#L3426):**

```lm2
document\binary\mpack\mpack_store_u16(input_p input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-897)

Source: [mpack-common.h:897](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L897)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_store_u16](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L897)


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

**Call shape [`mpack_store_u32`](../document.lm2#L3437):**

```lm2
document\binary\mpack\mpack_store_u32(input_p input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-908)

Source: [mpack-common.h:908](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L908)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_store_u32](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L908)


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

**Call shape [`mpack_store_u64`](../document.lm2#L3448):**

```lm2
document\binary\mpack\mpack_store_u64(input_p input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-921)

Source: [mpack-common.h:921](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L921)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_store_u64](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L921)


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

**Call shape [`mpack_store_u8`](../document.lm2#L3459):**

```lm2
document\binary\mpack\mpack_store_u8(input_p input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-892)

Source: [mpack-common.h:892](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L892)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_store_u8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L892)


<a id="method-capi_e929009c2c9d9af3"></a>
## `mpack_str_check_no_null`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `bytes` | `size_t` | Amount of data measured in bytes. † |

**LMX result type:** `native_bool`.

```c
bool mpack_str_check_no_null ( const char * str , size_t bytes )
```

Returns true if the given string has no null bytes.

**Native result:** `bool`.

**Call shape [`mpack_str_check_no_null`](../document.lm2#L2798):**

```lm2
document\binary\mpack\mpack_str_check_no_null(input_str input_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-common.c:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-699)

Source: [mpack-common.h:1174](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1174) · [mpack-common.h:1177](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1177)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_str_check_no_null](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1177)


<a id="method-capi_7c2f294203b31359"></a>
## `mpack_strlen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_char_ptr` | Zero-terminated string whose byte length is measured. † |

**LMX result type:** `size_t`.

```c
size_t mpack_strlen ( const char * s )
```

**Native result:** `size_t`.

**Call shape [`mpack_strlen`](../document.lm2#L2692):**

```lm2
document\binary\mpack\mpack_strlen(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-platform.c:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=en#line-193)

Source: [mpack-platform.h:1774](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1774)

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

deprecated: Renamed to mpack_tag_make_array().

**Call shape [`mpack_tag_array`](../document.lm2#L2732):**

```lm2
document\binary\mpack\mpack_tag_array(input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-806)

Source: [mpack-common.h:805](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L805) · [mpack-common.h:806](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L806)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_array](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L806)


<a id="method-capi_16462462601c975c"></a>
## `mpack_tag_array_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `@mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

**LMX result type:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_tag_array_count ( mpack_tag_t * tag )
```

Gets the number of elements in an array tag.

This asserts that the type in the tag is `mpack_type_array`. (No check is
performed if MPACK_DEBUG is not set.)

**Native result:** `uint32_t`.

see: mpack_type_array

**Call shape [`mpack_tag_array_count`](../document.lm2#L6576):**

```lm2
document\binary\mpack\mpack_tag_array_count(input_tag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-536)

Source: [mpack-common.h:528](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L528) · [mpack-common.h:536](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L536)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_array_count](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L536)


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

deprecated: Renamed to mpack_tag_make_bin().

**Call shape [`mpack_tag_bin`](../document.lm2#L2746):**

```lm2
document\binary\mpack\mpack_tag_bin(input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-821)

Source: [mpack-common.h:820](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L820) · [mpack-common.h:821](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L821)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_bin](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L821)


<a id="method-capi_ddda060de90c8e35"></a>
## `mpack_tag_bin_length`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `@mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

**LMX result type:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_tag_bin_length ( mpack_tag_t * tag )
```

Gets the length in bytes of a bin-type tag.

This asserts that the type in the tag is `mpack_type_bin`. (No check is
performed if MPACK_DEBUG is not set.)

**Native result:** `uint32_t`.

see: mpack_type_bin

**Call shape [`mpack_tag_bin_length`](../document.lm2#L6582):**

```lm2
document\binary\mpack\mpack_tag_bin_length(input_tag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-575)

Source: [mpack-common.h:567](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L567) · [mpack-common.h:575](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L575)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_bin_length](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L575)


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

deprecated: Renamed to mpack_tag_make_bool().

**Call shape [`mpack_tag_bool`](../document.lm2#L6163):**

```lm2
document\binary\mpack\mpack_tag_bool(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-767)

Source: [mpack-common.h:766](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L766) · [mpack-common.h:767](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L767)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_bool](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L767)


<a id="method-capi_5d1fbdd6b9a35e90"></a>
## `mpack_tag_bool_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `@mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

**LMX result type:** `native_bool`.

```c
MPACK_INLINE bool mpack_tag_bool_value ( mpack_tag_t * tag )
```

Gets the boolean value of a bool-type tag. The tag must be of type @ref mpack_type_bool.

This asserts that the type in the tag is `mpack_type_bool`. (No check is
performed if MPACK_DEBUG is not set.)

**Native result:** `bool`.

**Call shape [`mpack_tag_bool_value`](../document.lm2#L6566):**

```lm2
document\binary\mpack\mpack_tag_bool_value(input_tag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-443)

Source: [mpack-common.h:436](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L436) · [mpack-common.h:443](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L443)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_bool_value](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L443)


<a id="method-capi_11dc1d7811d71460"></a>
## `mpack_tag_bytes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `@mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

**LMX result type:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_tag_bytes ( mpack_tag_t * tag )
```

Gets the length in bytes of a str-, bin- or ext-type tag.

This asserts that the type in the tag is `mpack_type_str`, @ref
mpack_type_bin or `mpack_type_ext`. (No check is performed if MPACK_DEBUG
is not set.)

**Native result:** `uint32_t`.

see: mpack_type_str
see: mpack_type_bin
see: mpack_type_ext

**Call shape [`mpack_tag_bytes`](../document.lm2#L6588):**

```lm2
document\binary\mpack\mpack_tag_bytes(input_tag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-623)

Source: [mpack-common.h:612](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L612) · [mpack-common.h:623](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L623)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_bytes](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L623)


<a id="method-capi_bbc083addf5f7e75"></a>
## `mpack_tag_cmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `left` | `mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |
| `right` | `mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

**LMX result type:** `int`.

```c
int mpack_tag_cmp ( mpack_tag_t left , mpack_tag_t right )
```

Compares two tags with an arbitrary fixed ordering. Returns 0 if the tags are equal, a negative integer if left comes before right, or a positive integer otherwise.

**Native result:** `int`.

warning: The ordering is not guaranteed to be preserved across MPack versions; do
not rely on it in persistent data.

warning: Floating point numbers are compared bit-for-bit, not using the language's
operator==. This means that NaNs with matching representation will compare equal.
This behaviour is up for debate; see comments in the definition of mpack_tag_cmp().

See mpack_tag_equal() for more information on when tags are considered equal.

**Call shape [`mpack_tag_cmp`](../document.lm2#L6009):**

```lm2
document\binary\mpack\mpack_tag_cmp(input_left input_right)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-common.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-80)

Source: [mpack-common.h:652](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L652) · [mpack-common.h:666](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L666)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_cmp](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L666)


<a id="method-capi_a667dfe9e86dceb4"></a>
## `mpack_tag_debug_describe`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |
| `buffer` | `@char` | Destination for the formatted diagnostic text. † |
| `buffer_size` | `size_t` | Length or extent of the data referenced by `buffer`. † |

```c
void mpack_tag_debug_describe ( mpack_tag_t tag , char * buffer , size_t buffer_size )
```

Generates a debug string description of the given tag into the given buffer.

This is only available in debug mode, and only if stdio is available (since
it uses snprintf().) It's strictly for debugging purposes.

**Native result:** `void`.

**Call shape [`mpack_tag_debug_describe`](../document.lm2#L3261):**

```lm2
document\binary\mpack\mpack_tag_debug_describe(input_tag input_buffer input_buffer_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-common.c:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-345)

Source: [mpack-common.h:701](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L701) · [mpack-common.h:707](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L707)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_debug_describe](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L707)


<a id="method-capi_cf9a7b54e64b30b9"></a>
## `mpack_tag_debug_pseudo_json`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |
| `buffer` | `@char` | Destination for the formatted diagnostic text. † |
| `buffer_size` | `size_t` | Length or extent of the data referenced by `buffer`. † |
| `prefix` | `const_char_ptr` | Initial bytes of a binary or extension payload used in the diagnostic preview. † |
| `prefix_size` | `size_t` | Length or extent of the data referenced by `prefix`. † |

```c
void mpack_tag_debug_pseudo_json ( mpack_tag_t tag , char * buffer , size_t buffer_size , const char * prefix , size_t prefix_size )
```

Generates a json-like debug description of the given tag into the given buffer.

This is only available in debug mode, and only if stdio is available (since
it uses snprintf().) It's strictly for debugging purposes.

The prefix is used to print the first few hexadecimal bytes of a bin or ext
type. Pass NULL if not a bin or ext.

**Native result:** `void`.

**Call shape [`mpack_tag_debug_pseudo_json`](../document.lm2#L3279):**

```lm2
document\binary\mpack\mpack_tag_debug_pseudo_json(input_tag input_buffer input_buffer_size input_prefix input_prefix_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-common.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-278)

Source: [mpack-common.h:689](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L689) · [mpack-common.h:698](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L698)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_debug_pseudo_json](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L698)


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

deprecated: Renamed to mpack_tag_make_double().

**Call shape [`mpack_tag_double`](../document.lm2#L2712):**

```lm2
document\binary\mpack\mpack_tag_double(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-800)

Source: [mpack-common.h:799](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L799) · [mpack-common.h:800](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L800)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_double](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L800)


<a id="method-capi_8496173febf5ce3e"></a>
## `mpack_tag_equal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `left` | `mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |
| `right` | `mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

**LMX result type:** `native_bool`.

```c
MPACK_INLINE bool mpack_tag_equal ( mpack_tag_t left , mpack_tag_t right )
```

Compares two tags for equality. Tags are considered equal if the types are compatible and the values (for non-compound types) are equal.

The field width of variable-width fields is ignored (and in fact is not stored
in a tag), and positive numbers in signed integers are considered equal to their
unsigned counterparts. So for example the value 1 stored as a positive fixint
is equal to the value 1 stored in a 64-bit unsigned integer field.

The "extension type" of an extension object is considered part of the value
and must match exactly.

**Native result:** `bool`.

warning: Floating point numbers are compared bit-for-bit, not using the language's
operator==. This means that NaNs with matching representation will compare equal.
This behaviour is up for debate; see comments in the definition of mpack_tag_cmp().

**Call shape [`mpack_tag_equal`](../document.lm2#L6022):**

```lm2
document\binary\mpack\mpack_tag_equal(input_left input_right)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-684)

Source: [mpack-common.h:668](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L668) · [mpack-common.h:684](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L684)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_equal](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L684)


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

deprecated: Renamed to mpack_tag_make_ext().

**Call shape [`mpack_tag_ext`](../document.lm2#L2888):**

```lm2
document\binary\mpack\mpack_tag_ext(input_exttype input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-827)

Source: [mpack-common.h:826](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L826) · [mpack-common.h:827](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L827)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_ext](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L827)


<a id="method-capi_45c40b305d178bf6"></a>
## `mpack_tag_ext_exttype`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `@mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

**LMX result type:** `int8_t`.

```c
MPACK_INLINE int8_t mpack_tag_ext_exttype ( mpack_tag_t * tag )
```

Gets the extension type (exttype) of an ext-type tag.

This asserts that the type in the tag is `mpack_type_ext`. (No check is
performed if MPACK_DEBUG is not set.)

**Native result:** `int8_t`.

note: This requires `MPACK_EXTENSIONS`.

see: mpack_type_ext

**Call shape [`mpack_tag_ext_exttype`](../document.lm2#L6546):**

```lm2
document\binary\mpack\mpack_tag_ext_exttype(input_tag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-606)

Source: [mpack-common.h:596](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L596) · [mpack-common.h:606](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L606)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_ext_exttype](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L606)


<a id="method-capi_b413c11326296a00"></a>
## `mpack_tag_ext_length`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `@mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

**LMX result type:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_tag_ext_length ( mpack_tag_t * tag )
```

Gets the length in bytes of an ext-type tag.

This asserts that the type in the tag is `mpack_type_ext`. (No check is
performed if MPACK_DEBUG is not set.)

**Native result:** `uint32_t`.

note: This requires `MPACK_EXTENSIONS`.

see: mpack_type_ext

**Call shape [`mpack_tag_ext_length`](../document.lm2#L6594):**

```lm2
document\binary\mpack\mpack_tag_ext_length(input_tag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-591)

Source: [mpack-common.h:581](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L581) · [mpack-common.h:591](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L591)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_ext_length](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L591)


<a id="method-capi_3e3b359fa1ff6edb"></a>
## `mpack_tag_false`

### Arguments

No arguments.

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_false ( void )
```

**Native result:** `mpack_tag_t`.

deprecated: Renamed to mpack_tag_make_false().

**Call shape [`mpack_tag_false`](../document.lm2#L6178):**

```lm2
document\binary\mpack\mpack_tag_false()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [mpack-common.h:777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-777)

Source: [mpack-common.h:776](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L776) · [mpack-common.h:777](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L777)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_false](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L777)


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

deprecated: Renamed to mpack_tag_make_float().

**Call shape [`mpack_tag_float`](../document.lm2#L2722):**

```lm2
document\binary\mpack\mpack_tag_float(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-793)

Source: [mpack-common.h:792](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L792) · [mpack-common.h:793](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L793)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_float](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L793)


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

deprecated: Renamed to mpack_tag_make_int().

**Call shape [`mpack_tag_int`](../document.lm2#L2761):**

```lm2
document\binary\mpack\mpack_tag_int(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-782)

Source: [mpack-common.h:781](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L781) · [mpack-common.h:782](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L782)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_int](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L782)


<a id="method-capi_3ba1f55bc3aebff7"></a>
## `mpack_tag_int_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `@mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

**LMX result type:** `int64_t`.

```c
MPACK_INLINE int64_t mpack_tag_int_value ( mpack_tag_t * tag )
```

Gets the signed integer value of an int-type tag.

This asserts that the type in the tag is `mpack_type_int`. (No check is
performed if MPACK_DEBUG is not set.)

**Native result:** `int64_t`.

warning: This does not convert between signed and unsigned tags! A positive
integer may be stored in a tag as either `mpack_type_int` or @ref
mpack_type_uint. You must check the type first; this can only be used if the
type is `mpack_type_int`.

see: mpack_type_int

**Call shape [`mpack_tag_int_value`](../document.lm2#L6536):**

```lm2
document\binary\mpack\mpack_tag_int_value(input_tag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-461)

Source: [mpack-common.h:448](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L448) · [mpack-common.h:461](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L461)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_int_value](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L461)


<a id="method-capi_25667c6f7a638ca4"></a>
## `mpack_tag_make_array`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `count` | `uint32_t` | Number of array elements declared or required for this MessagePack container. † |

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_array ( uint32_t count )
```

Generates an array tag.

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_make_array`](../document.lm2#L6883):**

```lm2
document\binary\mpack\mpack_tag_make_array(input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-374)

Source: [mpack-common.h:373](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L373) · [mpack-common.h:374](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L374)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_make_array](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L374)


<a id="method-capi_6fa76d440c8a4648"></a>
## `mpack_tag_make_bin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `length` | `uint32_t` | Length of the payload or compared string in bytes, excluding any C-string terminator. † |

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_bin ( uint32_t length )
```

Generates a bin tag.

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_make_bin`](../document.lm2#L6899):**

```lm2
document\binary\mpack\mpack_tag_make_bin(input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-398)

Source: [mpack-common.h:397](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L397) · [mpack-common.h:398](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L398)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_make_bin](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L398)


<a id="method-capi_dc4fb3e1a2c63181"></a>
## `mpack_tag_make_bool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `native_bool` | Scalar value encoded in the MessagePack output. † |

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_bool ( bool value )
```

Generates a bool tag.

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_make_bool`](../document.lm2#L6169):**

```lm2
document\binary\mpack\mpack_tag_make_bool(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-306)

Source: [mpack-common.h:305](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L305) · [mpack-common.h:306](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L306)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_make_bool](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L306)


<a id="method-capi_e42ccc50ac8d0c5c"></a>
## `mpack_tag_make_ext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `exttype` | `int8_t` | Signed extension type identifier encoded with this payload. † |
| `length` | `uint32_t` | Length of the payload or compared string in bytes, excluding any C-string terminator. † |

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_ext ( int8_t exttype , uint32_t length )
```

Generates an ext tag.

**Native result:** `mpack_tag_t`.

note: This requires `MPACK_EXTENSIONS`.

**Call shape [`mpack_tag_make_ext`](../document.lm2#L2901):**

```lm2
document\binary\mpack\mpack_tag_make_ext(input_exttype input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-411)

Source: [mpack-common.h:406](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L406) · [mpack-common.h:411](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L411)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_make_ext](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L411)


<a id="method-capi_37ccd14beaa52601"></a>
## `mpack_tag_make_false`

### Arguments

No arguments.

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_false ( void )
```

Generates a bool tag with value false.

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_make_false`](../document.lm2#L6184):**

```lm2
document\binary\mpack\mpack_tag_make_false()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [mpack-common.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-322)

Source: [mpack-common.h:321](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L321) · [mpack-common.h:322](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L322)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_make_false](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L322)


<a id="method-capi_debd1056f7a2c2dc"></a>
## `mpack_tag_make_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `int64_t` | Scalar value encoded in the MessagePack output. † |

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_int ( int64_t value )
```

Generates a signed int tag.

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_make_int`](../document.lm2#L2767):**

```lm2
document\binary\mpack\mpack_tag_make_int(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-330)

Source: [mpack-common.h:329](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L329) · [mpack-common.h:330](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L330)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_make_int](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L330)


<a id="method-capi_fa7175142e48da1b"></a>
## `mpack_tag_make_map`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `count` | `uint32_t` | Number of key/value pairs declared or required for this MessagePack container. † |

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_map ( uint32_t count )
```

Generates a map tag.

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_make_map`](../document.lm2#L6889):**

```lm2
document\binary\mpack\mpack_tag_make_map(input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-382)

Source: [mpack-common.h:381](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L381) · [mpack-common.h:382](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L382)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_make_map](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L382)


<a id="method-capi_c9bee7f0232b73dc"></a>
## `mpack_tag_make_nil`

### Arguments

No arguments.

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_nil ( void )
```

Generates a nil tag.

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_make_nil`](../document.lm2#L6190):**

```lm2
document\binary\mpack\mpack_tag_make_nil()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [mpack-common.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-299)

Source: [mpack-common.h:298](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L298) · [mpack-common.h:299](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L299)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_make_nil](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L299)


<a id="method-capi_0c7a5455d2d7880a"></a>
## `mpack_tag_make_raw_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `uint64_t` | Scalar value encoded in the MessagePack output. † |

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_double ( double value ) MPACK_INLINE mpack_tag_t mpack_tag_make_raw_double ( uint64_t value )
```

Generates a double tag from a raw uint64_t.

**Native result:** `mpack_tag_t mpack_tag_make_double ( double value ) mpack_tag_t`.

**Call form `mpack_tag_make_raw_double`:** result: compound C declarator needs source resolution

**Implementation in header:** [mpack-common.h:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-364)

Source: [mpack-common.h:363](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L363) · [mpack-common.h:364](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L364)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_make_raw_double](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L364)


<a id="method-capi_d228c55915d190b9"></a>
## `mpack_tag_make_raw_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `uint32_t` | Scalar value encoded in the MessagePack output. † |

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_float ( float value ) MPACK_INLINE mpack_tag_t mpack_tag_make_raw_float ( uint32_t value )
```

Generates a float tag from a raw uint32_t.

**Native result:** `mpack_tag_t mpack_tag_make_float ( float value ) mpack_tag_t`.

**Call form `mpack_tag_make_raw_float`:** result: compound C declarator needs source resolution

**Implementation in header:** [mpack-common.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-350)

Source: [mpack-common.h:349](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L349) · [mpack-common.h:350](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L350)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_make_raw_float](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L350)


<a id="method-capi_9e5a20e66dc63617"></a>
## `mpack_tag_make_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `length` | `uint32_t` | Length of the payload or compared string in bytes, excluding any C-string terminator. † |

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_str ( uint32_t length )
```

Generates a str tag.

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_make_str`](../document.lm2#L6905):**

```lm2
document\binary\mpack\mpack_tag_make_str(input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-390)

Source: [mpack-common.h:389](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L389) · [mpack-common.h:390](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L390)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_make_str](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L390)


<a id="method-capi_7dff2d38203a9da4"></a>
## `mpack_tag_make_true`

### Arguments

No arguments.

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_true ( void )
```

Generates a bool tag with value true.

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_make_true`](../document.lm2#L6196):**

```lm2
document\binary\mpack\mpack_tag_make_true()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [mpack-common.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-314)

Source: [mpack-common.h:313](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L313) · [mpack-common.h:314](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L314)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_make_true](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L314)


<a id="method-capi_0ad0428cfda1f04f"></a>
## `mpack_tag_make_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `uint64_t` | Scalar value encoded in the MessagePack output. † |

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_uint ( uint64_t value )
```

Generates an unsigned int tag.

**Native result:** `mpack_tag_t`.

**Call shape [`mpack_tag_make_uint`](../document.lm2#L6927):**

```lm2
document\binary\mpack\mpack_tag_make_uint(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-338)

Source: [mpack-common.h:337](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L337) · [mpack-common.h:338](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L338)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_make_uint](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L338)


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

deprecated: Renamed to mpack_tag_make_map().

**Call shape [`mpack_tag_map`](../document.lm2#L2737):**

```lm2
document\binary\mpack\mpack_tag_map(input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-811)

Source: [mpack-common.h:810](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L810) · [mpack-common.h:811](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L811)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_map](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L811)


<a id="method-capi_20d93423fcb376bb"></a>
## `mpack_tag_map_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `@mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

**LMX result type:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_tag_map_count ( mpack_tag_t * tag )
```

Gets the number of key-value pairs in a map tag.

This asserts that the type in the tag is `mpack_type_map`. (No check is
performed if MPACK_DEBUG is not set.)

**Native result:** `uint32_t`.

see: mpack_type_map

**Call shape [`mpack_tag_map_count`](../document.lm2#L6600):**

```lm2
document\binary\mpack\mpack_tag_map_count(input_tag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-549)

Source: [mpack-common.h:541](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L541) · [mpack-common.h:549](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L549)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Associative array](https://en.wikipedia.org/wiki/Associative_array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_map_count](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L549)


<a id="method-capi_697b1e7ee1fb1eb2"></a>
## `mpack_tag_nil`

### Arguments

No arguments.

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_nil ( void )
```

**Native result:** `mpack_tag_t`.

deprecated: Renamed to mpack_tag_make_nil().

**Call shape [`mpack_tag_nil`](../document.lm2#L6201):**

```lm2
document\binary\mpack\mpack_tag_nil()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [mpack-common.h:762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-762)

Source: [mpack-common.h:761](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L761) · [mpack-common.h:762](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L762)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_nil](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L762)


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

**Implementation in header:** [mpack-common.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-521)

Source: [mpack-common.h:521](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L521)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_raw_double_value](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L521)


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

**Implementation in header:** [mpack-common.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-499)

Source: [mpack-common.h:499](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L499)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_raw_float_value](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L499)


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

deprecated: Renamed to mpack_tag_make_str().

**Call shape [`mpack_tag_str`](../document.lm2#L2751):**

```lm2
document\binary\mpack\mpack_tag_str(input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-816)

Source: [mpack-common.h:815](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L815) · [mpack-common.h:816](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L816)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_str](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L816)


<a id="method-capi_525e780db4f15c6a"></a>
## `mpack_tag_str_length`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `@mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

**LMX result type:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_tag_str_length ( mpack_tag_t * tag )
```

Gets the length in bytes of a str-type tag.

This asserts that the type in the tag is `mpack_type_str`. (No check is
performed if MPACK_DEBUG is not set.)

**Native result:** `uint32_t`.

see: mpack_type_str

**Call shape [`mpack_tag_str_length`](../document.lm2#L6606):**

```lm2
document\binary\mpack\mpack_tag_str_length(input_tag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-562)

Source: [mpack-common.h:554](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L554) · [mpack-common.h:562](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L562)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_str_length](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L562)


<a id="method-capi_644e65908d26219e"></a>
## `mpack_tag_true`

### Arguments

No arguments.

**LMX result type:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_true ( void )
```

**Native result:** `mpack_tag_t`.

deprecated: Renamed to mpack_tag_make_true().

**Call shape [`mpack_tag_true`](../document.lm2#L6206):**

```lm2
document\binary\mpack\mpack_tag_true()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [mpack-common.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-772)

Source: [mpack-common.h:771](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L771) · [mpack-common.h:772](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L772)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_true](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L772)


<a id="method-capi_36bb2744bc542fe2"></a>
## `mpack_tag_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `@mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

**LMX result type:** `mpack_type_t`.

```c
MPACK_INLINE mpack_type_t mpack_tag_type ( mpack_tag_t * tag )
```

Gets the type of a tag.

**Native result:** `mpack_type_t`.

**Call shape [`mpack_tag_type`](../document.lm2#L6556):**

```lm2
document\binary\mpack\mpack_tag_type(input_tag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-432)

Source: [mpack-common.h:429](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L429) · [mpack-common.h:432](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L432)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_type](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L432)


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

deprecated: Renamed to mpack_tag_make_uint().

**Call shape [`mpack_tag_uint`](../document.lm2#L6932):**

```lm2
document\binary\mpack\mpack_tag_uint(input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-787)

Source: [mpack-common.h:786](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L786) · [mpack-common.h:787](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L787)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_uint](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L787)


<a id="method-capi_7f439a9d3cd40603"></a>
## `mpack_tag_uint_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tag` | `@mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

**LMX result type:** `uint64_t`.

```c
MPACK_INLINE uint64_t mpack_tag_uint_value ( mpack_tag_t * tag )
```

Gets the unsigned integer value of a uint-type tag.

This asserts that the type in the tag is `mpack_type_uint`. (No check is
performed if MPACK_DEBUG is not set.)

**Native result:** `uint64_t`.

warning: This does not convert between signed and unsigned tags! A positive
integer may be stored in a tag as either `mpack_type_int` or @ref
mpack_type_uint. You must check the type first; this can only be used if the
type is `mpack_type_uint`.

see: mpack_type_uint

**Call shape [`mpack_tag_uint_value`](../document.lm2#L6616):**

```lm2
document\binary\mpack\mpack_tag_uint_value(input_tag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-common.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=en#line-479)

Source: [mpack-common.h:466](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L466) · [mpack-common.h:479](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L479)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tag_uint_value](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L479)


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

**Call shape [`mpack_track_bytes`](../document.lm2#L4720):**

```lm2
document\binary\mpack\mpack_track_bytes(input_track input_read input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-common.c:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-528)

Source: [mpack-common.h:1146](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1146)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_track_bytes](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1146)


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

**Call shape [`mpack_track_check_empty`](../document.lm2#L6626):**

```lm2
document\binary\mpack\mpack_track_check_empty(input_track)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-common.c:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-581)

Source: [mpack-common.h:1148](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1148)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_track_check_empty](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1148)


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

**Call shape [`mpack_track_destroy`](../document.lm2#L4689):**

```lm2
document\binary\mpack\mpack_track_destroy(input_track input_cancel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-common.c:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-589)

Source: [mpack-common.h:1149](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1149)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_track_destroy](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1149)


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

**Call shape [`mpack_track_element`](../document.lm2#L4700):**

```lm2
document\binary\mpack\mpack_track_element(input_track input_read)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-common.c:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-508)

Source: [mpack-common.h:1144](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1144)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_track_element](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1144)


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

**Call shape [`mpack_track_grow`](../document.lm2#L6631):**

```lm2
document\binary\mpack\mpack_track_grow(input_track)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-common.c:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-376)

Source: [mpack-common.h:1139](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1139)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_track_grow](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1139)


<a id="method-capi_08a69a416692ac63"></a>
## `mpack_track_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `track` | `@mpack_track_t` | State tracking nested MessagePack containers and their remaining contents. † |

**LMX result type:** `mpack_error_t`.

```c
mpack_error_t mpack_track_init ( mpack_track_t * track )
```

seems like a reasonable number. we grow by doubling, and it only needs to be as long as the maximum depth of the message.

**Native result:** `mpack_error_t`.

**Call shape [`mpack_track_init`](../document.lm2#L6638):**

```lm2
document\binary\mpack\mpack_track_init(input_track)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-common.c:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-367)

Source: [mpack-common.c:362](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.c#L362) · [mpack-common.h:1138](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1138)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_track_init](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1138)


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

**Call shape [`mpack_track_peek_element`](../document.lm2#L4706):**

```lm2
document\binary\mpack\mpack_track_peek_element(input_track input_read)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-common.c:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-483)

Source: [mpack-common.h:1145](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1145)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_track_peek_element](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1145)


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

**Call shape [`mpack_track_pop`](../document.lm2#L4650):**

```lm2
document\binary\mpack\mpack_track_pop(input_track input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-common.c:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-475)

Source: [mpack-common.h:1142](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1142)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_track_pop](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1142)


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

**Call shape [`mpack_track_pop_builder`](../document.lm2#L4656):**

```lm2
document\binary\mpack\mpack_track_pop_builder(input_track input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-common.c:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-479)

Source: [mpack-common.h:1143](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1143)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_track_pop_builder](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1143)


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

**Call shape [`mpack_track_push`](../document.lm2#L4677):**

```lm2
document\binary\mpack\mpack_track_push(input_track input_type input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-common.c:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-392)

Source: [mpack-common.h:1140](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1140)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_track_push](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1140)


<a id="method-capi_d5d14000b42250bf"></a>
## `mpack_track_push_builder`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `track` | `@mpack_track_t` | State tracking nested MessagePack containers and their remaining contents. † |
| `type` | `mpack_type_t` | MessagePack container or payload type whose open/close state is tracked. † |

**LMX result type:** `mpack_error_t`.

```c
mpack_error_t mpack_track_push_builder ( mpack_track_t * track , mpack_type_t type )
```

TODO dedupe this

**Native result:** `mpack_error_t`.

**Call shape [`mpack_track_push_builder`](../document.lm2#L4663):**

```lm2
document\binary\mpack\mpack_track_push_builder(input_track input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-common.c:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-413)

Source: [mpack-common.c:412](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.c#L412) · [mpack-common.h:1141](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1141)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_track_push_builder](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1141)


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

**Call shape [`mpack_track_str_bytes_all`](../document.lm2#L4727):**

```lm2
document\binary\mpack\mpack_track_str_bytes_all(input_track input_read input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-common.c:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-561)

Source: [mpack-common.h:1147](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1147)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_track_str_bytes_all](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1147)


<a id="method-capi_ea234ce4878c7653"></a>
## `mpack_tree_context`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | Parsed MessagePack tree containing the message and its nodes. † |

**LMX result type:** `@`.

```c
MPACK_INLINE void * mpack_tree_context ( mpack_tree_t * tree )
```

Returns the custom context for tree callbacks.

**Native result:** `void *`.

see: mpack_tree_set_context
see: mpack_tree_init_stream

**Call shape [`mpack_tree_context`](../document.lm2#L6695):**

```lm2
document\binary\mpack\mpack_tree_context(input_tree)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-node.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-549)

Source: [mpack-node.h:543](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L543) · [mpack-node.h:549](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L549)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tree_context](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L549)


<a id="method-capi_d82bd3f9b9389285"></a>
## `mpack_tree_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | Parsed MessagePack tree containing the message and its nodes. † |

**LMX result type:** `mpack_error_t`.

```c
mpack_error_t mpack_tree_destroy ( mpack_tree_t * tree )
```

Destroys the tree.

**Native result:** `mpack_error_t`.

**Call shape [`mpack_tree_destroy`](../document.lm2#L6649):**

```lm2
document\binary\mpack\mpack_tree_destroy(input_tree)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1218)

Source: [mpack-node.h:526](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L526) · [mpack-node.h:529](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L529)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tree_destroy](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L529)


<a id="method-capi_4ff9db1471756334"></a>
## `mpack_tree_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | Parsed MessagePack tree containing the message and its nodes. † |

**LMX result type:** `mpack_error_t`.

```c
MPACK_INLINE mpack_error_t mpack_tree_error ( mpack_tree_t * tree )
```

Returns the error state of the tree.

**Native result:** `mpack_error_t`.

**Call shape [`mpack_tree_error`](../document.lm2#L6655):**

```lm2
document\binary\mpack\mpack_tree_error(input_tree)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-node.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-508)

Source: [mpack-node.h:505](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L505) · [mpack-node.h:508](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L508)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tree_error](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L508)


<a id="method-capi_8e68a095e8fb8e30"></a>
## `mpack_tree_flag_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | Parsed MessagePack tree containing the message and its nodes. † |
| `error` | `mpack_error_t` | MPack error code to describe or record in the object's error state. † |

```c
void mpack_tree_flag_error ( mpack_tree_t * tree , mpack_error_t error )
```

Places the tree in the given error state, calling the error callback if one is set.

This allows you to externally flag errors, for example if you are validating
data as you read it.

If the tree is already in an error state, this call is ignored and no
error callback is called.

**Native result:** `void`.

**Call shape [`mpack_tree_flag_error`](../document.lm2#L4801):**

```lm2
document\binary\mpack\mpack_tree_flag_error(input_tree input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1233)

Source: [mpack-node.h:583](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L583) · [mpack-node.h:593](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L593)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tree_flag_error](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L593)


<a id="method-capi_b5f4785bd744c09f"></a>
## `mpack_tree_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | Parsed MessagePack tree containing the message and its nodes. † |
| `data` | `const_char_ptr` | Encoded MessagePack bytes from which the tree will be parsed. † |
| `length` | `size_t` | Byte length of the encoded tree input. † |

```c
MPACK_INLINE void mpack_tree_init ( mpack_tree_t * tree , const char * data , size_t length )
```

Deprecated.

**Native result:** `void`.

deprecated: Renamed to mpack_tree_init_data().

**Call shape [`mpack_tree_init`](../document.lm2#L4741):**

```lm2
document\binary\mpack\mpack_tree_init(input_tree input_data input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-node.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-325)

Source: [mpack-node.h:320](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L320) · [mpack-node.h:325](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L325)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tree_init](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L325)


<a id="method-capi_b9db04ab02eec767"></a>
## `mpack_tree_init_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | Parsed MessagePack tree containing the message and its nodes. † |
| `data` | `const_char_ptr` | Encoded MessagePack bytes from which the tree will be parsed. † |
| `length` | `size_t` | Byte length of the encoded tree input. † |

```c
void mpack_tree_init_data ( mpack_tree_t * tree , const char * data , size_t length )
```

Initializes a tree parser with the given data.

Configure the tree if desired, then call mpack_tree_parse() to parse it. The
tree will allocate pages of nodes as needed and will free them when
destroyed.

The tree must be destroyed with mpack_tree_destroy().

Any string or blob data types reference the original data, so the given data
pointer must remain valid until after the tree is destroyed.

**Native result:** `void`.

**Call shape [`mpack_tree_init_data`](../document.lm2#L4749):**

```lm2
document\binary\mpack\mpack_tree_init_data(input_tree input_data input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1019)

Source: [mpack-node.h:306](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L306) · [mpack-node.h:318](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L318)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tree_init_data](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L318)


<a id="method-capi_ed9fb60c06aea73e"></a>
## `mpack_tree_init_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | Parsed MessagePack tree containing the message and its nodes. † |
| `error` | `mpack_error_t` | MPack error code to describe or record in the object's error state. † |

```c
void mpack_tree_init_error ( mpack_tree_t * tree , mpack_error_t error )
```

Initializes an MPack tree directly into an error state. Use this if you are writing a wrapper to another <tt>mpack_tree_init*()</tt> function which can fail its setup.

**Native result:** `void`.

**Call shape [`mpack_tree_init_error`](../document.lm2#L4809):**

```lm2
document\binary\mpack\mpack_tree_init_error(input_tree input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1063)

Source: [mpack-node.h:374](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L374) · [mpack-node.h:379](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L379)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tree_init_error](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L379)


<a id="method-capi_89b5ec8723c3ebc8"></a>
## `mpack_tree_init_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | The tree to initialize |
| `filename` | `const_char_ptr` | The filename passed to fopen() to read the file |
| `max_bytes` | `size_t` | The maximum size of file to load, or 0 for unlimited size. |

```c
MPACK_INLINE void mpack_tree_init_file ( mpack_tree_t * tree , const char * filename , size_t max_bytes )
```

Deprecated.

**Native result:** `void`.

deprecated: Renamed to mpack_tree_init_filename().

**Call shape [`mpack_tree_init_file`](../document.lm2#L4762):**

```lm2
document\binary\mpack\mpack_tree_init_file(input_tree input_filename input_max_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-node.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-400)

Source: [mpack-node.h:395](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L395) · [mpack-node.h:400](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L400) · [mpack-node.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-node.h#L400) · [mpack-node.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-node.h#L382)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tree_init_file](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L400)


<a id="method-capi_e000073b4aad11ac"></a>
## `mpack_tree_init_filename`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | The tree to initialize |
| `filename` | `const_char_ptr` | The filename passed to fopen() to read the file |
| `max_bytes` | `size_t` | The maximum size of file to load, or 0 for unlimited size. |

```c
void mpack_tree_init_filename ( mpack_tree_t * tree , const char * filename , size_t max_bytes )
```

Initializes a tree to parse the given file. The tree must be destroyed with mpack_tree_destroy(), even if parsing fails.

The file is opened, loaded fully into memory, and closed before this call
returns.

**Native result:** `void`.

**Call shape [`mpack_tree_init_filename`](../document.lm2#L4771):**

```lm2
document\binary\mpack\mpack_tree_init_filename(input_tree input_filename input_max_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1203)

Source: [mpack-node.h:382](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L382) · [mpack-node.h:393](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L393)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tree_init_filename](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L393)


<a id="method-capi_93e2e3aadc3dcf0d"></a>
## `mpack_tree_init_pool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | Parsed MessagePack tree containing the message and its nodes. † |
| `data` | `const_char_ptr` | Encoded MessagePack bytes from which the tree will be parsed. † |
| `length` | `size_t` | Byte length of the encoded tree input. † |
| `node_pool` | `@mpack_node_data_t` | Caller-supplied array of node-data records used to store the parsed tree. † |
| `node_pool_count` | `size_t` | Number of entries in `node_pool`. † |

```c
void mpack_tree_init_pool ( mpack_tree_t * tree , const char * data , size_t length , mpack_node_data_t * node_pool , size_t node_pool_count )
```

Initializes a tree parser with the given data, using the given node data pool to store the results.

Configure the tree if desired, then call mpack_tree_parse() to parse it.

If the data does not fit in the pool, `mpack_error_too_big` will be flagged
on the tree.

The tree must be destroyed with mpack_tree_destroy(), even if parsing fails.

**Native result:** `void`.

**Call shape [`mpack_tree_init_pool`](../document.lm2#L4789):**

```lm2
document\binary\mpack\mpack_tree_init_pool(input_tree input_data input_length input_node_pool input_node_pool_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1039)

Source: [mpack-node.h:360](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L360) · [mpack-node.h:371](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L371)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tree_init_pool](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L371)


<a id="method-capi_4e18b47ce8fa9e08"></a>
## `mpack_tree_init_stdfile`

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

Initializes a tree to parse the given libc FILE. This can be used to read from stdin, or from a file opened separately.

The tree must be destroyed with mpack_tree_destroy(), even if parsing fails.

The FILE is fully loaded fully into memory (and closed if requested) before
this call returns.

**Native result:** `void`.

warning: The tree will read all data in the FILE before parsing it. If this
is used on stdin, the parser will block until it is closed, even if
a complete message has been written to it!

**Call shape [`mpack_tree_init_stdfile`](../document.lm2#L4881):**

```lm2
document\binary\mpack\mpack_tree_init_stdfile(input_tree input_stdfile input_max_bytes input_close_when_done)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1193)

Source: [mpack-node.h:404](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L404) · [mpack-node.h:424](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L424)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tree_init_stdfile](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L424)


<a id="method-capi_2428ea94225aa229"></a>
## `mpack_tree_init_stream`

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

Initializes a tree parser from an unbounded stream, or a stream of unknown length.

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

**Native result:** `void`.

see: mpack_tree_read_t
see: mpack_reader_context()

**Call shape [`mpack_tree_init_stream`](../document.lm2#L4839):**

```lm2
document\binary\mpack\mpack_tree_init_stream(input_tree input_read_fn input_context input_max_message_size input_max_message_nodes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1072)

Source: [mpack-node.h:329](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L329) · [mpack-node.h:356](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L356)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tree_init_stream](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L356)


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

**Call shape [`mpack_tree_missing_node`](../document.lm2#L6664):**

```lm2
document\binary\mpack\mpack_tree_missing_node(input_tree)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-node.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-292)

Source: [mpack-node.h:292](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L292)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tree_missing_node](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L292)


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

**Call shape [`mpack_tree_nil_node`](../document.lm2#L6669):**

```lm2
document\binary\mpack\mpack_tree_nil_node(input_tree)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-node.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-288)

Source: [mpack-node.h:288](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L288)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tree_nil_node](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L288)


<a id="method-capi_eef4ec5a7dc3f07d"></a>
## `mpack_tree_parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | Parsed MessagePack tree containing the message and its nodes. † |

```c
void mpack_tree_parse ( mpack_tree_t * tree )
```

Parses a MessagePack message into a tree of immutable nodes.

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

**Native result:** `void`.

**Call shape [`mpack_tree_parse`](../document.lm2#L6714):**

```lm2
document\binary\mpack\mpack_tree_parse(input_tree)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-939)

Source: [mpack-node.h:453](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L453) · [mpack-node.h:470](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L470)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tree_parse](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L470)


<a id="method-capi_f8e99d1f938a5226"></a>
## `mpack_tree_root`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | Parsed MessagePack tree containing the message and its nodes. † |

**LMX result type:** `mpack_node_t`.

```c
mpack_node_t mpack_tree_root ( mpack_tree_t * tree )
```

Returns the root node of the tree, if the tree is not in an error state. Returns a nil node otherwise.

mpack_tree_parse() was never called, the tree will assert.

Tree functions

**Native result:** `mpack_node_t`.

warning: You must call mpack_tree_parse() before calling this. If

**Call shape [`mpack_tree_root`](../document.lm2#L6675):**

```lm2
document\binary\mpack\mpack_tree_root(input_tree)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-993)

Source: [mpack-node.c:989](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.c#L989) · [mpack-node.h:496](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L496) · [mpack-node.h:503](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L503)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tree_root](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L503)


<a id="method-capi_c805ded352b63f2f"></a>
## `mpack_tree_set_context`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | The MPack tree. |
| `context` | `@` | User data to pass to the tree callbacks. |

```c
MPACK_INLINE void mpack_tree_set_context ( mpack_tree_t * tree , void * context )
```

Sets the custom pointer to pass to the tree callbacks, such as teardown.

**Native result:** `void`.

see: mpack_reader_context()

**Call shape [`mpack_tree_set_context`](../document.lm2#L4863):**

```lm2
document\binary\mpack\mpack_tree_set_context(input_tree input_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-node.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-539)

Source: [mpack-node.h:531](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L531) · [mpack-node.h:539](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L539)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tree_set_context](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L539)


<a id="method-capi_7c545f350576b7e9"></a>
## `mpack_tree_set_error_handler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | The MPack tree. |
| `error_fn` | `mpack_tree_error_t` | The function to call when an error is flagged on the tree. |

```c
MPACK_INLINE void mpack_tree_set_error_handler ( mpack_tree_t * tree , mpack_tree_error_t error_fn )
```

Sets the error function to call when an error is flagged on the tree.

This should normally be used with mpack_tree_set_context() to register
a custom pointer to pass to the error function.

See the definition of mpack_tree_error_t for more information about
what you can do from an error callback.

**Native result:** `void`.

see: mpack_tree_error_t

**Call shape [`mpack_tree_set_error_handler`](../document.lm2#L4821):**

```lm2
document\binary\mpack\mpack_tree_set_error_handler(input_tree input_error_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-node.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-566)

Source: [mpack-node.h:553](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L553) · [mpack-node.h:566](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L566)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tree_set_error_handler](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L566)


<a id="method-capi_cffb990a5e1d2993"></a>
## `mpack_tree_set_limits`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | The tree parser |
| `max_message_size` | `size_t` | The maximum size of a message in bytes |
| `max_message_nodes` | `size_t` | The maximum number of nodes per message. See |

```c
void mpack_tree_set_limits ( mpack_tree_t * tree , size_t max_message_size , size_t max_message_nodes )
```

Sets the maximum byte size and maximum number of nodes allowed per message.

The default is SIZE_MAX (no limit) unless `mpack_tree_init_stream`() is
called (where maximums are required.)

If a pool of nodes is used, the node limit is the lesser of this limit and
the pool size.

mpack_node_data_t for the size of nodes.

**Native result:** `void`.

**Call shape [`mpack_tree_set_limits`](../document.lm2#L4908):**

```lm2
document\binary\mpack\mpack_tree_set_limits(input_tree input_max_message_size input_max_message_nodes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:1089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-1089)

Source: [mpack-node.h:436](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L436) · [mpack-node.h:450](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L450)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tree_set_limits](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L450)


<a id="method-capi_c2bc267336e27c1a"></a>
## `mpack_tree_set_teardown`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | The MPack tree. |
| `teardown` | `mpack_tree_teardown_t` | The function to call when the tree is destroyed. |

```c
MPACK_INLINE void mpack_tree_set_teardown ( mpack_tree_t * tree , mpack_tree_teardown_t teardown )
```

Sets the teardown function to call when the tree is destroyed.

This should normally be used with mpack_tree_set_context() to register
a custom pointer to pass to the teardown function.

**Native result:** `void`.

**Call shape [`mpack_tree_set_teardown`](../document.lm2#L4851):**

```lm2
document\binary\mpack\mpack_tree_set_teardown(input_tree input_teardown)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-node.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-579)

Source: [mpack-node.h:570](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L570) · [mpack-node.h:579](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L579)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tree_set_teardown](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L579)


<a id="method-capi_a5ac14d4475c244a"></a>
## `mpack_tree_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | Parsed MessagePack tree containing the message and its nodes. † |

**LMX result type:** `size_t`.

```c
MPACK_INLINE size_t mpack_tree_size ( mpack_tree_t * tree )
```

Returns the size in bytes of the current parsed message.

If there is something in the buffer after the MessagePack object, this can
be used to find it.

This is zero if an error occurred during tree parsing (since the
portion of the data that the first complete object occupies cannot
be determined if the data is invalid or corrupted.)

**Native result:** `size_t`.

**Call shape [`mpack_tree_size`](../document.lm2#L6705):**

```lm2
document\binary\mpack\mpack_tree_size(input_tree)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-node.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=en#line-522)

Source: [mpack-node.h:512](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L512) · [mpack-node.h:522](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L522)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tree_size](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L522)


<a id="method-capi_b06c3d134583060c"></a>
## `mpack_tree_try_parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tree` | `@mpack_tree_t` | Parsed MessagePack tree containing the message and its nodes. † |

**LMX result type:** `native_bool`.

```c
bool mpack_tree_try_parse ( mpack_tree_t * tree )
```

Attempts to parse a MessagePack message from a non-blocking stream into a tree of immutable nodes.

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

**Native result:** `bool`.

see: mpack_tree_init_stream()

**Call shape [`mpack_tree_try_parse`](../document.lm2#L6685):**

```lm2
document\binary\mpack\mpack_tree_try_parse(input_tree)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-node.c:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=en#line-970)

Source: [mpack-node.h:472](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L472) · [mpack-node.h:494](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L494)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_tree_try_parse](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L494)


<a id="method-capi_fc0210441f572c98"></a>
## `mpack_type_to_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `mpack_type_t` | MessagePack value category whose readable name is requested. † |

**LMX result type:** `const_char_ptr`.

```c
const char * mpack_type_to_string ( mpack_type_t type )
```

Converts an MPack type to a string. This function returns an empty string when MPACK_DEBUG is not set.

**Native result:** `const char *`.

**Call shape [`mpack_type_to_string`](../document.lm2#L6103):**

```lm2
document\binary\mpack\mpack_type_to_string(input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-common.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-52)

Source: [mpack-common.h:210](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L210) · [mpack-common.h:214](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L214)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_type_to_string](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L214)


<a id="method-capi_bbbb000d8d92d23f"></a>
## `mpack_utf8_check`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `bytes` | `size_t` | Amount of data measured in bytes. † |

**LMX result type:** `native_bool`.

```c
bool mpack_utf8_check ( const char * str , size_t bytes )
```

Returns true if the given UTF-8 string is valid.

**Native result:** `bool`.

**Call shape [`mpack_utf8_check`](../document.lm2#L2805):**

```lm2
document\binary\mpack\mpack_utf8_check(input_str input_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-common.c:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-691)

Source: [mpack-common.h:1164](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1164) · [mpack-common.h:1167](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1167)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_utf8_check](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1167)


<a id="method-capi_cb79da0415c2c689"></a>
## `mpack_utf8_check_no_null`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `bytes` | `size_t` | Amount of data measured in bytes. † |

**LMX result type:** `native_bool`.

```c
bool mpack_utf8_check_no_null ( const char * str , size_t bytes )
```

Returns true if the given UTF-8 string is valid and contains no null characters.

**Native result:** `bool`.

**Call shape [`mpack_utf8_check_no_null`](../document.lm2#L2812):**

```lm2
document\binary\mpack\mpack_utf8_check_no_null(input_str input_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-common.c:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=en#line-695)

Source: [mpack-common.h:1169](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1169) · [mpack-common.h:1172](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1172)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack: mpack_utf8_check_no_null](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1172)


<a id="method-capi_f0839668df1a57fa"></a>
## `mpack_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `value` | `int8_t` | Scalar value encoded in the MessagePack output. † |

**LMX result type:** `MPACK_EXTERN_C_END_void`.

```c
MPACK_EXTERN_C_END MPACK_INLINE void mpack_write ( mpack_writer_t * writer , int8_t value )
```

C++ generic writers for primitive values

**Native result:** `MPACK_EXTERN_C_END void`.

**Call shape [`mpack_write`](../document.lm2#L5143):**

```lm2
document\binary\mpack\mpack_write(input_writer input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [mpack-writer.h:1185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1185) · [mpack-writer.h:1189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1189) · [mpack-writer.h:1193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1193) · [mpack-writer.h:1197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1197) · [mpack-writer.h:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1201) · [mpack-writer.h:1205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1205) · [mpack-writer.h:1209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1209) · [mpack-writer.h:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1213) · [mpack-writer.h:1217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1217) · [mpack-writer.h:1221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1221) · [mpack-writer.h:1225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1225) · [mpack-writer.h:1229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1229) · [mpack-writer.h:1233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1233)

Source: [mpack-writer.h:1176](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1176) · [mpack-writer.h:1185](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1185)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_41bdf82b81018ad8"></a>
## `mpack_write_bin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `data` | `const_char_ptr` | Payload bytes to append to the MessagePack writer. † |
| `count` | `uint32_t` | Length of the payload or compared string in bytes, excluding any C-string terminator. † |

```c
void mpack_write_bin ( mpack_writer_t * writer , const char * data , uint32_t count )
```

Writes a binary blob.

To stream a binary blob in chunks, use mpack_start_bin() instead.

You should not call mpack_finish_bin() after calling this; this
performs both start and finish.

**Native result:** `void`.

**Call shape [`mpack_write_bin`](../document.lm2#L5017):**

```lm2
document\binary\mpack\mpack_write_bin(input_writer input_data input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:1303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1303)

Source: [mpack-writer.h:930](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L930) · [mpack-writer.h:938](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L938)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_835683f852b2a7d8"></a>
## `mpack_write_bool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `value` | `native_bool` | Scalar value encoded in the MessagePack output. † |

```c
void mpack_write_bool ( mpack_writer_t * writer , bool value )
```

Writes a boolean.

**Native result:** `void`.

**Call shape [`mpack_write_bool`](../document.lm2#L5332):**

```lm2
document\binary\mpack\mpack_write_bool(input_writer input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-648)

Source: [mpack-writer.h:618](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L618) · [mpack-writer.h:619](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L619)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_82bdb2ab5af035be"></a>
## `mpack_write_bytes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `data` | `const_char_ptr` | Payload bytes to append to the MessagePack writer. † |
| `count` | `size_t` | Length of the payload or compared string in bytes, excluding any C-string terminator. † |

```c
void mpack_write_bytes ( mpack_writer_t * writer , const char * data , size_t count )
```

Writes a portion of bytes for a string, binary blob or extension type which was opened by mpack_write_tag() or one of the mpack_start_*() functions.

This can be called multiple times to write the data in chunks, as long as
the total amount of bytes written matches the count given when the compound
type was started.

The corresponding mpack_finish_*() function must be called when done.

To write an entire string, binary blob or extension type at
once, use one of the mpack_write_*() functions instead.

**Native result:** `void`.

see: mpack_write_tag()
see: mpack_start_str()
see: mpack_start_bin()
see: mpack_start_ext()
see: mpack_finish_str()
see: mpack_finish_bin()
see: mpack_finish_ext()
see: mpack_finish_type()

**Call shape [`mpack_write_bytes`](../document.lm2#L5003):**

```lm2
document\binary\mpack\mpack_write_bytes(input_writer input_data input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:1319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1319)

Source: [mpack-writer.h:1000](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1000) · [mpack-writer.h:1022](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1022)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_b07f3659922b6d07"></a>
## `mpack_write_cstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `cstr` | `const_char_ptr` | Character data processed by this text operation. † |

```c
void mpack_write_cstr ( mpack_writer_t * writer , const char * cstr )
```

Writes a null-terminated string. (The null-terminator is not written.)

MPack does not care about the underlying encoding, but UTF-8 is highly
recommended, especially for compatibility with JSON. You should consider
calling mpack_write_utf8_cstr() instead, especially if you will be reading
it back as UTF-8.

You should not call mpack_finish_str() after calling this; this
performs both start and finish.

**Native result:** `void`.

**Call shape [`mpack_write_cstr`](../document.lm2#L4920):**

```lm2
document\binary\mpack\mpack_write_cstr(input_writer input_cstr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:1325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1325)

Source: [mpack-writer.h:874](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L874) · [mpack-writer.h:885](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L885)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_7fa961f4f87b4eae"></a>
## `mpack_write_cstr_or_nil`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `cstr` | `const_char_ptr` | Character data processed by this text operation. † |

```c
void mpack_write_cstr_or_nil ( mpack_writer_t * writer , const char * cstr )
```

Writes a null-terminated string, or a nil node if the given cstr pointer is NULL. (The null-terminator is not written.)

MPack does not care about the underlying encoding, but UTF-8 is highly
recommended, especially for compatibility with JSON. You should consider
calling mpack_write_utf8_cstr_or_nil() instead, especially if you will
be reading it back as UTF-8.

You should not call mpack_finish_str() after calling this; this
performs both start and finish.

**Native result:** `void`.

**Call shape [`mpack_write_cstr_or_nil`](../document.lm2#L4928):**

```lm2
document\binary\mpack\mpack_write_cstr_or_nil(input_writer input_cstr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:1333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1333)

Source: [mpack-writer.h:887](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L887) · [mpack-writer.h:899](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L899)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_7442950fa35fd528"></a>
## `mpack_write_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `value` | `double` | Scalar value encoded in the MessagePack output. † |

```c
void mpack_write_double ( mpack_writer_t * writer , double value )
```

Writes a double.

**Native result:** `void`.

**Call shape [`mpack_write_double`](../document.lm2#L5050):**

```lm2
document\binary\mpack\mpack_write_double(input_writer input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:1084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1084)

Source: [mpack-writer.h:611](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L611) · [mpack-writer.h:612](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L612)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2229d4f1c281bfe2"></a>
## `mpack_write_ext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `exttype` | `int8_t` | Signed extension type identifier encoded with this payload. † |
| `data` | `const_char_ptr` | Payload bytes to append to the MessagePack writer. † |
| `count` | `uint32_t` | Length of the payload or compared string in bytes, excluding any C-string terminator. † |

```c
void mpack_write_ext ( mpack_writer_t * writer , int8_t exttype , const char * data , uint32_t count )
```

Writes an extension type.

To stream an extension blob in chunks, use mpack_start_ext() instead.

Extension types [0, 127] are available for application-specific types. Extension
types [-128, -1] are reserved for future extensions of MessagePack.

You should not call mpack_finish_ext() after calling this; this
performs both start and finish.

**Native result:** `void`.

note: This requires `MPACK_EXTENSIONS`.

**Call shape [`mpack_write_ext`](../document.lm2#L5170):**

```lm2
document\binary\mpack\mpack_write_ext(input_writer input_exttype input_data input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:1311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1311)

Source: [mpack-writer.h:941](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L941) · [mpack-writer.h:954](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L954)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_f67947729fefdee6"></a>
## `mpack_write_false`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

```c
void mpack_write_false ( mpack_writer_t * writer )
```

Writes a boolean with value false.

**Native result:** `void`.

**Call shape [`mpack_write_false`](../document.lm2#L6816):**

```lm2
document\binary\mpack\mpack_write_false(input_writer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-656)

Source: [mpack-writer.h:624](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L624) · [mpack-writer.h:625](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L625)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_3e6baab94dd58df6"></a>
## `mpack_write_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `value` | `float` | Scalar value encoded in the MessagePack output. † |

```c
void mpack_write_float ( mpack_writer_t * writer , float value )
```

Writes a float.

**Native result:** `void`.

**Call shape [`mpack_write_float`](../document.lm2#L5062):**

```lm2
document\binary\mpack\mpack_write_float(input_writer input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1072)

Source: [mpack-writer.h:603](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L603) · [mpack-writer.h:604](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L604)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_e47410e655b94d05"></a>
## `mpack_write_i16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `value` | `int16_t` | Scalar value encoded in the MessagePack output. † |

```c
void mpack_write_i16 ( mpack_writer_t * writer , int16_t value )
```

Writes a 16-bit integer in the most efficient packing available.

**Native result:** `void`.

**Call shape [`mpack_write_i16`](../document.lm2#L5074):**

```lm2
document\binary\mpack\mpack_write_i16(input_writer input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-986)

Source: [mpack-writer.h:562](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L562) · [mpack-writer.h:563](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L563)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_c1eafd5678fd8bab"></a>
## `mpack_write_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `value` | `int32_t` | Scalar value encoded in the MessagePack output. † |

```c
void mpack_write_i32 ( mpack_writer_t * writer , int32_t value )
```

Writes a 32-bit integer in the most efficient packing available.

**Native result:** `void`.

**Call shape [`mpack_write_i32`](../document.lm2#L5086):**

```lm2
document\binary\mpack\mpack_write_i32(input_writer input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:1008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1008)

Source: [mpack-writer.h:565](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L565) · [mpack-writer.h:566](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L566)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_a9a9b202f7e51c5b"></a>
## `mpack_write_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `value` | `int64_t` | Scalar value encoded in the MessagePack output. † |

```c
void mpack_write_i64 ( mpack_writer_t * writer , int64_t value )
```

Writes a 64-bit integer in the most efficient packing available.

**Native result:** `void`.

**Call shape [`mpack_write_i64`](../document.lm2#L5109):**

```lm2
document\binary\mpack\mpack_write_i64(input_writer input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:1034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1034)

Source: [mpack-writer.h:568](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L568) · [mpack-writer.h:569](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L569)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_0fce32f512f6b486"></a>
## `mpack_write_i8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `value` | `int8_t` | Scalar value encoded in the MessagePack output. † |

```c
void mpack_write_i8 ( mpack_writer_t * writer , int8_t value )
```

Writes an 8-bit integer in the most efficient packing available.

**Native result:** `void`.

**Call shape [`mpack_write_i8`](../document.lm2#L5154):**

```lm2
document\binary\mpack\mpack_write_i8(input_writer input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-972)

Source: [mpack-writer.h:559](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L559) · [mpack-writer.h:560](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L560)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_0bd2ec2bd48cd56d"></a>
## `mpack_write_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `value` | `int64_t` | Scalar value encoded in the MessagePack output. † |

```c
MPACK_INLINE void mpack_write_int ( mpack_writer_t * writer , int64_t value )
```

Writes an integer in the most efficient packing available.

**Native result:** `void`.

**Call shape [`mpack_write_int`](../document.lm2#L5116):**

```lm2
document\binary\mpack\mpack_write_int(input_writer input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-writer.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-572)

Source: [mpack-writer.h:571](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L571) · [mpack-writer.h:572](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L572)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_b53f1222a57a609b"></a>
## `mpack_write_kv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `key` | `const_char_ptr` | Zero-terminated string key written before its associated value. † |
| `value` | `int8_t` | Scalar value encoded in the MessagePack output. † |

```c
MPACK_INLINE void mpack_write_kv ( mpack_writer_t * writer , const char * key , int8_t value )
```

C++ generic write for key-value pairs

**Native result:** `void`.

**Call shape [`mpack_write_kv`](../document.lm2#L4975):**

```lm2
document\binary\mpack\mpack_write_kv(input_writer input_key input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [mpack-writer.h:1239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1239) · [mpack-writer.h:1244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1244) · [mpack-writer.h:1249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1249) · [mpack-writer.h:1254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1254) · [mpack-writer.h:1259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1259) · [mpack-writer.h:1264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1264) · [mpack-writer.h:1269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1269) · [mpack-writer.h:1274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1274) · [mpack-writer.h:1279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1279) · [mpack-writer.h:1284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1284) · [mpack-writer.h:1289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1289) · [mpack-writer.h:1294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1294) · [mpack-writer.h:1299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-1299)

Source: [mpack-writer.h:1237](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1237) · [mpack-writer.h:1239](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1239)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_cefc3dba276d9ec8"></a>
## `mpack_write_nil`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

```c
void mpack_write_nil ( mpack_writer_t * writer )
```

Writes a nil.

**Native result:** `void`.

**Call shape [`mpack_write_nil`](../document.lm2#L6822):**

```lm2
document\binary\mpack\mpack_write_nil(input_writer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-644)

Source: [mpack-writer.h:627](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L627) · [mpack-writer.h:628](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L628)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_23fd96a6c4aba9f1"></a>
## `mpack_write_object_bytes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `data` | `const_char_ptr` | Already encoded MessagePack object to copy directly into the output. † |
| `bytes` | `size_t` | Amount of data measured in bytes. † |

```c
void mpack_write_object_bytes ( mpack_writer_t * writer , const char * data , size_t bytes )
```

Write a pre-encoded messagepack object

**Native result:** `void`.

**Call shape [`mpack_write_object_bytes`](../document.lm2#L4989):**

```lm2
document\binary\mpack\mpack_write_object_bytes(input_writer input_data input_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-660)

Source: [mpack-writer.h:630](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L630) · [mpack-writer.h:631](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L631)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_c7f5cd4217023529"></a>
## `mpack_write_raw_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `raw_value` | `uint64_t` | IEEE floating-point bit pattern to write without a C floating-point conversion. † |

```c
void mpack_write_raw_double ( mpack_writer_t * writer , uint64_t raw_value )
```

Writes a double from a raw uint64_t.

**Native result:** `void`.

**Call shape [`mpack_write_raw_double`](../document.lm2#L5480):**

```lm2
document\binary\mpack\mpack_write_raw_double(input_writer input_raw_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:1089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1089)

Source: [mpack-writer.h:614](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L614) · [mpack-writer.h:615](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L615)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_cfb729cd54ec5cb6"></a>
## `mpack_write_raw_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `raw_value` | `uint32_t` | IEEE floating-point bit pattern to write without a C floating-point conversion. † |

```c
void mpack_write_raw_float ( mpack_writer_t * writer , uint32_t raw_value )
```

Writes a float from a raw uint32_t.

**Native result:** `void`.

**Call shape [`mpack_write_raw_float`](../document.lm2#L5457):**

```lm2
document\binary\mpack\mpack_write_raw_float(input_writer input_raw_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:1077](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1077)

Source: [mpack-writer.h:606](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L606) · [mpack-writer.h:607](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L607)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_1fa06c4dd09eba00"></a>
## `mpack_write_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `length` | `uint32_t` | Length of the payload or compared string in bytes, excluding any C-string terminator. † |

```c
void mpack_write_str ( mpack_writer_t * writer , const char * str , uint32_t length )
```

Writes a string.

To stream a string in chunks, use mpack_start_str() instead.

MPack does not care about the underlying encoding, but UTF-8 is highly
recommended, especially for compatibility with JSON. You should consider
calling mpack_write_utf8() instead, especially if you will be reading
it back as UTF-8.

You should not call mpack_finish_str() after calling this; this
performs both start and finish.

Compound helpers and other functions

**Native result:** `void`.

**Call shape [`mpack_write_str`](../document.lm2#L5030):**

```lm2
document\binary\mpack\mpack_write_str(input_writer input_str input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:1248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1248)

Source: [mpack-writer.c:1244](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.c#L1244) · [mpack-writer.h:846](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L846) · [mpack-writer.h:859](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L859)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_41db42b324b84b29"></a>
## `mpack_write_tag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `tag` | `mpack_tag_t` | MessagePack value tag describing the encoded value type and associated scalar or length. † |

```c
void mpack_write_tag ( mpack_writer_t * writer , mpack_tag_t tag )
```

Writes a MessagePack object header (an MPack Tag.)

If the value is a map, array, string, binary or extension type, the
containing elements or bytes must be written separately and the
appropriate finish function must be called (as though one of the
mpack_start_*() functions was called.)

**Native result:** `void`.

see: mpack_write_bytes()
see: mpack_finish_map()
see: mpack_finish_array()
see: mpack_finish_str()
see: mpack_finish_bin()
see: mpack_finish_ext()
see: mpack_finish_type()

**Call shape [`mpack_write_tag`](../document.lm2#L5217):**

```lm2
document\binary\mpack\mpack_write_tag(input_writer input_tag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-592)

Source: [mpack-writer.h:532](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L532) · [mpack-writer.h:548](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L548)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_7b216b4948881c38"></a>
## `mpack_write_timestamp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | The writer |
| `seconds` | `int64_t` | The (signed) number of seconds since 1970-01-01T00:00:00Z. |
| `nanoseconds` | `uint32_t` | The additional number of nanoseconds from 0 to 999,999,999 inclusive. |

```c
void mpack_write_timestamp ( mpack_writer_t * writer , int64_t seconds , uint32_t nanoseconds )
```

Writes a timestamp.

**Native result:** `void`.

note: This requires `MPACK_EXTENSIONS`.

**Call shape [`mpack_write_timestamp`](../document.lm2#L5130):**

```lm2
document\binary\mpack\mpack_write_timestamp(input_writer input_seconds input_nanoseconds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:1096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1096)

Source: [mpack-writer.h:634](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L634) · [mpack-writer.h:643](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L643)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_9365c7522e4c4420"></a>
## `mpack_write_timestamp_seconds`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | The writer |
| `seconds` | `int64_t` | The (signed) number of seconds since 1970-01-01T00:00:00Z. |

```c
MPACK_INLINE void mpack_write_timestamp_seconds ( mpack_writer_t * writer , int64_t seconds )
```

Writes a timestamp with the given number of seconds (and zero nanoseconds).

**Native result:** `void`.

note: This requires `MPACK_EXTENSIONS`.

**Call shape [`mpack_write_timestamp_seconds`](../document.lm2#L5098):**

```lm2
document\binary\mpack\mpack_write_timestamp_seconds(input_writer input_seconds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-writer.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-653)

Source: [mpack-writer.h:645](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L645) · [mpack-writer.h:653](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L653)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_c315c6bcdba2c294"></a>
## `mpack_write_timestamp_struct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `timestamp` | `mpack_timestamp_t` | Timestamp with seconds and nanoseconds to encode. † |

```c
MPACK_INLINE void mpack_write_timestamp_struct ( mpack_writer_t * writer , mpack_timestamp_t timestamp )
```

Writes a timestamp.

**Native result:** `void`.

note: This requires `MPACK_EXTENSIONS`.

**Call shape [`mpack_write_timestamp_struct`](../document.lm2#L5229):**

```lm2
document\binary\mpack\mpack_write_timestamp_struct(input_writer input_timestamp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-writer.h:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-662)

Source: [mpack-writer.h:657](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L657) · [mpack-writer.h:662](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L662)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_02f008906efffc20"></a>
## `mpack_write_true`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

```c
void mpack_write_true ( mpack_writer_t * writer )
```

Writes a boolean with value true.

**Native result:** `void`.

**Call shape [`mpack_write_true`](../document.lm2#L6828):**

```lm2
document\binary\mpack\mpack_write_true(input_writer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-652)

Source: [mpack-writer.h:621](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L621) · [mpack-writer.h:622](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L622)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_d89ddcc75333315a"></a>
## `mpack_write_u16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `value` | `uint16_t` | Scalar value encoded in the MessagePack output. † |

```c
void mpack_write_u16 ( mpack_writer_t * writer , uint16_t value )
```

Writes an 16-bit unsigned integer in the most efficient packing available.

**Native result:** `void`.

**Call shape [`mpack_write_u16`](../document.lm2#L5411):**

```lm2
document\binary\mpack\mpack_write_u16(input_writer input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-924)

Source: [mpack-writer.h:579](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L579) · [mpack-writer.h:580](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L580)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2b697484f272de59"></a>
## `mpack_write_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `value` | `uint32_t` | Scalar value encoded in the MessagePack output. † |

```c
void mpack_write_u32 ( mpack_writer_t * writer , uint32_t value )
```

Writes an 32-bit unsigned integer in the most efficient packing available.

**Native result:** `void`.

**Call shape [`mpack_write_u32`](../document.lm2#L5468):**

```lm2
document\binary\mpack\mpack_write_u32(input_writer input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-939)

Source: [mpack-writer.h:582](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L582) · [mpack-writer.h:583](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L583)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2b40115b7786d8fa"></a>
## `mpack_write_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `value` | `uint64_t` | Scalar value encoded in the MessagePack output. † |

```c
void mpack_write_u64 ( mpack_writer_t * writer , uint64_t value )
```

Writes an 64-bit unsigned integer in the most efficient packing available.

**Native result:** `void`.

**Call shape [`mpack_write_u64`](../document.lm2#L5491):**

```lm2
document\binary\mpack\mpack_write_u64(input_writer input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-956)

Source: [mpack-writer.h:585](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L585) · [mpack-writer.h:586](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L586)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_b442bbd42e269639"></a>
## `mpack_write_u8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `value` | `uint8_t` | Scalar value encoded in the MessagePack output. † |

```c
void mpack_write_u8 ( mpack_writer_t * writer , uint8_t value )
```

Writes an 8-bit unsigned integer in the most efficient packing available.

**Native result:** `void`.

**Call shape [`mpack_write_u8`](../document.lm2#L5510):**

```lm2
document\binary\mpack\mpack_write_u8(input_writer input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-911)

Source: [mpack-writer.h:576](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L576) · [mpack-writer.h:577](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L577)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_93efe0fac0270d80"></a>
## `mpack_write_uint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `value` | `uint64_t` | Scalar value encoded in the MessagePack output. † |

```c
MPACK_INLINE void mpack_write_uint ( mpack_writer_t * writer , uint64_t value )
```

Writes an unsigned integer in the most efficient packing available.

**Native result:** `void`.

**Call shape [`mpack_write_uint`](../document.lm2#L5498):**

```lm2
document\binary\mpack\mpack_write_uint(input_writer input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-writer.h:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-589)

Source: [mpack-writer.h:588](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L588) · [mpack-writer.h:589](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L589)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_6ae4f0263848e039"></a>
## `mpack_write_utf8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `length` | `uint32_t` | Length of the payload or compared string in bytes, excluding any C-string terminator. † |

```c
void mpack_write_utf8 ( mpack_writer_t * writer , const char * str , uint32_t length )
```

Writes a string, ensuring that it is valid UTF-8.

This does not accept any UTF-8 variant such as Modified UTF-8, CESU-8 or
WTF-8. Only pure UTF-8 is allowed.

You should not call mpack_finish_str() after calling this; this
performs both start and finish.

mpack_error_invalid if the string is not valid UTF-8

**Native result:** `void`.

**Call shape [`mpack_write_utf8`](../document.lm2#L5038):**

```lm2
document\binary\mpack\mpack_write_utf8(input_writer input_str input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:1340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1340)

Source: [mpack-writer.h:861](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L861) · [mpack-writer.h:872](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L872)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_4dad4c2af4a596f6"></a>
## `mpack_write_utf8_cstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `cstr` | `const_char_ptr` | Character data processed by this text operation. † |

```c
void mpack_write_utf8_cstr ( mpack_writer_t * writer , const char * cstr )
```

Writes a null-terminated string, ensuring that it is valid UTF-8. (The null-terminator is not written.)

This does not accept any UTF-8 variant such as Modified UTF-8, CESU-8 or
WTF-8. Only pure UTF-8 is allowed.

You should not call mpack_finish_str() after calling this; this
performs both start and finish.

mpack_error_invalid if the string is not valid UTF-8

**Native result:** `void`.

**Call shape [`mpack_write_utf8_cstr`](../document.lm2#L4935):**

```lm2
document\binary\mpack\mpack_write_utf8_cstr(input_writer input_cstr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:1349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1349)

Source: [mpack-writer.h:901](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L901) · [mpack-writer.h:913](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L913)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_f3f8c85f230e598b"></a>
## `mpack_write_utf8_cstr_or_nil`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `cstr` | `const_char_ptr` | Character data processed by this text operation. † |

```c
void mpack_write_utf8_cstr_or_nil ( mpack_writer_t * writer , const char * cstr )
```

Writes a null-terminated string ensuring that it is valid UTF-8, or writes nil if the given cstr pointer is NULL. (The null-terminator is not written.)

This does not accept any UTF-8 variant such as Modified UTF-8, CESU-8 or
WTF-8. Only pure UTF-8 is allowed.

You should not call mpack_finish_str() after calling this; this
performs both start and finish.

mpack_error_invalid if the string is not valid UTF-8

**Native result:** `void`.

**Call shape [`mpack_write_utf8_cstr_or_nil`](../document.lm2#L4943):**

```lm2
document\binary\mpack\mpack_write_utf8_cstr_or_nil(input_writer input_cstr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:1359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-1359)

Source: [mpack-writer.h:915](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L915) · [mpack-writer.h:928](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L928)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2b8976a67a745d6f"></a>
## `mpack_writer_buffer_left`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

**LMX result type:** `size_t`.

```c
MPACK_INLINE size_t mpack_writer_buffer_left ( mpack_writer_t * writer )
```

Returns the amount of space left in the buffer. This may be reset after a write if bytes are flushed to an underlying stream.

**Native result:** `size_t`.

**Call shape [`mpack_writer_buffer_left`](../document.lm2#L6753):**

```lm2
document\binary\mpack\mpack_writer_buffer_left(input_writer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-writer.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-492)

Source: [mpack-writer.h:488](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L488) · [mpack-writer.h:492](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L492)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_c65c200fe1e86757"></a>
## `mpack_writer_buffer_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

**LMX result type:** `size_t`.

```c
MPACK_INLINE size_t mpack_writer_buffer_size ( mpack_writer_t * writer )
```

Returns the (current) size of the buffer. This may change after a write if the flush callback changes the buffer.

**Native result:** `size_t`.

**Call shape [`mpack_writer_buffer_size`](../document.lm2#L6760):**

```lm2
document\binary\mpack\mpack_writer_buffer_size(input_writer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-writer.h:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-500)

Source: [mpack-writer.h:496](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L496) · [mpack-writer.h:500](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L500)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_4bdcb9ebc7c45162"></a>
## `mpack_writer_buffer_used`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

**LMX result type:** `size_t`.

```c
MPACK_INLINE size_t mpack_writer_buffer_used ( mpack_writer_t * writer )
```

Returns the number of bytes currently stored in the buffer. This may be less than the total number of bytes written if bytes have been flushed to an underlying stream.

**Native result:** `size_t`.

**Call shape [`mpack_writer_buffer_used`](../document.lm2#L6767):**

```lm2
document\binary\mpack\mpack_writer_buffer_used(input_writer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-writer.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-484)

Source: [mpack-writer.h:479](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L479) · [mpack-writer.h:484](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L484)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_ab9d21f22d7f79c3"></a>
## `mpack_writer_context`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

**LMX result type:** `@`.

```c
MPACK_INLINE void * mpack_writer_context ( mpack_writer_t * writer )
```

Returns the custom context for writer callbacks.

**Native result:** `void *`.

see: mpack_writer_set_context
see: mpack_writer_set_flush

**Call shape [`mpack_writer_context`](../document.lm2#L6742):**

```lm2
document\binary\mpack\mpack_writer_context(input_writer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-writer.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-400)

Source: [mpack-writer.h:394](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L394) · [mpack-writer.h:400](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L400)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_1feed7fdf766ac83"></a>
## `mpack_writer_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

**LMX result type:** `mpack_error_t`.

```c
mpack_error_t mpack_writer_destroy ( mpack_writer_t * writer )
```

Cleans up the MPack writer, flushing and closing the underlying stream, if any. Returns the final error state of the writer.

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

**Native result:** `mpack_error_t`.

see: mpack_writer_set_error_handler
see: mpack_writer_set_flush
see: mpack_writer_set_teardown
see: mpack_writer_flag_error
see: mpack_error_data

**Call shape [`mpack_writer_destroy`](../document.lm2#L6726):**

```lm2
document\binary\mpack\mpack_writer_destroy(input_writer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-531)

Source: [mpack-writer.h:330](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L330) · [mpack-writer.h:356](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L356)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_031ac310a99cd714"></a>
## `mpack_writer_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

**LMX result type:** `mpack_error_t`.

```c
MPACK_INLINE mpack_error_t mpack_writer_error ( mpack_writer_t * writer )
```

Queries the error state of the MPack writer.

If a writer is in an error state, you should discard all data since the
last time the error flag was checked. The error flag cannot be cleared.

**Native result:** `mpack_error_t`.

**Call shape [`mpack_writer_error`](../document.lm2#L6732):**

```lm2
document\binary\mpack\mpack_writer_error(input_writer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-writer.h:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-528)

Source: [mpack-writer.h:522](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L522) · [mpack-writer.h:528](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L528)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_4faaa64440a4d631"></a>
## `mpack_writer_flag_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `error` | `mpack_error_t` | MPack error code to describe or record in the object's error state. † |

```c
void mpack_writer_flag_error ( mpack_writer_t * writer , mpack_error_t error )
```

Places the writer in the given error state, calling the error callback if one is set.

This allows you to externally flag errors, for example if you are validating
data as you write it, or if you want to cancel writing in the middle of a
document. (The writer will assert if you try to destroy it without error and
with unclosed compound types. In this case you should flag mpack_error_data
before destroying it.)

If the writer is already in an error state, this call is ignored and no
error callback is called.

**Native result:** `void`.

see: mpack_writer_destroy
see: mpack_error_data

**Call shape [`mpack_writer_flag_error`](../document.lm2#L5197):**

```lm2
document\binary\mpack\mpack_writer_flag_error(input_writer input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-363)

Source: [mpack-writer.h:504](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L504) · [mpack-writer.h:520](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L520)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_4028be0111232b5d"></a>
## `mpack_writer_flush_message`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |

```c
void mpack_writer_flush_message ( mpack_writer_t * writer )
```

Flushes any buffered data to the underlying stream.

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

**Native result:** `void`.

**Call shape [`mpack_writer_flush_message`](../document.lm2#L6834):**

```lm2
document\binary\mpack\mpack_writer_flush_message(input_writer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-382)

Source: [mpack-writer.h:459](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L459) · [mpack-writer.h:477](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L477)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_07873768560b69d6"></a>
## `mpack_writer_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | The MPack writer. |
| `buffer` | `@char` | The buffer into which to write MessagePack data. |
| `size` | `size_t` | The size of the buffer. |

```c
void mpack_writer_init ( mpack_writer_t * writer , char * buffer , size_t size )
```

Initializes an MPack writer with the given buffer. The writer does not assume ownership of the buffer.

Trying to write past the end of the buffer will result in mpack_error_too_big
unless a flush function is set with mpack_writer_set_flush(). To use the data
without flushing, call mpack_writer_buffer_used() to determine the number of
bytes written.

**Native result:** `void`.

**Call shape [`mpack_writer_init`](../document.lm2#L5374):**

```lm2
document\binary\mpack\mpack_writer_init(input_writer input_buffer input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-124)

Source: [mpack-writer.h:231](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L231) · [mpack-writer.h:244](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L244)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_673b615344c00b20"></a>
## `mpack_writer_init_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `error` | `mpack_error_t` | MPack error code to describe or record in the object's error state. † |

```c
void mpack_writer_init_error ( mpack_writer_t * writer , mpack_error_t error )
```

Initializes an MPack writer directly into an error state. Use this if you are writing a wrapper to mpack_writer_init() which can fail its setup.

**Native result:** `void`.

**Call shape [`mpack_writer_init_error`](../document.lm2#L5205):**

```lm2
document\binary\mpack\mpack_writer_init_error(input_writer input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-139)

Source: [mpack-writer.h:267](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L267) · [mpack-writer.h:271](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L271)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_cbff09b5417446b4"></a>
## `mpack_writer_init_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `filename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

```c
MPACK_INLINE void mpack_writer_init_file ( mpack_writer_t * writer , const char * filename )
```

Deprecated.

**Native result:** `void`.

deprecated: Renamed to mpack_writer_init_filename().

**Call shape [`mpack_writer_init_file`](../document.lm2#L4954):**

```lm2
document\binary\mpack\mpack_writer_init_file(input_writer input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-writer.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-287)

Source: [mpack-writer.h:282](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L282) · [mpack-writer.h:287](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L287)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_13c0e4297473490b"></a>
## `mpack_writer_init_filename`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `filename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

```c
void mpack_writer_init_filename ( mpack_writer_t * writer , const char * filename )
```

Initializes an MPack writer that writes to a file.

mpack_error_memory if allocation fails
mpack_error_io if the file cannot be opened

**Native result:** `void`.

**Call shape [`mpack_writer_init_filename`](../document.lm2#L4961):**

```lm2
document\binary\mpack\mpack_writer_init_filename(input_writer input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-350)

Source: [mpack-writer.h:274](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L274) · [mpack-writer.h:280](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L280)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_076a676cd78471eb"></a>
## `mpack_writer_init_growable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | The MPack writer. |
| `data` | `@@char` | Where to place the allocated data. |
| `size` | `@size_t` | Where to write the size of the data. |

```c
void mpack_writer_init_growable ( mpack_writer_t * writer , char * * data , size_t * size )
```

Initializes an MPack writer using a growable buffer.

The data is placed in the given data pointer if and when the writer
is destroyed without error. The data pointer is NULL during writing,
and will remain NULL if an error occurs.

The allocated data must be freed with MPACK_FREE() (or simply free()
if MPack's allocator hasn't been customized.)

mpack_error_memory if the buffer fails to grow when
flushing.

**Native result:** `void`.

**Call shape [`mpack_writer_init_growable`](../document.lm2#L5388):**

```lm2
document\binary\mpack\mpack_writer_init_growable(input_writer input_data input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-276)

Source: [mpack-writer.h:247](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L247) · [mpack-writer.h:264](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L264)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_6c37617af322963d"></a>
## `mpack_writer_init_stdfile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | The MPack writer. |
| `stdfile` | `@FILE` | The FILE. |
| `close_when_done` | `native_bool` | If true, fclose() will be called on the FILE when it is no longer needed. If false, the file will not be flushed or closed when writing is done. |

```c
void mpack_writer_init_stdfile ( mpack_writer_t * writer , FILE * stdfile , bool close_when_done )
```

Initializes an MPack writer that writes to a libc FILE. This can be used to write to stdout or stderr, or to a file opened separately.

**Native result:** `void`.

note: The writer is buffered. If you want to write other data to the FILE in
between messages, you must flush it first.

see: mpack_writer_flush_message

**Call shape [`mpack_writer_init_stdfile`](../document.lm2#L5360):**

```lm2
document\binary\mpack\mpack_writer_init_stdfile(input_writer input_stdfile input_close_when_done)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-329)

Source: [mpack-writer.h:291](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L291) · [mpack-writer.h:306](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L306)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_8bf1978dceba90f3"></a>
## `mpack_writer_set_context`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | The MPack writer. |
| `context` | `@` | User data to pass to the writer callbacks. |

```c
MPACK_INLINE void mpack_writer_set_context ( mpack_writer_t * writer , void * context )
```

Sets the custom pointer to pass to the writer callbacks, such as flush or teardown.

**Native result:** `void`.

see: mpack_writer_context()

**Call shape [`mpack_writer_set_context`](../document.lm2#L5344):**

```lm2
document\binary\mpack\mpack_writer_set_context(input_writer input_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-writer.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-390)

Source: [mpack-writer.h:381](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L381) · [mpack-writer.h:390](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L390)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Unicode](https://en.wikipedia.org/wiki/Unicode) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_fbe555075402e1db"></a>
## `mpack_writer_set_error_handler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | The MPack writer. |
| `error_fn` | `mpack_writer_error_t` | The function to call when an error is flagged on the writer. |

```c
MPACK_INLINE void mpack_writer_set_error_handler ( mpack_writer_t * writer , mpack_writer_error_t error_fn )
```

Sets the error function to call when an error is flagged on the writer.

This should normally be used with mpack_writer_set_context() to register
a custom pointer to pass to the error function.

See the definition of mpack_writer_error_t for more information about
what you can do from an error callback.

**Native result:** `void`.

see: mpack_writer_error_t

**Call shape [`mpack_writer_set_error_handler`](../document.lm2#L5296):**

```lm2
document\binary\mpack\mpack_writer_set_error_handler(input_writer input_error_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-writer.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-433)

Source: [mpack-writer.h:420](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L420) · [mpack-writer.h:433](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L433)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_97db13325372ab5e"></a>
## `mpack_writer_set_flush`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | The MPack writer. |
| `flush` | `mpack_writer_flush_t` | The function to write out data from the buffer. |

```c
void mpack_writer_set_flush ( mpack_writer_t * writer , mpack_writer_flush_t flush )
```

Sets the flush function to write out the data when the buffer is full.

If no flush function is used, trying to write past the end of the
buffer will result in mpack_error_too_big.

This should normally be used with mpack_writer_set_context() to register
a custom pointer to pass to the flush function.

**Native result:** `void`.

see: mpack_writer_context()

**Call shape [`mpack_writer_set_flush`](../document.lm2#L5308):**

```lm2
document\binary\mpack\mpack_writer_set_flush(input_writer input_flush)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-147)

Source: [mpack-writer.h:404](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L404) · [mpack-writer.h:418](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L418)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_165b885842a63868"></a>
## `mpack_writer_set_teardown`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | The MPack writer. |
| `teardown` | `mpack_writer_teardown_t` | The function to call when the writer is destroyed. |

```c
MPACK_INLINE void mpack_writer_set_teardown ( mpack_writer_t * writer , mpack_writer_teardown_t teardown )
```

Sets the teardown function to call when the writer is destroyed.

This should normally be used with mpack_writer_set_context() to register
a custom pointer to pass to the teardown function.

**Native result:** `void`.

**Call shape [`mpack_writer_set_teardown`](../document.lm2#L5320):**

```lm2
document\binary\mpack\mpack_writer_set_teardown(input_writer input_teardown)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-writer.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-446)

Source: [mpack-writer.h:437](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L437) · [mpack-writer.h:446](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L446)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_e4fb99da4091d31b"></a>
## `mpack_writer_set_version`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `writer` | `@mpack_writer_t` | MessagePack writer and its encoding state. † |
| `version` | `mpack_version_t` | MessagePack format version controlling the writer's encoding choices. † |

```c
MPACK_INLINE void mpack_writer_set_version ( mpack_writer_t * writer , mpack_version_t version )
```

Sets the version of the MessagePack spec that will be generated.

This can be used to interface with older libraries that do not support
the newest MessagePack features (such as the `str8` type.)

**Native result:** `void`.

note: This requires `MPACK_COMPATIBILITY`.

**Call shape [`mpack_writer_set_version`](../document.lm2#L5284):**

```lm2
document\binary\mpack\mpack_writer_set_version(input_writer input_version)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mpack-writer.h:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-376)

Source: [mpack-writer.h:368](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L368) · [mpack-writer.h:376](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L376)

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

**Call shape [`mpack_writer_track_bytes`](../document.lm2#L5399):**

```lm2
document\binary\mpack\mpack_writer_track_bytes(input_writer input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-60)

**Implementation in header:** [mpack-writer.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-218)

Source: [mpack-writer.h:199](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L199)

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

**Call shape [`mpack_writer_track_pop`](../document.lm2#L5247):**

```lm2
document\binary\mpack\mpack_writer_track_pop(input_writer input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-50)

**Implementation in header:** [mpack-writer.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-210)

Source: [mpack-writer.h:197](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L197)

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

**Call shape [`mpack_writer_track_pop_builder`](../document.lm2#L5253):**

```lm2
document\binary\mpack\mpack_writer_track_pop_builder(input_writer input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-55)

**Implementation in header:** [mpack-writer.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-214)

Source: [mpack-writer.h:198](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L198)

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

**Call shape [`mpack_writer_track_push`](../document.lm2#L5272):**

```lm2
document\binary\mpack\mpack_writer_track_push(input_writer input_type input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-40)

**Implementation in header:** [mpack-writer.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-201)

Source: [mpack-writer.h:195](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L195)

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

**Call shape [`mpack_writer_track_push_builder`](../document.lm2#L5259):**

```lm2
document\binary\mpack\mpack_writer_track_push_builder(input_writer input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpack-writer.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=en#line-45)

**Implementation in header:** [mpack-writer.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=en#line-206)

Source: [mpack-writer.h:196](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L196)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MessagePack](https://en.wikipedia.org/wiki/MessagePack) · [Wikipedia: Serialization](https://en.wikipedia.org/wiki/Serialization) · [Repository: mpack](https://github.com/ludocode/mpack)
