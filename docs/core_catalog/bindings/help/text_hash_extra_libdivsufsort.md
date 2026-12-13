# text_hash_extra:libdivsufsort — method reference

Pinned source version: `2.0.2-1; pinned upstream commit`. License: MIT.

<a id="example"></a>
## LMX example · `sa_search`

Find `ana` in `banana`. The suffix array `[5, 3, 1, 0, 4, 2]` orders the starting positions of suffixes alphabetically. Provide a slot for the first matching array index.

```lm2
CountOccurrences:
    const: @text\search\libdivsufsort\sauchar_t: original
    const: @text\search\libdivsufsort\sauchar_t: pattern
    const: @text\search\libdivsufsort\saidx_t: suffixes
    @text\search\libdivsufsort\saidx_t: firstMatch
    return: text\search\libdivsufsort\saidx_t
    run:
        text\search\libdivsufsort\saidx_t: textSize := 6
        text\search\libdivsufsort\saidx_t: patternSize := 3
        text\search\libdivsufsort\saidx_t: count := 6
        return: text\search\libdivsufsort\sa_search(original textSize pattern patternSize suffixes count firstMatch)
```

The count is 2. The matches start at offsets 1 and 3 in the original word and overlap by one letter.

[`sa_search`](#method-capi_c8c7c525f1a33517)

## Practical examples

- [Find repeated text through a suffix array](#scenario-more_data_divsufsort_search)

## Function examples

[`divsufsort_version`](#worked-capi_9125061f60b06864)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_af48fd6d7626511a"></a>
## `bw_transform`

Constructs the burrows-wheeler transformed string of a given string and suffix array.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `const: @sauchar_t` | [0..n-1] The input string. |
| `U` | `@sauchar_t` | [0..n-1] The output string. (can be T) |
| `SA` | `@saidx_t` | [0..n-1] The suffix array. (can be NULL) |
| `n` | `saidx_t` | The length of the given string. |
| `idx` | `@saidx_t` | The output primary index. |

**LMX result type:** `saint_t`.

```c
DIVSUFSORT_API saint_t bw_transform ( const sauchar_t * T , sauchar_t * U , saidx_t * SA , saidx_t n , saidx_t * idx )
```

**Result:** 0 if no error occurred, -1 or -2 otherwise.

**Call shape [`bw_transform`](../text.lm2#L9261):**

```lm2
text\search\libdivsufsort\bw_transform(input_T input_U input_SA input_n input_idx)
```

<details>
<summary>Details from the library documentation</summary>

Burrows-Wheeler transform.

</details>

**C implementation:** [utils.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-53)

Source: [utils.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-51) · [divsufsort.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=en#line-101) · [LMX adapter: text.lm2:9246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9246) · [divsufsort.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=en#line-112) · [LMX adapter: text.lm2:9246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9246)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_2957d5a498a53626"></a>
## `bw_transform64`

Constructs the burrows-wheeler transformed string of a given string and suffix array.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `const: @sauchar_t` | [0..n-1] The input string. |
| `U` | `@sauchar_t` | [0..n-1] The output string. (can be T) |
| `SA` | `@saidx64_t` | [0..n-1] The suffix array. (can be NULL) |
| `n` | `saidx64_t` | The length of the given string. |
| `idx` | `@saidx64_t` | The output primary index. |

**LMX result type:** `saint_t`.

```c
DIVSUFSORT_API saint_t bw_transform64 ( const sauchar_t * T , sauchar_t * U , saidx64_t * SA , saidx64_t n , saidx64_t * idx )
```

**Result:** 0 if no error occurred, -1 or -2 otherwise.

**Call shape [`bw_transform64`](../text.lm2#L9204):**

```lm2
text\search\libdivsufsort\bw_transform64(input_T input_U input_SA input_n input_idx)
```

**C implementation:** [utils.c:53 (bw_transform)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-53)

Source: [divsufsort64.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-101) · [LMX adapter: text.lm2:9189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9189) · [divsufsort64.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-112) · [LMX adapter: text.lm2:9189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9189)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_1a7b6b762be13f3c"></a>
## `divbwt`

Constructs the burrows-wheeler transformed string of a given string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `const: @sauchar_t` | [0..n-1] The input string. |
| `U` | `@sauchar_t` | [0..n-1] The output string. (can be T) |
| `A` | `@saidx_t` | [0..n-1] The temporary array. (can be NULL) |
| `n` | `saidx_t` | The length of the given string. |

**LMX result type:** `saidx_t`.

```c
DIVSUFSORT_API saidx_t divbwt ( const sauchar_t * T , sauchar_t * U , saidx_t * A , saidx_t n )
```

**Result:** The primary index if no error occurred, -1 or -2 otherwise.

**Call shape [`divbwt`](../text.lm2#L9241):**

```lm2
text\search\libdivsufsort\divbwt(input_T input_U input_A input_n)
```

**C implementation:** [divsufsort.c:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=en#line-361)

Source: [divsufsort.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=en#line-80) · [LMX adapter: text.lm2:9228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9228) · [divsufsort.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=en#line-90) · [LMX adapter: text.lm2:9228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9228)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_9648ae06163225a7"></a>
## `divbwt64`

Constructs the burrows-wheeler transformed string of a given string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `const: @sauchar_t` | [0..n-1] The input string. |
| `U` | `@sauchar_t` | [0..n-1] The output string. (can be T) |
| `A` | `@saidx64_t` | [0..n-1] The temporary array. (can be NULL) |
| `n` | `saidx64_t` | The length of the given string. |

**LMX result type:** `saidx64_t`.

```c
DIVSUFSORT_API saidx64_t divbwt64 ( const sauchar_t * T , sauchar_t * U , saidx64_t * A , saidx64_t n )
```

**Result:** The primary index if no error occurred, -1 or -2 otherwise.

**Call shape [`divbwt64`](../text.lm2#L9184):**

```lm2
text\search\libdivsufsort\divbwt64(input_T input_U input_A input_n)
```

**C implementation:** [divsufsort.c:361 (divbwt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=en#line-361)

Source: [divsufsort64.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-80) · [LMX adapter: text.lm2:9171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9171) · [divsufsort64.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-90) · [LMX adapter: text.lm2:9171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9171)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_f6d85bd795f8a2c5"></a>
## `divsufsort`

Constructs the suffix array of a given string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `const: @sauchar_t` | [0..n-1] The input string. |
| `SA` | `@saidx_t` | [0..n-1] The output array of suffixes. |
| `n` | `saidx_t` | The length of the given string. |

**LMX result type:** `saint_t`.

```c
DIVSUFSORT_API saint_t divsufsort ( const sauchar_t * T , saidx_t * SA , saidx_t n )
```

**Result:** 0 if no error occurred, -1 or -2 otherwise.

**Call shape [`divsufsort`](../text.lm2#L9166):**

```lm2
text\search\libdivsufsort\divsufsort(input_T input_SA input_n)
```

<details>
<summary>Details from the library documentation</summary>

- Function -

</details>

**C implementation:** [divsufsort.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=en#line-332)

Source: [divsufsort.c:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=en#line-329) · [divsufsort.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=en#line-69) · [LMX adapter: text.lm2:9155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9155) · [divsufsort.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=en#line-78) · [LMX adapter: text.lm2:9155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9155)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)

<a id="scenario-more_data_divsufsort_search"></a>
**Find repeated text through a suffix array**

A suffix array sorts every ending of a string and stores each starting position. Build one for banana and find the interval whose suffixes begin with ana.

```lm3
include: "../bindings/text.lm2"
include: "../bindings/standard.lm2"

DivsufsortSearch:
    return: int
    run:
        []char: sourceText := "banana\0"
        [6]int32_t:
            expected := [5, 3, 1, 0, 4, 2]
            suffixes
        int32_t: first := -1
        Standard\assert(text\search\divsufsort((cast: (const: @text\search\libdivsufsort\sauchar_t) @sourceText[0]), @suffixes[0], 6) = 0)
        Standard\assert(text\search\sufcheck((cast: (const: @text\search\libdivsufsort\sauchar_t) @sourceText[0]), @suffixes[0], 6, 0) = 0)
        Standard\assert(Standard\memcmp(@suffixes[0], @expected[0], 6 * sizeof(expected[0])) = 0)
        Standard\assert(text\search\sa_search((cast: (const: @text\search\libdivsufsort\sauchar_t) @sourceText[0]), 6, (cast: (const: @text\search\libdivsufsort\sauchar_t) "ana"), 3, @suffixes[0], 6, @first) = 2)
        Standard\assert(first = 1 && suffixes[first] = 3 && suffixes[first + 1] = 1)
        Standard\puts("banana: ana occurs at positions 1 and 3")
        return: 0
```

Check the complete order 5, 3, 1, 0, 4, 2 and two ana matches at source positions 1 and 3. Search returns an interval within the suffix array.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_divsufsort_search.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_divsufsort_search.lm3&lang=en&ref=main#line-1)


<a id="method-capi_f5d2f2b48925b702"></a>
## `divsufsort64`

Constructs the suffix array of a given string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `const: @sauchar_t` | [0..n-1] The input string. |
| `SA` | `@saidx64_t` | [0..n-1] The output array of suffixes. |
| `n` | `saidx64_t` | The length of the given string. |

**LMX result type:** `saint_t`.

```c
DIVSUFSORT_API saint_t divsufsort64 ( const sauchar_t * T , saidx64_t * SA , saidx64_t n )
```

**Result:** 0 if no error occurred, -1 or -2 otherwise.

**Call shape [`divsufsort64`](../text.lm2#L9150):**

```lm2
text\search\libdivsufsort\divsufsort64(input_T input_SA input_n)
```

**C implementation:** [divsufsort.c:332 (divsufsort)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=en#line-332)

Source: [divsufsort64.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-69) · [LMX adapter: text.lm2:9139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9139) · [divsufsort64.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-78) · [LMX adapter: text.lm2:9139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9139)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_0866815a9cada866"></a>
## `divsufsort64_version`

Returns the version of the divsufsort library.

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
DIVSUFSORT_API const char * divsufsort64_version ( void )
```

**Result:** The version number string.

**Call shape [`divsufsort64_version`](../text.lm2#L9387):**

```lm2
text\search\libdivsufsort\divsufsort64_version()
```

**C implementation:** [divsufsort.c:396 (divsufsort_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=en#line-396)

Source: [divsufsort64.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-92) · [LMX adapter: text.lm2:9380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9380) · [divsufsort64.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-98) · [LMX adapter: text.lm2:9380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9380)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_9125061f60b06864"></a>
## `divsufsort_version`

Returns the version of the divsufsort library.

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
DIVSUFSORT_API const char * divsufsort_version ( void )
```

**Result:** The version number string.

**Call shape [`divsufsort_version`](../text.lm2#L9394):**

```lm2
text\search\libdivsufsort\divsufsort_version()
```

<a id="worked-capi_9125061f60b06864"></a>
**LMX example · `divsufsort_version`**

Save the address returned by `divsufsort_version` and check it before accessing the data.

```lm2
const: @char: address := text\search\libdivsufsort\divsufsort_version()
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [divsufsort.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=en#line-396)

Source: [divsufsort.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=en#line-92) · [LMX adapter: text.lm2:9380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9380) · [divsufsort.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=en#line-98) · [LMX adapter: text.lm2:9380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9380)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_4738d10ac93df67e"></a>
## `inverse_bw_transform`

Inverse BW-transforms a given BWTed string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `const: @sauchar_t` | [0..n-1] The input string. |
| `U` | `@sauchar_t` | [0..n-1] The output string. (can be T) |
| `A` | `@saidx_t` | [0..n-1] The temporary array. (can be NULL) |
| `n` | `saidx_t` | The length of the given string. |
| `idx` | `saidx_t` | The primary index. |

**LMX result type:** `saint_t`.

```c
DIVSUFSORT_API saint_t inverse_bw_transform ( const sauchar_t * T , sauchar_t * U , saidx_t * A , saidx_t n , saidx_t idx )
```

**Result:** 0 if no error occurred, -1 or -2 otherwise.

**Call shape [`inverse_bw_transform`](../text.lm2#L9280):**

```lm2
text\search\libdivsufsort\inverse_bw_transform(input_T input_U input_A input_n input_idx)
```

<details>
<summary>Details from the library documentation</summary>

Inverse Burrows-Wheeler transform.

</details>

**C implementation:** [utils.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-112)

Source: [utils.c:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-110) · [divsufsort.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=en#line-116) · [LMX adapter: text.lm2:9266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9266) · [divsufsort.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=en#line-127) · [LMX adapter: text.lm2:9266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9266)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_4f695560a8afe151"></a>
## `inverse_bw_transform64`

Inverse BW-transforms a given BWTed string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `const: @sauchar_t` | [0..n-1] The input string. |
| `U` | `@sauchar_t` | [0..n-1] The output string. (can be T) |
| `A` | `@saidx64_t` | [0..n-1] The temporary array. (can be NULL) |
| `n` | `saidx64_t` | The length of the given string. |
| `idx` | `saidx64_t` | The primary index. |

**LMX result type:** `saint_t`.

```c
DIVSUFSORT_API saint_t inverse_bw_transform64 ( const sauchar_t * T , sauchar_t * U , saidx64_t * A , saidx64_t n , saidx64_t idx )
```

**Result:** 0 if no error occurred, -1 or -2 otherwise.

**Call shape [`inverse_bw_transform64`](../text.lm2#L9223):**

```lm2
text\search\libdivsufsort\inverse_bw_transform64(input_T input_U input_A input_n input_idx)
```

**C implementation:** [utils.c:112 (inverse_bw_transform)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-112)

Source: [divsufsort64.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-116) · [LMX adapter: text.lm2:9209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9209) · [divsufsort64.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-127) · [LMX adapter: text.lm2:9209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9209)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_c8c7c525f1a33517"></a>
## `sa_search`

Search for the pattern P in the string T.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `const: @sauchar_t` | [0..Tsize-1] The input string. |
| `Tsize` | `saidx_t` | The length of the given string. |
| `P` | `const: @sauchar_t` | [0..Psize-1] The input pattern string. |
| `Psize` | `saidx_t` | The length of the given pattern string. |
| `SA` | `const: @saidx_t` | [0..SAsize-1] The input suffix array. |
| `SAsize` | `saidx_t` | The length of the given suffix array. |
| `left` | `@saidx_t` | Optional output receiving the left boundary of the matching suffix-array interval, or the insertion position when no suffix matches. † |

**LMX result type:** `saidx_t`.

```c
DIVSUFSORT_API saidx_t sa_search ( const sauchar_t * T , saidx_t Tsize , const sauchar_t * P , saidx_t Psize , const saidx_t * SA , saidx_t SAsize , saidx_t * left )
```

**Result:** The count of matches if no error occurred, -1 otherwise.

**Call shape [`sa_search`](../text.lm2#L9376):**

```lm2
text\search\libdivsufsort\sa_search(input_T input_Tsize input_P input_Psize input_SA input_SAsize input_left)
```

**C implementation:** [utils.c:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-259)

Source: [utils.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-257) · [divsufsort.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=en#line-143) · [LMX adapter: text.lm2:9356](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9356) · [divsufsort.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=en#line-156) · [LMX adapter: text.lm2:9356](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9356)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_83779f30125c1d5e"></a>
## `sa_search64`

Search for the pattern P in the string T.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `const: @sauchar_t` | [0..Tsize-1] The input string. |
| `Tsize` | `saidx64_t` | The length of the given string. |
| `P` | `const: @sauchar_t` | [0..Psize-1] The input pattern string. |
| `Psize` | `saidx64_t` | The length of the given pattern string. |
| `SA` | `const: @saidx64_t` | [0..SAsize-1] The input suffix array. |
| `SAsize` | `saidx64_t` | The length of the given suffix array. |
| `left` | `@saidx64_t` | Optional output receiving the left boundary of the matching suffix-array interval, or the insertion position when no suffix matches. † |

**LMX result type:** `saidx64_t`.

```c
DIVSUFSORT_API saidx64_t sa_search64 ( const sauchar_t * T , saidx64_t Tsize , const sauchar_t * P , saidx64_t Psize , const saidx64_t * SA , saidx64_t SAsize , saidx64_t * left )
```

**Result:** The count of matches if no error occurred, -1 otherwise.

**Call shape [`sa_search64`](../text.lm2#L9328):**

```lm2
text\search\libdivsufsort\sa_search64(input_T input_Tsize input_P input_Psize input_SA input_SAsize input_left)
```

**C implementation:** [utils.c:259 (sa_search)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-259)

Source: [divsufsort64.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-143) · [LMX adapter: text.lm2:9308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9308) · [divsufsort64.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-156) · [LMX adapter: text.lm2:9308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9308)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_c2391992e9bd7f39"></a>
## `sa_simplesearch`

Search for the character c in the string T.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `const: @sauchar_t` | [0..Tsize-1] The input string. |
| `Tsize` | `saidx_t` | The length of the given string. |
| `SA` | `const: @saidx_t` | [0..SAsize-1] The input suffix array. |
| `SAsize` | `saidx_t` | The length of the given suffix array. |
| `c` | `saint_t` | The input character. |
| `left` | `@saidx_t` | Optional output receiving the left boundary of the matching suffix-array interval, or the insertion position when no suffix matches. † |

**LMX result type:** `saidx_t`.

```c
DIVSUFSORT_API saidx_t sa_simplesearch ( const sauchar_t * T , saidx_t Tsize , const saidx_t * SA , saidx_t SAsize , saint_t c , saidx_t * left )
```

**Result:** The count of matches if no error occurred, -1 otherwise.

**Call shape [`sa_simplesearch`](../text.lm2#L9351):**

```lm2
text\search\libdivsufsort\sa_simplesearch(input_T input_Tsize input_SA input_SAsize input_c input_left)
```

**C implementation:** [utils.c:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-329)

Source: [utils.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-327) · [divsufsort.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=en#line-161) · [LMX adapter: text.lm2:9333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9333) · [divsufsort.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=en#line-173) · [LMX adapter: text.lm2:9333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9333)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_f6362690546d82d9"></a>
## `sa_simplesearch64`

Search for the character c in the string T.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `const: @sauchar_t` | [0..Tsize-1] The input string. |
| `Tsize` | `saidx64_t` | The length of the given string. |
| `SA` | `const: @saidx64_t` | [0..SAsize-1] The input suffix array. |
| `SAsize` | `saidx64_t` | The length of the given suffix array. |
| `c` | `saint_t` | The input character. |
| `left` | `@saidx64_t` | Optional output receiving the left boundary of the matching suffix-array interval, or the insertion position when no suffix matches. † |

**LMX result type:** `saidx64_t`.

```c
DIVSUFSORT_API saidx64_t sa_simplesearch64 ( const sauchar_t * T , saidx64_t Tsize , const saidx64_t * SA , saidx64_t SAsize , saint_t c , saidx64_t * left )
```

**Result:** The count of matches if no error occurred, -1 otherwise.

**Call shape [`sa_simplesearch64`](../text.lm2#L9303):**

```lm2
text\search\libdivsufsort\sa_simplesearch64(input_T input_Tsize input_SA input_SAsize input_c input_left)
```

**C implementation:** [utils.c:329 (sa_simplesearch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-329)

Source: [divsufsort64.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-161) · [LMX adapter: text.lm2:9285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9285) · [divsufsort64.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-173) · [LMX adapter: text.lm2:9285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9285)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_7ac751ca212a143e"></a>
## `sufcheck`

Checks the correctness of a given suffix array.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `const: @sauchar_t` | [0..n-1] The input string. |
| `SA` | `const: @saidx_t` | [0..n-1] The input suffix array. |
| `n` | `saidx_t` | The length of the given string. |
| `verbose` | `saint_t` | The verbose mode. |

**LMX result type:** `saint_t`.

```c
DIVSUFSORT_API saint_t sufcheck ( const sauchar_t * T , const saidx_t * SA , saidx_t n , saint_t verbose )
```

**Result:** 0 if no error occurred.

**Call shape [`sufcheck`](../text.lm2#L9134):**

```lm2
text\search\libdivsufsort\sufcheck(input_T input_SA input_n input_verbose)
```

<details>
<summary>Details from the library documentation</summary>

Checks the suffix array SA of the string T.

</details>

**C implementation:** [utils.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-161)

Source: [utils.c:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-159) · [divsufsort.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=en#line-131) · [LMX adapter: text.lm2:9121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9121) · [divsufsort.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort.h&lang=en#line-141) · [LMX adapter: text.lm2:9121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9121)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_4307fdc3ed19ce63"></a>
## `sufcheck64`

Checks the correctness of a given suffix array.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `const: @sauchar_t` | [0..n-1] The input string. |
| `SA` | `const: @saidx64_t` | [0..n-1] The input suffix array. |
| `n` | `saidx64_t` | The length of the given string. |
| `verbose` | `saint_t` | The verbose mode. |

**LMX result type:** `saint_t`.

```c
DIVSUFSORT_API saint_t sufcheck64 ( const sauchar_t * T , const saidx64_t * SA , saidx64_t n , saint_t verbose )
```

**Result:** 0 if no error occurred.

**Call shape [`sufcheck64`](../text.lm2#L9116):**

```lm2
text\search\libdivsufsort\sufcheck64(input_T input_SA input_n input_verbose)
```

**C implementation:** [utils.c:161 (sufcheck)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-161)

Source: [divsufsort64.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-131) · [LMX adapter: text.lm2:9103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9103) · [divsufsort64.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Ftext_hash_extra%2Finclude%2Fdivsufsort64.h&lang=en#line-141) · [LMX adapter: text.lm2:9103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9103)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)
