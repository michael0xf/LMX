# core_helpers:ryu — method reference

Pinned source version: `pinned snapshot 2026-02-09 (upstream CMake version 2.0)`. License: Apache-2.0.

<a id="example"></a>
## LMX example · `d2s_buffered_n`

Write the number 1 in scientific notation. Supply a writable `buffer` of at least 25 bytes.

```lm2
ScientificText:
    @char: buffer
    return: int
    run:
        double: value := 1.0
        return: text\ryu\d2s_buffered_n(value buffer)
```

The first three bytes contain `1E0`. The function returns length 3 and omits the terminating zero.

[`d2s_buffered_n`](#method-capi_03546f11cfae0158)

## Practical examples

- [Format a decimal price and a small number](#scenario-more_data_ryu_decimal)

## Function examples

[`d2s`](#worked-capi_fd0a3185c5797f11)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_11025e2f6345f24a"></a>
## `d2exp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `double` | Binary floating-point value to format as decimal text. † |
| `precision` | `uint32_t` | Number of digits after the decimal point in the requested decimal representation. † |

**LMX result type:** `@char`.

```c
char * d2exp ( double d , uint32_t precision )
```

**Native result:** `char *`.

**Call shape [`d2exp`](../text.lm2#L8127):**

```lm2
text\ryu\d2exp(input_d input_precision)
```

**C implementation:** [d2fixed.c:814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=en#line-814)

Source: [ryu.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=en#line-40) · [LMX adapter: text.lm2:8120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-8120)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [C source: ryu.h:40 (ryu: d2exp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=en#line-40) · [LMX adapter: text.lm2:8120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-8120)


<a id="method-capi_77ce8f061c5aaffe"></a>
## `d2exp_buffered`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `double` | Binary floating-point value to format as decimal text. † |
| `precision` | `uint32_t` | Number of digits after the decimal point in the requested decimal representation. † |
| `result` | `@char` | Destination for the decimal text including its terminating zero. † |

```c
void d2exp_buffered ( double d , uint32_t precision , char * result )
```

**Native result:** `void`.

**Call shape [`d2exp_buffered`](../text.lm2#L8168):**

```lm2
text\ryu\d2exp_buffered(input_d input_precision input_result)
```

**C implementation:** [d2fixed.c:809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=en#line-809)

Source: [ryu.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=en#line-39) · [LMX adapter: text.lm2:8160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-8160)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [C source: ryu.h:39 (ryu: d2exp_buffered)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=en#line-39) · [LMX adapter: text.lm2:8160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-8160)


<a id="method-capi_cdbcbe22a8a84fae"></a>
## `d2exp_buffered_n`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `double` | Binary floating-point value to format as decimal text. † |
| `precision` | `uint32_t` | Number of digits after the decimal point in the requested decimal representation. † |
| `result` | `@char` | Destination for the decimal characters; this variant returns their count and does not append a terminating zero. † |

**LMX result type:** `int`.

```c
int d2exp_buffered_n ( double d , uint32_t precision , char * result )
```

**Native result:** `int`.

**Call shape [`d2exp_buffered_n`](../text.lm2#L8148):**

```lm2
text\ryu\d2exp_buffered_n(input_d input_precision input_result)
```

**C implementation:** [d2fixed.c:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=en#line-566)

Source: [ryu.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=en#line-38) · [LMX adapter: text.lm2:8138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-8138)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [C source: ryu.h:38 (ryu: d2exp_buffered_n)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=en#line-38) · [LMX adapter: text.lm2:8138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-8138)


<a id="method-capi_b5fb26a82ffe72f5"></a>
## `d2fixed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `double` | Binary floating-point value to format as decimal text. † |
| `precision` | `uint32_t` | Number of digits after the decimal point in the requested decimal representation. † |

**LMX result type:** `@char`.

```c
char * d2fixed ( double d , uint32_t precision )
```

**Native result:** `char *`.

**Call shape [`d2fixed`](../text.lm2#L8133):**

```lm2
text\ryu\d2fixed(input_d input_precision)
```

**C implementation:** [d2fixed.c:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=en#line-557)

Source: [ryu.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=en#line-36) · [LMX adapter: text.lm2:8120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-8120)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [C source: ryu.h:36 (ryu: d2fixed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=en#line-36) · [LMX adapter: text.lm2:8120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-8120)


<a id="method-capi_72fc51554d93895d"></a>
## `d2fixed_buffered`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `double` | Binary floating-point value to format as decimal text. † |
| `precision` | `uint32_t` | Number of digits after the decimal point in the requested decimal representation. † |
| `result` | `@char` | Destination for the decimal text including its terminating zero. † |

```c
void d2fixed_buffered ( double d , uint32_t precision , char * result )
```

**Native result:** `void`.

**Call shape [`d2fixed_buffered`](../text.lm2#L8175):**

```lm2
text\ryu\d2fixed_buffered(input_d input_precision input_result)
```

**C implementation:** [d2fixed.c:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=en#line-552)

Source: [ryu.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=en#line-35) · [LMX adapter: text.lm2:8160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-8160)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [C source: ryu.h:35 (ryu: d2fixed_buffered)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=en#line-35) · [LMX adapter: text.lm2:8160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-8160)


<a id="method-capi_186a896bcd88ac05"></a>
## `d2fixed_buffered_n`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `double` | Binary floating-point value to format as decimal text. † |
| `precision` | `uint32_t` | Number of digits after the decimal point in the requested decimal representation. † |
| `result` | `@char` | Destination for the decimal characters; this variant returns their count and does not append a terminating zero. † |

**LMX result type:** `int`.

```c
int d2fixed_buffered_n ( double d , uint32_t precision , char * result )
```

**Native result:** `int`.

**Call shape [`d2fixed_buffered_n`](../text.lm2#L8156):**

```lm2
text\ryu\d2fixed_buffered_n(input_d input_precision input_result)
```

**C implementation:** [d2fixed.c:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=en#line-358)

Source: [ryu.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=en#line-34) · [LMX adapter: text.lm2:8138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-8138)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [C source: ryu.h:34 (ryu: d2fixed_buffered_n)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=en#line-34) · [LMX adapter: text.lm2:8138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-8138)

<a id="scenario-more_data_ryu_decimal"></a>
**Format a decimal price and a small number**

Format a price with two decimal places and a small number in a short representation. The buffered_n variants return the byte count without a terminating zero.

```lm3
include: "../bindings/text.lm2"
include: "../bindings/standard.lm2"

RyuDecimal:
    return: int
    run:
        [32]char: price
        [32]char: small
        int: priceLength := text\d2fixed_buffered_n(12.5, 2, @price[0])
        int: smallLength := text\d2s_buffered_n(0.000000125, @small[0])
        Standard\assert(priceLength > 0 && priceLength < 32)
        Standard\assert(smallLength > 0 && smallLength < 32)
        price[priceLength] := 0
        small[smallLength] := 0
        Standard\assert(Standard\strcmp(@price[0], "12.50") = 0)
        Standard\assert(Standard\strcmp(@small[0], "1.25E-7") = 0)
        Standard\puts("price 12.50; small 1.25E-7")
        return: 0
```

Add a zero in each buffer’s remaining space and verify 12.50 and 1.25E-7. Fixed precision suits a price display, while the short representation preserves the numeric value.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_ryu_decimal.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_ryu_decimal.lm3&lang=en&ref=main#line-1)


<a id="method-capi_fd0a3185c5797f11"></a>
## `d2s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `double` | Binary floating-point value to format as decimal text. † |

**LMX result type:** `@char`.

```c
char * d2s ( double f )
```

**Native result:** `char *`.

**Call shape [`d2s`](../text.lm2#L8082):**

```lm2
text\ryu\d2s(input_f)
```

<a id="worked-capi_fd0a3185c5797f11"></a>
**LMX example · `d2s`**

Save the address returned by `d2s` and check it before accessing the data.

```lm2
@char: address := text\ryu\d2s(f)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [d2s.c:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2s.c&lang=en#line-505)

Source: [ryu.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=en#line-28) · [LMX adapter: text.lm2:8077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-8077)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [C source: ryu.h:28 (ryu: d2s)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=en#line-28) · [LMX adapter: text.lm2:8077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-8077)


<a id="method-capi_ff5cc0f5708b61df"></a>
## `d2s_buffered`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `double` | Binary floating-point value to format as decimal text. † |
| `result` | `@char` | Destination for the decimal text including its terminating zero. † |

```c
void d2s_buffered ( double f , char * result )
```

**Native result:** `void`.

**Call shape [`d2s_buffered`](../text.lm2#L8115):**

```lm2
text\ryu\d2s_buffered(input_f input_result)
```

**C implementation:** [d2s.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2s.c&lang=en#line-498)

Source: [ryu.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=en#line-27) · [LMX adapter: text.lm2:8109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-8109)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [C source: ryu.h:27 (ryu: d2s_buffered)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=en#line-27) · [LMX adapter: text.lm2:8109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-8109)


<a id="method-capi_03546f11cfae0158"></a>
## `d2s_buffered_n`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `double` | Binary floating-point value to format as decimal text. † |
| `result` | `@char` | Destination for the decimal characters; this variant returns their count and does not append a terminating zero. † |

**LMX result type:** `int`.

```c
int d2s_buffered_n ( double f , char * result )
```

**Native result:** `int`.

**Call shape [`d2s_buffered_n`](../text.lm2#L8105):**

```lm2
text\ryu\d2s_buffered_n(input_f input_result)
```

**C implementation:** [d2s.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2s.c&lang=en#line-454)

Source: [ryu.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=en#line-26) · [LMX adapter: text.lm2:8097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-8097)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [C source: ryu.h:26 (ryu: d2s_buffered_n)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=en#line-26) · [LMX adapter: text.lm2:8097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-8097)


<a id="method-capi_21c07d03e1e746aa"></a>
## `f2s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `float` | Binary floating-point value to format as decimal text. † |

**LMX result type:** `@char`.

```c
char * f2s ( float f )
```

**Native result:** `char *`.

**Call shape [`f2s`](../text.lm2#L8092):**

```lm2
text\ryu\f2s(input_f)
```

**C implementation:** [f2s.c:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Ff2s.c&lang=en#line-341)

Source: [ryu.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=en#line-32) · [LMX adapter: text.lm2:8087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-8087)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [C source: ryu.h:32 (ryu: f2s)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=en#line-32) · [LMX adapter: text.lm2:8087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-8087)


<a id="method-capi_8caf7ed9e43a3908"></a>
## `f2s_buffered`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `float` | Binary floating-point value to format as decimal text. † |
| `result` | `@char` | Destination for the decimal text including its terminating zero. † |

```c
void f2s_buffered ( float f , char * result )
```

**Native result:** `void`.

**Call shape [`f2s_buffered`](../text.lm2#L8198):**

```lm2
text\ryu\f2s_buffered(input_f input_result)
```

**C implementation:** [f2s.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Ff2s.c&lang=en#line-334)

Source: [ryu.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=en#line-31) · [LMX adapter: text.lm2:8192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-8192)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [C source: ryu.h:31 (ryu: f2s_buffered)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=en#line-31) · [LMX adapter: text.lm2:8192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-8192)


<a id="method-capi_f03718d55ca214de"></a>
## `f2s_buffered_n`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `float` | Binary floating-point value to format as decimal text. † |
| `result` | `@char` | Destination for the decimal characters; this variant returns their count and does not append a terminating zero. † |

**LMX result type:** `int`.

```c
int f2s_buffered_n ( float f , char * result )
```

**Native result:** `int`.

**Call shape [`f2s_buffered_n`](../text.lm2#L8188):**

```lm2
text\ryu\f2s_buffered_n(input_f input_result)
```

**C implementation:** [f2s.c:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Ff2s.c&lang=en#line-308)

Source: [ryu.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=en#line-30) · [LMX adapter: text.lm2:8180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-8180)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Floating-point arithmetic](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [C source: ryu.h:30 (ryu: f2s_buffered_n)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=en#line-30) · [LMX adapter: text.lm2:8180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-8180)
