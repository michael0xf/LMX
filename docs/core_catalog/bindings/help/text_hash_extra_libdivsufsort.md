# text_hash_extra:libdivsufsort — method reference

Pinned source version: `2.0.2-1; pinned upstream commit`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_af48fd6d7626511a"></a>
## `bw_transform`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `@const_sauchar_t` | [0..n-1] The input string. |
| `U` | `@sauchar_t` | [0..n-1] The output string. (can be T) |
| `SA` | `@saidx_t` | [0..n-1] The suffix array. (can be NULL) |
| `n` | `saidx_t` | The length of the given string. |
| `idx` | `@saidx_t` | The output primary index. |

**LMX result type:** `saint_t`.

```c
DIVSUFSORT_API saint_t bw_transform ( const sauchar_t * T , sauchar_t * U , saidx_t * SA , saidx_t n , saidx_t * idx )
```

Constructs the burrows-wheeler transformed string of a given string and suffix array.

Burrows-Wheeler transform.

**Result:** 0 if no error occurred, -1 or -2 otherwise.

**Call shape [`bw_transform`](../text.lm2#L9265):**

```lm2
text\search\libdivsufsort\bw_transform(input_T input_U input_SA input_n input_idx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [utils.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-53)

Source: [utils.c:51](https://github.com/y-256/libdivsufsort/blob/5f60d6f026c30fb4ac296f696b3c8b0eb71bd428/lib/utils.c#L51) · [divsufsort.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L101) · [divsufsort.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L112)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_2957d5a498a53626"></a>
## `bw_transform64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `@const_sauchar_t` | [0..n-1] The input string. |
| `U` | `@sauchar_t` | [0..n-1] The output string. (can be T) |
| `SA` | `@saidx64_t` | [0..n-1] The suffix array. (can be NULL) |
| `n` | `saidx64_t` | The length of the given string. |
| `idx` | `@saidx64_t` | The output primary index. |

**LMX result type:** `saint_t`.

```c
DIVSUFSORT_API saint_t bw_transform64 ( const sauchar_t * T , sauchar_t * U , saidx64_t * SA , saidx64_t n , saidx64_t * idx )
```

Constructs the burrows-wheeler transformed string of a given string and suffix array.

**Result:** 0 if no error occurred, -1 or -2 otherwise.

**Call shape [`bw_transform64`](../text.lm2#L9207):**

```lm2
text\search\libdivsufsort\bw_transform64(input_T input_U input_SA input_n input_idx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [utils.c:53 (bw_transform)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-53)

Source: [divsufsort64.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L101) · [divsufsort64.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L112)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_1a7b6b762be13f3c"></a>
## `divbwt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `@const_sauchar_t` | [0..n-1] The input string. |
| `U` | `@sauchar_t` | [0..n-1] The output string. (can be T) |
| `A` | `@saidx_t` | [0..n-1] The temporary array. (can be NULL) |
| `n` | `saidx_t` | The length of the given string. |

**LMX result type:** `saidx_t`.

```c
DIVSUFSORT_API saidx_t divbwt ( const sauchar_t * T , sauchar_t * U , saidx_t * A , saidx_t n )
```

Constructs the burrows-wheeler transformed string of a given string.

**Result:** The primary index if no error occurred, -1 or -2 otherwise.

**Call shape [`divbwt`](../text.lm2#L9245):**

```lm2
text\search\libdivsufsort\divbwt(input_T input_U input_A input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [divsufsort.c:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=en#line-361)

Source: [divsufsort.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L80) · [divsufsort.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L90)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_9648ae06163225a7"></a>
## `divbwt64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `@const_sauchar_t` | [0..n-1] The input string. |
| `U` | `@sauchar_t` | [0..n-1] The output string. (can be T) |
| `A` | `@saidx64_t` | [0..n-1] The temporary array. (can be NULL) |
| `n` | `saidx64_t` | The length of the given string. |

**LMX result type:** `saidx64_t`.

```c
DIVSUFSORT_API saidx64_t divbwt64 ( const sauchar_t * T , sauchar_t * U , saidx64_t * A , saidx64_t n )
```

Constructs the burrows-wheeler transformed string of a given string.

**Result:** The primary index if no error occurred, -1 or -2 otherwise.

**Call shape [`divbwt64`](../text.lm2#L9187):**

```lm2
text\search\libdivsufsort\divbwt64(input_T input_U input_A input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [divsufsort.c:361 (divbwt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=en#line-361)

Source: [divsufsort64.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L80) · [divsufsort64.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L90)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_f6d85bd795f8a2c5"></a>
## `divsufsort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `@const_sauchar_t` | [0..n-1] The input string. |
| `SA` | `@saidx_t` | [0..n-1] The output array of suffixes. |
| `n` | `saidx_t` | The length of the given string. |

**LMX result type:** `saint_t`.

```c
DIVSUFSORT_API saint_t divsufsort ( const sauchar_t * T , saidx_t * SA , saidx_t n )
```

Constructs the suffix array of a given string.

- Function -

**Result:** 0 if no error occurred, -1 or -2 otherwise.

**Call shape [`divsufsort`](../text.lm2#L9169):**

```lm2
text\search\libdivsufsort\divsufsort(input_T input_SA input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [divsufsort.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=en#line-332)

Source: [divsufsort.c:329](https://github.com/y-256/libdivsufsort/blob/5f60d6f026c30fb4ac296f696b3c8b0eb71bd428/lib/divsufsort.c#L329) · [divsufsort.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L69) · [divsufsort.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L78)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_f5d2f2b48925b702"></a>
## `divsufsort64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `@const_sauchar_t` | [0..n-1] The input string. |
| `SA` | `@saidx64_t` | [0..n-1] The output array of suffixes. |
| `n` | `saidx64_t` | The length of the given string. |

**LMX result type:** `saint_t`.

```c
DIVSUFSORT_API saint_t divsufsort64 ( const sauchar_t * T , saidx64_t * SA , saidx64_t n )
```

Constructs the suffix array of a given string.

**Result:** 0 if no error occurred, -1 or -2 otherwise.

**Call shape [`divsufsort64`](../text.lm2#L9153):**

```lm2
text\search\libdivsufsort\divsufsort64(input_T input_SA input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [divsufsort.c:332 (divsufsort)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=en#line-332)

Source: [divsufsort64.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L69) · [divsufsort64.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L78)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_0866815a9cada866"></a>
## `divsufsort64_version`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
DIVSUFSORT_API const char * divsufsort64_version ( void )
```

Returns the version of the divsufsort library.

**Result:** The version number string.

**Call shape [`divsufsort64_version`](../text.lm2#L9388):**

```lm2
text\search\libdivsufsort\divsufsort64_version()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [divsufsort.c:396 (divsufsort_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=en#line-396)

Source: [divsufsort64.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L92) · [divsufsort64.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L98)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_9125061f60b06864"></a>
## `divsufsort_version`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
DIVSUFSORT_API const char * divsufsort_version ( void )
```

Returns the version of the divsufsort library.

**Result:** The version number string.

**Call shape [`divsufsort_version`](../text.lm2#L9395):**

```lm2
text\search\libdivsufsort\divsufsort_version()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [divsufsort.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Fdivsufsort.c&lang=en#line-396)

Source: [divsufsort.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L92) · [divsufsort.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L98)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_4738d10ac93df67e"></a>
## `inverse_bw_transform`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `@const_sauchar_t` | [0..n-1] The input string. |
| `U` | `@sauchar_t` | [0..n-1] The output string. (can be T) |
| `A` | `@saidx_t` | [0..n-1] The temporary array. (can be NULL) |
| `n` | `saidx_t` | The length of the given string. |
| `idx` | `saidx_t` | The primary index. |

**LMX result type:** `saint_t`.

```c
DIVSUFSORT_API saint_t inverse_bw_transform ( const sauchar_t * T , sauchar_t * U , saidx_t * A , saidx_t n , saidx_t idx )
```

Inverse BW-transforms a given BWTed string.

Inverse Burrows-Wheeler transform.

**Result:** 0 if no error occurred, -1 or -2 otherwise.

**Call shape [`inverse_bw_transform`](../text.lm2#L9285):**

```lm2
text\search\libdivsufsort\inverse_bw_transform(input_T input_U input_A input_n input_idx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [utils.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-112)

Source: [utils.c:110](https://github.com/y-256/libdivsufsort/blob/5f60d6f026c30fb4ac296f696b3c8b0eb71bd428/lib/utils.c#L110) · [divsufsort.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L116) · [divsufsort.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L127)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_4f695560a8afe151"></a>
## `inverse_bw_transform64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `@const_sauchar_t` | [0..n-1] The input string. |
| `U` | `@sauchar_t` | [0..n-1] The output string. (can be T) |
| `A` | `@saidx64_t` | [0..n-1] The temporary array. (can be NULL) |
| `n` | `saidx64_t` | The length of the given string. |
| `idx` | `saidx64_t` | The primary index. |

**LMX result type:** `saint_t`.

```c
DIVSUFSORT_API saint_t inverse_bw_transform64 ( const sauchar_t * T , sauchar_t * U , saidx64_t * A , saidx64_t n , saidx64_t idx )
```

Inverse BW-transforms a given BWTed string.

**Result:** 0 if no error occurred, -1 or -2 otherwise.

**Call shape [`inverse_bw_transform64`](../text.lm2#L9227):**

```lm2
text\search\libdivsufsort\inverse_bw_transform64(input_T input_U input_A input_n input_idx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [utils.c:112 (inverse_bw_transform)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-112)

Source: [divsufsort64.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L116) · [divsufsort64.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L127)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_c8c7c525f1a33517"></a>
## `sa_search`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `@const_sauchar_t` | [0..Tsize-1] The input string. |
| `Tsize` | `saidx_t` | The length of the given string. |
| `P` | `@const_sauchar_t` | [0..Psize-1] The input pattern string. |
| `Psize` | `saidx_t` | The length of the given pattern string. |
| `SA` | `@const_saidx_t` | [0..SAsize-1] The input suffix array. |
| `SAsize` | `saidx_t` | The length of the given suffix array. |
| `left` | `@saidx_t` | Optional output receiving the left boundary of the matching suffix-array interval, or the insertion position when no suffix matches. † |

**LMX result type:** `saidx_t`.

```c
DIVSUFSORT_API saidx_t sa_search ( const sauchar_t * T , saidx_t Tsize , const sauchar_t * P , saidx_t Psize , const saidx_t * SA , saidx_t SAsize , saidx_t * left )
```

Search for the pattern P in the string T.

**Result:** The count of matches if no error occurred, -1 otherwise.

**Call shape [`sa_search`](../text.lm2#L9377):**

```lm2
text\search\libdivsufsort\sa_search(input_T input_Tsize input_P input_Psize input_SA input_SAsize input_left)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [utils.c:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-259)

Source: [utils.c:257](https://github.com/y-256/libdivsufsort/blob/5f60d6f026c30fb4ac296f696b3c8b0eb71bd428/lib/utils.c#L257) · [divsufsort.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L143) · [divsufsort.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L156)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_83779f30125c1d5e"></a>
## `sa_search64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `@const_sauchar_t` | [0..Tsize-1] The input string. |
| `Tsize` | `saidx64_t` | The length of the given string. |
| `P` | `@const_sauchar_t` | [0..Psize-1] The input pattern string. |
| `Psize` | `saidx64_t` | The length of the given pattern string. |
| `SA` | `@const_saidx64_t` | [0..SAsize-1] The input suffix array. |
| `SAsize` | `saidx64_t` | The length of the given suffix array. |
| `left` | `@saidx64_t` | Optional output receiving the left boundary of the matching suffix-array interval, or the insertion position when no suffix matches. † |

**LMX result type:** `saidx64_t`.

```c
DIVSUFSORT_API saidx64_t sa_search64 ( const sauchar_t * T , saidx64_t Tsize , const sauchar_t * P , saidx64_t Psize , const saidx64_t * SA , saidx64_t SAsize , saidx64_t * left )
```

Search for the pattern P in the string T.

**Result:** The count of matches if no error occurred, -1 otherwise.

**Call shape [`sa_search64`](../text.lm2#L9331):**

```lm2
text\search\libdivsufsort\sa_search64(input_T input_Tsize input_P input_Psize input_SA input_SAsize input_left)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [utils.c:259 (sa_search)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-259)

Source: [divsufsort64.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L143) · [divsufsort64.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L156)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_c2391992e9bd7f39"></a>
## `sa_simplesearch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `@const_sauchar_t` | [0..Tsize-1] The input string. |
| `Tsize` | `saidx_t` | The length of the given string. |
| `SA` | `@const_saidx_t` | [0..SAsize-1] The input suffix array. |
| `SAsize` | `saidx_t` | The length of the given suffix array. |
| `c` | `saint_t` | The input character. |
| `left` | `@saidx_t` | Optional output receiving the left boundary of the matching suffix-array interval, or the insertion position when no suffix matches. † |

**LMX result type:** `saidx_t`.

```c
DIVSUFSORT_API saidx_t sa_simplesearch ( const sauchar_t * T , saidx_t Tsize , const saidx_t * SA , saidx_t SAsize , saint_t c , saidx_t * left )
```

Search for the character c in the string T.

**Result:** The count of matches if no error occurred, -1 otherwise.

**Call shape [`sa_simplesearch`](../text.lm2#L9353):**

```lm2
text\search\libdivsufsort\sa_simplesearch(input_T input_Tsize input_SA input_SAsize input_c input_left)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [utils.c:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-329)

Source: [utils.c:327](https://github.com/y-256/libdivsufsort/blob/5f60d6f026c30fb4ac296f696b3c8b0eb71bd428/lib/utils.c#L327) · [divsufsort.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L161) · [divsufsort.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L173)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_f6362690546d82d9"></a>
## `sa_simplesearch64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `@const_sauchar_t` | [0..Tsize-1] The input string. |
| `Tsize` | `saidx64_t` | The length of the given string. |
| `SA` | `@const_saidx64_t` | [0..SAsize-1] The input suffix array. |
| `SAsize` | `saidx64_t` | The length of the given suffix array. |
| `c` | `saint_t` | The input character. |
| `left` | `@saidx64_t` | Optional output receiving the left boundary of the matching suffix-array interval, or the insertion position when no suffix matches. † |

**LMX result type:** `saidx64_t`.

```c
DIVSUFSORT_API saidx64_t sa_simplesearch64 ( const sauchar_t * T , saidx64_t Tsize , const saidx64_t * SA , saidx64_t SAsize , saint_t c , saidx64_t * left )
```

Search for the character c in the string T.

**Result:** The count of matches if no error occurred, -1 otherwise.

**Call shape [`sa_simplesearch64`](../text.lm2#L9307):**

```lm2
text\search\libdivsufsort\sa_simplesearch64(input_T input_Tsize input_SA input_SAsize input_c input_left)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [utils.c:329 (sa_simplesearch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-329)

Source: [divsufsort64.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L161) · [divsufsort64.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L173)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_7ac751ca212a143e"></a>
## `sufcheck`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `@const_sauchar_t` | [0..n-1] The input string. |
| `SA` | `@const_saidx_t` | [0..n-1] The input suffix array. |
| `n` | `saidx_t` | The length of the given string. |
| `verbose` | `saint_t` | The verbose mode. |

**LMX result type:** `saint_t`.

```c
DIVSUFSORT_API saint_t sufcheck ( const sauchar_t * T , const saidx_t * SA , saidx_t n , saint_t verbose )
```

Checks the correctness of a given suffix array.

Checks the suffix array SA of the string T.

**Result:** 0 if no error occurred.

**Call shape [`sufcheck`](../text.lm2#L9137):**

```lm2
text\search\libdivsufsort\sufcheck(input_T input_SA input_n input_verbose)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [utils.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-161)

Source: [utils.c:159](https://github.com/y-256/libdivsufsort/blob/5f60d6f026c30fb4ac296f696b3c8b0eb71bd428/lib/utils.c#L159) · [divsufsort.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L131) · [divsufsort.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L141)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)


<a id="method-capi_4307fdc3ed19ce63"></a>
## `sufcheck64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `T` | `@const_sauchar_t` | [0..n-1] The input string. |
| `SA` | `@const_saidx64_t` | [0..n-1] The input suffix array. |
| `n` | `saidx64_t` | The length of the given string. |
| `verbose` | `saint_t` | The verbose mode. |

**LMX result type:** `saint_t`.

```c
DIVSUFSORT_API saint_t sufcheck64 ( const sauchar_t * T , const saidx64_t * SA , saidx64_t n , saint_t verbose )
```

Checks the correctness of a given suffix array.

**Result:** 0 if no error occurred.

**Call shape [`sufcheck64`](../text.lm2#L9119):**

```lm2
text\search\libdivsufsort\sufcheck64(input_T input_SA input_n input_verbose)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [utils.c:161 (sufcheck)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdivsufsort%2Flib%2Futils.c&lang=en#line-161)

Source: [divsufsort64.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L131) · [divsufsort64.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L141)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Suffix array](https://en.wikipedia.org/wiki/Suffix_array) · [Repository: libdivsufsort](https://github.com/y-256/libdivsufsort)
