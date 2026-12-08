# numeric_extra:pffft — method reference

Pinned source version: `snapshot bffd965c3b07`. License: BSD-like NCAR/UCAR (3 conditions).

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_8e7e537cd920f1cf"></a>
## `pffastconv_apply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@PFFASTCONV_Setup` | Convolution setup containing the transformed filter, FFT plan, and internal work buffers. † |
| `input` | `const_float_ptr` | Input samples to filter; unprocessed tail samples must be retained for the next call. † |
| `inputLen` | `int` | Length or extent of the data referenced by `input`. † |
| `output` | `@float` | Destination for samples produced by the convolution. † |
| `applyFlush` | `int` | Process the remaining tail input even when it does not fill a normal processing block. † |

**LMX result type:** `int`.

```c
PFFASTCONV_EXPORT int pffastconv_apply ( PFFASTCONV_Setup * s , const float * input , int inputLen , float * output , int applyFlush )
```

Perform the fast convolution.

'input' and 'output' don't need to be aligned - unless any of
PFFASTCONV_DIRECT_INP or PFFASTCONV_DIRECT_OUT is set in 'flags'.

inputLen > output 'blockLen' (from pffastconv_new_setup()) is allowed.
in this case, multiple FFTs are called internally, to process the
input[].

'output' vector must have size >= (inputLen - filterLen + 1)

set bool option 'applyFlush' to process the full input[].
with this option, 'tail samples' of input are also processed.
This might be inefficient, because the FFT is called to produce
few(er) output samples, than possible.
This option is useful to process the last samples of an input (file)
or to reduce latency.

return value is the number of produced samples in output[].
the same amount of samples is processed from input[]. to continue
processing, the caller must save/move the remaining samples of
input[].

**Native result:** `int`.

**Call shape [`pffastconv_apply`](../math.lm2#L40765):**

```lm2
math\transform\pffft\pffastconv_apply(input_s input_input input_inputLen input_output input_applyFlush)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pffastconv.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=en#line-142)

Source: [pffastconv.h:149](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L149) · [pffastconv.h:174](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L174)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffastconv_apply](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L174)


<a id="method-capi_afff1c9f7173eae8"></a>
## `pffastconv_destroy_setup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@PFFASTCONV_Setup` | Convolution setup containing the transformed filter, FFT plan, and internal work buffers. † |

```c
PFFASTCONV_EXPORT void pffastconv_destroy_setup ( PFFASTCONV_Setup * )
```

**Native result:** `void`.

**Call shape [`pffastconv_destroy_setup`](../math.lm2#L41167):**

```lm2
math\transform\pffft\pffastconv_destroy_setup(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pffastconv.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=en#line-128)

Source: [pffastconv.h:147](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L147) · [pffastconv.c:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pffft/src/pffastconv.c#L128)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffastconv_destroy_setup](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L147)


<a id="method-capi_23848ec2258efce2"></a>
## `pffastconv_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@` | Allocation returned by the corresponding aligned allocator. † |

```c
PFFASTCONV_EXPORT void pffastconv_free ( void * )
```

**Native result:** `void`.

**Call shape [`pffastconv_free`](../math.lm2#L41148):**

```lm2
math\transform\pffft\pffastconv_free(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pffastconv.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=en#line-32)

Source: [pffastconv.h:177](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L177) · [pffastconv.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pffft/src/pffastconv.c#L32)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffastconv_free](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L177)


<a id="method-capi_096bbfdadcade5ba"></a>
## `pffastconv_malloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nb_bytes` | `size_t` | Requested aligned allocation size in bytes. † |

**LMX result type:** `@`.

```c
PFFASTCONV_EXPORT void * pffastconv_malloc ( size_t nb_bytes )
```

detect compiler flavour

**Native result:** `void *`.

**Call shape [`pffastconv_malloc`](../math.lm2#L41196):**

```lm2
math\transform\pffft\pffastconv_malloc(input_nb_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pffastconv.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=en#line-27)

Source: [pffastconv.c:18](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/src/pffastconv.c#L18) · [pffastconv.h:176](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L176)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffastconv_malloc](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L176)


<a id="method-capi_0a335932014b1ae5"></a>
## `pffastconv_new_setup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filterCoeffs` | `const_float_ptr` | Time-domain coefficients of the convolution filter, or correlation filter when that flag is set. † |
| `filterLen` | `int` | Number of filter coefficients. † |
| `blockLen` | `@int` | Requested processing block length on entry; receives the adjusted block length chosen for FFT convolution. † |
| `flags` | `int` | PFFASTCONV_* bitmask controlling data layout, direct buffers, filter symmetry, and correlation mode. † |

**LMX result type:** `@PFFASTCONV_Setup`.

```c
PFFASTCONV_EXPORT PFFASTCONV_Setup * pffastconv_new_setup ( const float * filterCoeffs , int filterLen , int * blockLen , int flags )
```

prepare for performing fast convolution(s) of 'filterLen' with input 'blockLen'. The output 'blockLen' might be bigger to allow the fast convolution.

'flags' are bitmask over the 'pffastconv_flags_t' enum.

PFFASTCONV_Setup structure can't be shared accross multiple filters
or concurrent threads.

**Native result:** `PFFASTCONV_Setup *`.

**Call shape [`pffastconv_new_setup`](../math.lm2#L40674):**

```lm2
math\transform\pffft\pffastconv_new_setup(input_filterCoeffs input_filterLen input_blockLen input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pffastconv.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=en#line-57)

Source: [pffastconv.h:136](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L136) · [pffastconv.h:145](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L145)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffastconv_new_setup](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L145)


<a id="method-capi_9c5dbab43042a659"></a>
## `pffastconv_simd_size`

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `int`.

```c
PFFASTCONV_EXPORT int pffastconv_simd_size ( )
```

return 4 or 1 wether support SSE/Altivec instructions was enabled when building pffft.c

**Native result:** `int`.

**Call form `pffastconv_simd_size`:** C99 f() does not establish the argument contract

**C implementation:** [pffastconv.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=en#line-37)

Source: [pffastconv.h:179](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L179) · [pffastconv.h:180](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L180)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffastconv_simd_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L180)


<a id="method-capi_625135b660c577ff"></a>
## `pffft_aligned_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@` | Allocation returned by the corresponding aligned allocator. † |

```c
PFFFT_EXPORT void pffft_aligned_free ( void * )
```

**Native result:** `void`.

**Call shape [`pffft_aligned_free`](../math.lm2#L41153):**

```lm2
math\transform\pffft\pffft_aligned_free(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pffft_common.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-48)

Source: [pffft.h:320](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L320) · [pffft_common.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pffft/src/pffft_common.c#L48)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_aligned_free](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L320)


<a id="method-capi_3c43fd9c8cec40c2"></a>
## `pffft_aligned_malloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nb_bytes` | `size_t` | Requested aligned allocation size in bytes. † |

**LMX result type:** `@`.

```c
PFFFT_EXPORT void * pffft_aligned_malloc ( size_t nb_bytes )
```

the float buffers must have the correct alignment (16-byte boundary on intel and powerpc). This function may be used to obtain such correctly aligned buffers.

**Native result:** `void *`.

**Call shape [`pffft_aligned_malloc`](../math.lm2#L41203):**

```lm2
math\transform\pffft\pffft_aligned_malloc(input_nb_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pffft_common.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-47)

Source: [pffft.h:314](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L314) · [pffft.h:319](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L319)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_aligned_malloc](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L319)


<a id="method-capi_bb07286e208ce8a1"></a>
## `pffft_destroy_setup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@PFFFT_Setup` | FFT plan returned by the corresponding new_setup function. † |

```c
PFFFT_EXPORT void pffft_destroy_setup ( PFFFT_Setup * )
```

**Native result:** `void`.

**Call shape [`pffft_destroy_setup`](../math.lm2#L41185):**

```lm2
math\transform\pffft\pffft_destroy_setup(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pffft_priv_impl.h:2200 (FUNC_DESTROY)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2200)

Source: [pffft.h:135](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L135)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_destroy_setup](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L135)


<a id="method-capi_188a6ab40bb54de2"></a>
## `pffft_is_power_of_two`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `int` | Transform length in samples, or the candidate length tested or rounded by the size helper. † |

**LMX result type:** `int`.

```c
PFFFT_EXPORT int pffft_is_power_of_two ( int N )
```

simple helper to determine if power of 2 - returns bool

**Native result:** `int`.

**Call shape [`pffft_is_power_of_two`](../math.lm2#L40638):**

```lm2
math\transform\pffft\pffft_is_power_of_two(input_N)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pffft_common.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-50)

Source: [pffft.h:299](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L299) · [pffft.h:300](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L300)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_is_power_of_two](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L300)


<a id="method-capi_a3e174b4f11c18dc"></a>
## `pffft_is_valid_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `int` | Transform length in samples, or the candidate length tested or rounded by the size helper. † |
| `cplx` | `pffft_transform_t` | PFFFT_REAL or PFFFT_COMPLEX transform mode. † |

**LMX result type:** `int`.

```c
PFFFT_EXPORT int pffft_is_valid_size ( int N , pffft_transform_t cplx )
```

simple helper to determine size N is valid - factorizable to pffft_min_fft_size() with factors 2, 3, 5 returns bool

**Native result:** `int`.

**Call shape [`pffft_is_valid_size`](../math.lm2#L40688):**

```lm2
math\transform\pffft\pffft_is_valid_size(input_N input_cplx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pffft_priv_impl.h:91 (FUNC_IS_VALID_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-91)

Source: [pffft.h:302](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L302) · [pffft.h:306](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L306)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_is_valid_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L306)


<a id="method-capi_9e60a93b1dd3493c"></a>
## `pffft_min_fft_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `transform` | `pffft_transform_t` | PFFFT_REAL or PFFFT_COMPLEX transform mode. † |

**LMX result type:** `int`.

```c
PFFFT_EXPORT int pffft_min_fft_size ( pffft_transform_t transform )
```

simple helper to get minimum possible fft size

**Native result:** `int`.

**Call shape [`pffft_min_fft_size`](../math.lm2#L41133):**

```lm2
math\transform\pffft\pffft_min_fft_size(input_transform)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pffft_priv_impl.h:78 (FUNC_MIN_FFT_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-78)

Source: [pffft.h:291](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L291) · [pffft.h:292](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L292)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_min_fft_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L292)


<a id="method-capi_f1cd2a169f04671b"></a>
## `pffft_nearest_transform_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `int` | Transform length in samples, or the candidate length tested or rounded by the size helper. † |
| `cplx` | `pffft_transform_t` | PFFFT_REAL or PFFFT_COMPLEX transform mode. † |
| `higher` | `int` | bool-flag to find nearest higher value; else lower. |

**LMX result type:** `int`.

```c
PFFFT_EXPORT int pffft_nearest_transform_size ( int N , pffft_transform_t cplx , int higher )
```

determine nearest valid transform size (by brute-force testing) - factorizable to pffft_min_fft_size() with factors 2, 3, 5.

**Native result:** `int`.

**Call shape [`pffft_nearest_transform_size`](../math.lm2#L40737):**

```lm2
math\transform\pffft\pffft_nearest_transform_size(input_N input_cplx input_higher)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pffft_priv_impl.h:100 (FUNC_NEAREST_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-100)

Source: [pffft.h:308](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L308) · [pffft.h:312](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L312)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_nearest_transform_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L312)


<a id="method-capi_c3302ee56493b5a8"></a>
## `pffft_new_setup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `int` | Transform length in samples, or the candidate length tested or rounded by the size helper. † |
| `transform` | `pffft_transform_t` | PFFFT_REAL or PFFFT_COMPLEX transform mode. † |

**LMX result type:** `@PFFFT_Setup`.

```c
PFFFT_EXPORT PFFFT_Setup * pffft_new_setup ( int N , pffft_transform_t transform )
```

prepare for performing transforms of size N -- the returned PFFFT_Setup structure is read-only so it can safely be shared by multiple concurrent threads.

**Native result:** `PFFFT_Setup *`.

**Call shape [`pffft_new_setup`](../math.lm2#L40721):**

```lm2
math\transform\pffft\pffft_new_setup(input_N input_transform)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pffft_priv_impl.h:2147 (FUNC_NEW_SETUP)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2147)

Source: [pffft.h:129](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L129) · [pffft.h:134](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L134)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_new_setup](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L134)


<a id="method-capi_59749e9a3e6b7a49"></a>
## `pffft_next_power_of_two`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `int` | Transform length in samples, or the candidate length tested or rounded by the size helper. † |

**LMX result type:** `int`.

```c
PFFFT_EXPORT int pffft_next_power_of_two ( int N )
```

simple helper to determine next power of 2 - without inexact/rounding floating point operations

**Native result:** `int`.

**Call shape [`pffft_next_power_of_two`](../math.lm2#L40644):**

```lm2
math\transform\pffft\pffft_next_power_of_two(input_N)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pffft_common.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-49)

Source: [pffft.h:294](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L294) · [pffft.h:297](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L297)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_next_power_of_two](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L297)


<a id="method-capi_ac88ada43f30995a"></a>
## `pffft_simd_arch`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
PFFFT_EXPORT const char * pffft_simd_arch ( void )
```

return string identifier of used architecture (SSE/NEON/Altivec/..)

**Native result:** `const char *`.

**Call shape [`pffft_simd_arch`](../math.lm2#L41093):**

```lm2
math\transform\pffft\pffft_simd_arch()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [pffft_priv_impl.h:116 (FUNC_SIMD_ARCH)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-116)

Source: [pffft.h:285](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L285) · [pffft.h:286](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L286)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_simd_arch](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L286)


<a id="method-capi_e894367463387d6e"></a>
## `pffft_simd_size`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
PFFFT_EXPORT int pffft_simd_size ( void )
```

return 4 or 1 wether support SSE/NEON/Altivec instructions was enabled when building pffft.c

**Native result:** `int`.

**Call shape [`pffft_simd_size`](../math.lm2#L41102):**

```lm2
math\transform\pffft\pffft_simd_size()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [pffft_priv_impl.h:76 (FUNC_SIMD_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-76)

Source: [pffft.h:282](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L282) · [pffft.h:283](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L283)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_simd_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L283)


<a id="method-capi_33ae0ce19380a7d3"></a>
## `pffft_transform`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `@const_PFFFT_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `input` | `const_float_ptr` | Input data consumed by the operation. † |
| `output` | `@float` | Destination for forward spectral coefficients or backward time-domain samples. † |
| `work` | `@float` | Optional aligned scratch array of N real elements, or 2*N elements for a complex transform; null uses stack workspace. † |
| `direction` | `pffft_direction_t` | PFFFT_FORWARD or PFFFT_BACKWARD Fourier-transform direction. † |

```c
PFFFT_EXPORT void pffft_transform ( const PFFFT_Setup * setup , const float * input , float * output , float * work , pffft_direction_t direction )
```

Perform a Fourier transform , The z-domain data is stored in the most efficient order for transforming it back, or using it for convolution. If you need to have its content sorted in the "usual" way, that is as an array of interleaved complex numbers, either use pffft_transform_ordered , or call pffft_zreorder after the forward fft, and before the backward fft.

Transforms are not scaled: PFFFT_BACKWARD(PFFFT_FORWARD(x)) = N*x.
Typically you will want to scale the backward transform by 1/N.

The 'work' pointer should point to an area of N (2*N for complex
fft) floats, properly aligned. If 'work' is NULL, then stack will
be used instead (this is probably the best strategy for small
FFTs, say for N < 16384). Threads usually have a small stack, that
there's no sufficient amount of memory, usually leading to a crash!
Use the heap with pffft_aligned_malloc() in this case.

For a real forward transform (PFFFT_REAL | PFFFT_FORWARD) with real
input with input(=transformation) length N, the output array is
'mostly' complex:
index k in 1 .. N/2 -1  corresponds to frequency k * Samplerate / N
index k == 0 is a special case:
the real() part contains the result for the DC frequency 0,
the imag() part contains the result for the Nyquist frequency Samplerate/2
both 0-frequency and half frequency components, which are real,
are assembled in the first entry as  F(0)+i*F(N/2).
With the output size N/2 complex values (=N real/imag values), it is
obvious, that the result for negative frequencies are not output,
cause of symmetry.

input and output may alias.

**Native result:** `void`.

**Call shape [`pffft_transform`](../math.lm2#L41072):**

```lm2
math\transform\pffft\pffft_transform(input_setup input_input input_output input_work input_direction)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pffft_priv_impl.h:3026 (FUNC_TRANSFORM_UNORDRD)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-3026)

Source: [pffft.h:136](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L136) · [pffft.h:169](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L169)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_transform](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L169)


<a id="method-capi_b49ad375cea68ddd"></a>
## `pffft_transform_ordered`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `@const_PFFFT_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `input` | `const_float_ptr` | Input data consumed by the operation. † |
| `output` | `@float` | Destination for forward spectral coefficients or backward time-domain samples. † |
| `work` | `@float` | Optional aligned scratch array of N real elements, or 2*N elements for a complex transform; null uses stack workspace. † |
| `direction` | `pffft_direction_t` | PFFFT_FORWARD or PFFFT_BACKWARD Fourier-transform direction. † |

```c
PFFFT_EXPORT void pffft_transform_ordered ( const PFFFT_Setup * setup , const float * input , float * output , float * work , pffft_direction_t direction )
```

Similar to pffft_transform, but makes sure that the output is ordered as expected (interleaved complex numbers). This is similar to calling pffft_transform and then pffft_zreorder.

input and output may alias.

**Native result:** `void`.

**Call shape [`pffft_transform_ordered`](../math.lm2#L41083):**

```lm2
math\transform\pffft\pffft_transform_ordered(input_setup input_input input_output input_work input_direction)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pffft_priv_impl.h:3030 (FUNC_TRANSFORM_ORDERED)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-3030)

Source: [pffft.h:171](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L171) · [pffft.h:178](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L178)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_transform_ordered](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L178)


<a id="method-capi_7a606ef8e29c59c0"></a>
## `pffft_zconvert_zp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `@const_PFFFT_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `in` | `const_float_ptr` | Real-transform filter spectrum in internal order to convert to the special zero-phase representation. † |
| `out` | `@float` | Storage for the result produced by the operation. † |
| `scaling` | `float` | Additional filter gain applied on top of the built-in inverse-transform normalization. † |

**LMX result type:** `int`.

```c
PFFFT_EXPORT int pffft_zconvert_zp ( const PFFFT_Setup * setup , const float * in , float * out , float scaling )
```

Convert an unordered PFFFT_REAL forward-transform result (as produced by pffft_transform(.., PFFFT_FORWARD)) into "zero-phase" form: imaginary vector lanes are zeroed, real lanes are multiplied by 'scaling' and normalized by 1/N. Useful for linear-phase FIR filters whose impulse response is centered at t = 0 with the left-hand taps wrapped around to the end of the transform block: their spectrum has no imaginary components. 'in' may alias 'out'.

With scaling == 1 the pipeline transform(x, FORWARD) ->
pffft_zconvolve_zp() -> transform(.., BACKWARD) yields the
circular convolution of x with the filter at unit gain.
'scaling' specifies an additional gain on top of that.

Layout caveat: the unordered REAL layout packs the two real-valued
boundary coefficients F(0) and F(N/2) into the first lanes of the
first two vectors, where F(N/2) occupies an otherwise-imaginary
lane. pffft_zconvert_zp() keeps that lane (scaled), so the output
is NOT a plain spectrum: multiply it only with pffft_zconvolve_zp(),
never with pffft_zconvolve_scale() or pffft_zconvolve(), which
would cross-multiply the DC and Nyquist lanes.

Returns 0 on success, nonzero if setup was not created for
PFFFT_REAL.

**Native result:** `int`.

**Call shape [`pffft_zconvert_zp`](../math.lm2#L41034):**

```lm2
math\transform\pffft\pffft_zconvert_zp(input_setup input_in input_out input_scaling)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pffft_priv_impl.h:2774 (FUNC_ZCONVERT_ZP)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2774)

Source: [pffft.h:236](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L236) · [pffft.h:261](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L261)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_zconvert_zp](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L261)


<a id="method-capi_db5b7a515f1cb600"></a>
## `pffft_zconvolve`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `@const_PFFFT_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `dft_a` | `const_float_ptr` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_b` | `const_float_ptr` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_ab` | `@float` | Destination spectrum replaced by the frequency-domain product. † |

```c
PFFFT_EXPORT void pffft_zconvolve ( const PFFFT_Setup * setup , const float * dft_a , const float * dft_b , float * dft_ab )
```

Perform a multiplication of the frequency components of dft_a and dft_b and put result in dft_ab, without accumulation and without scaling. The arrays should have been obtained with pffft_transform(.., PFFFT_FORWARD) and should *not* have been reordered with pffft_zreorder (otherwise just perform the operation yourself as the dft coefs are stored as interleaved complex numbers).

the operation performed is: dft_ab = dft_a * dft_b

The dft_a, dft_b and dft_ab pointers may alias.

**Native result:** `void`.

**Call shape [`pffft_zconvolve`](../math.lm2#L40943):**

```lm2
math\transform\pffft\pffft_zconvolve(input_setup input_dft_a input_dft_b input_dft_ab)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pffft_priv_impl.h:2723 (FUNC_ZCONVOLVE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2723)

Source: [pffft.h:222](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L222) · [pffft.h:234](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L234)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_zconvolve](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L234)


<a id="method-capi_b4aee48f806e89dc"></a>
## `pffft_zconvolve_accumulate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `@const_PFFFT_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `dft_a` | `const_float_ptr` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_b` | `const_float_ptr` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_ab` | `@float` | Spectrum updated by adding dft_a*dft_b*scaling. † |
| `scaling` | `float` | Gain multiplying the spectral product. † |

```c
PFFFT_EXPORT void pffft_zconvolve_accumulate ( const PFFFT_Setup * setup , const float * dft_a , const float * dft_b , float * dft_ab , float scaling )
```

Perform a multiplication of the frequency components of dft_a and dft_b and accumulate them into dft_ab. The arrays should have been obtained with pffft_transform(.., PFFFT_FORWARD) and should not* have been reordered with pffft_zreorder (otherwise just perform the operation yourself as the dft coefs are stored as interleaved complex numbers).

the operation performed is: dft_ab += (dft_a * fdt_b)*scaling

The dft_a, dft_b and dft_ab pointers may alias.

**Native result:** `void`.

**Call shape [`pffft_zconvolve_accumulate`](../math.lm2#L40983):**

```lm2
math\transform\pffft\pffft_zconvolve_accumulate(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pffft_priv_impl.h:2619 (FUNC_ZCONVOLVE_ACCUMULATE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2619)

Source: [pffft.h:194](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L194) · [pffft.h:206](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L206)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_zconvolve_accumulate](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L206)


<a id="method-capi_0e75a16e23f8f315"></a>
## `pffft_zconvolve_no_accu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `@const_PFFFT_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `dft_a` | `const_float_ptr` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_b` | `const_float_ptr` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_ab` | `@float` | Destination spectrum replaced by the frequency-domain product. † |
| `scaling` | `float` | Gain multiplying the spectral product. † |

**LMX result type:** `void_PFFFT_DEPRECATED`.

```c
PFFFT_EXPORT void PFFFT_DEPRECATED pffft_zconvolve_no_accu ( const PFFFT_Setup * setup , const float * dft_a , const float * dft_b , float * dft_ab , float scaling )
```

deprecated synonym for pffft_zconvolve_scale()

deprecated synonym for pffft_zconvolve_scale() -- kept for ABI compatibility

**Native result:** `void PFFFT_DEPRECATED`.

**Call shape [`pffft_zconvolve_no_accu`](../math.lm2#L41014):**

```lm2
math\transform\pffft\pffft_zconvolve_no_accu(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pffft.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft.c&lang=en#line-140)

Source: [pffft.c:139](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/src/pffft.c#L139) · [pffft.h:277](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L277) · [pffft.h:280](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L280)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_zconvolve_no_accu](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L280)


<a id="method-capi_9a3fe418ccbf59b2"></a>
## `pffft_zconvolve_scale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `@const_PFFFT_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `dft_a` | `const_float_ptr` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_b` | `const_float_ptr` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_ab` | `@float` | Destination spectrum replaced by the frequency-domain product. † |
| `scaling` | `float` | Gain multiplying the spectral product. † |

```c
PFFFT_EXPORT void pffft_zconvolve_scale ( const PFFFT_Setup * setup , const float * dft_a , const float * dft_b , float * dft_ab , float scaling )
```

Perform a multiplication of the frequency components of dft_a and dft_b and put result in dft_ab. The arrays should have been obtained with pffft_transform(.., PFFFT_FORWARD) and should not* have been reordered with pffft_zreorder (otherwise just perform the operation yourself as the dft coefs are stored as interleaved complex numbers).

the operation performed is: dft_ab = (dft_a * fdt_b)*scaling

The dft_a, dft_b and dft_ab pointers may alias.

**Native result:** `void`.

**Call shape [`pffft_zconvolve_scale`](../math.lm2#L40996):**

```lm2
math\transform\pffft\pffft_zconvolve_scale(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pffft_priv_impl.h:2671 (FUNC_ZCONVOLVE_SCALE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2671)

Source: [pffft.h:208](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L208) · [pffft.h:220](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L220)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_zconvolve_scale](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L220)


<a id="method-capi_dad96c7b27d27536"></a>
## `pffft_zconvolve_zp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `@const_PFFFT_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `dft_x` | `const_float_ptr` | Unordered PFFFT_REAL forward spectrum of the input signal. † |
| `dft_hzp` | `const_float_ptr` | Special zero-phase filter spectrum produced by zconvert_zp, including its DC/Nyquist handling. † |
| `dft_ab` | `@float` | Destination spectrum replaced by the frequency-domain product. † |

**LMX result type:** `int`.

```c
PFFFT_EXPORT int pffft_zconvolve_zp ( const PFFFT_Setup * setup , const float * dft_x , const float * dft_hzp , float * dft_ab )
```

Frequency-domain multiply of an unordered PFFFT_REAL forward spectrum dft_x with a zero-phase filter spectrum dft_hzp produced by pffft_zconvert_zp(): dft_ab = dft_x * dft_hzp. No accumulation. With a filter converted using scaling == 1, the pipeline transform(x, FORWARD) -> zconvolve_zp() -> transform(.., BACKWARD) yields the circular convolution at unit gain. All pointers may alias.

Returns 0 on success, nonzero if setup was not created for
PFFFT_REAL.

**Native result:** `int`.

**Call shape [`pffft_zconvolve_zp`](../math.lm2#L40962):**

```lm2
math\transform\pffft\pffft_zconvolve_zp(input_setup input_dft_x input_dft_hzp input_dft_ab)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pffft_priv_impl.h:2812 (FUNC_ZCONVOLVE_ZP)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2812)

Source: [pffft.h:263](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L263) · [pffft.h:275](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L275)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_zconvolve_zp](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L275)


<a id="method-capi_83cd2482efaad04e"></a>
## `pffft_zreorder`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `@const_PFFFT_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `input` | `const_float_ptr` | Spectral array to convert between PFFFT internal and canonical interleaved ordering. † |
| `output` | `@float` | Destination spectral array in the order selected by direction. † |
| `direction` | `pffft_direction_t` | FORWARD converts internal order to canonical order; BACKWARD performs the reverse reorder. † |

```c
PFFFT_EXPORT void pffft_zreorder ( const PFFFT_Setup * setup , const float * input , float * output , pffft_direction_t direction )
```

call pffft_zreorder(.., PFFFT_FORWARD) after pffft_transform(..., PFFFT_FORWARD) if you want to have the frequency components in the correct "canonical" order, as interleaved complex numbers.

(for real transforms, both 0-frequency and half frequency
components, which are real, are assembled in the first entry as
F(0)+i*F(n/2+1). Note that the original fftpack did place
F(n/2+1) at the end of the arrays).

input and output should not alias.

**Native result:** `void`.

**Call shape [`pffft_zreorder`](../math.lm2#L41051):**

```lm2
math\transform\pffft\pffft_zreorder(input_setup input_input input_output input_direction)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pffft_priv_impl.h:2243 (FUNC_ZREORDER)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2243)

Source: [pffft.h:180](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L180) · [pffft.h:192](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L192)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_zreorder](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L192)


<a id="method-capi_00bd0b300b25ffa7"></a>
## `pffftd_aligned_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@` | Allocation returned by the corresponding aligned allocator. † |

```c
PFFFT_EXPORT void pffftd_aligned_free ( void * )
```

**Native result:** `void`.

**Call shape [`pffftd_aligned_free`](../math.lm2#L41158):**

```lm2
math\transform\pffft\pffftd_aligned_free(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pffft_common.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-53)

Source: [pffft_double.h:314](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L314) · [pffft_common.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pffft/src/pffft_common.c#L53)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_aligned_free](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L314)


<a id="method-capi_ba4a1fea26e1dd13"></a>
## `pffftd_aligned_malloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nb_bytes` | `size_t` | Requested aligned allocation size in bytes. † |

**LMX result type:** `@`.

```c
PFFFT_EXPORT void * pffftd_aligned_malloc ( size_t nb_bytes )
```

the double buffers must have the correct alignment (32-byte boundary on intel and powerpc). This function may be used to obtain such correctly aligned buffers.

**Native result:** `void *`.

**Call shape [`pffftd_aligned_malloc`](../math.lm2#L41210):**

```lm2
math\transform\pffft\pffftd_aligned_malloc(input_nb_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pffft_common.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-52)

Source: [pffft_double.h:307](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L307) · [pffft_double.h:312](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L312)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_aligned_malloc](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L312)


<a id="method-capi_111168c5ab8ee2d3"></a>
## `pffftd_destroy_setup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@PFFFTD_Setup` | FFT plan returned by the corresponding new_setup function. † |

```c
PFFFT_EXPORT void pffftd_destroy_setup ( PFFFTD_Setup * )
```

**Native result:** `void`.

**Call shape [`pffftd_destroy_setup`](../math.lm2#L41176):**

```lm2
math\transform\pffft\pffftd_destroy_setup(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pffft_priv_impl.h:2200 (FUNC_DESTROY)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2200)

Source: [pffft_double.h:140](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L140)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_destroy_setup](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L140)


<a id="method-capi_a99734d03a6e4910"></a>
## `pffftd_is_power_of_two`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `int` | Transform length in samples, or the candidate length tested or rounded by the size helper. † |

**LMX result type:** `int`.

```c
PFFFT_EXPORT int pffftd_is_power_of_two ( int N )
```

simple helper to determine if power of 2 - returns bool

**Native result:** `int`.

**Call shape [`pffftd_is_power_of_two`](../math.lm2#L40650):**

```lm2
math\transform\pffft\pffftd_is_power_of_two(input_N)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pffft_common.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-55)

Source: [pffft_double.h:303](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L303) · [pffft_double.h:304](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L304)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_is_power_of_two](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L304)


<a id="method-capi_4829caf128e34c20"></a>
## `pffftd_is_valid_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `int` | Transform length in samples, or the candidate length tested or rounded by the size helper. † |
| `cplx` | `pffft_transform_t` | PFFFT_REAL or PFFFT_COMPLEX transform mode. † |

**LMX result type:** `int`.

```c
PFFFT_EXPORT int pffftd_is_valid_size ( int N , pffft_transform_t cplx )
```

simple helper to determine size N is valid - factorizable to pffft_min_fft_size() with factors 2, 3, 5

**Native result:** `int`.

**Call shape [`pffftd_is_valid_size`](../math.lm2#L40695):**

```lm2
math\transform\pffft\pffftd_is_valid_size(input_N input_cplx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pffft_priv_impl.h:91 (FUNC_IS_VALID_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-91)

Source: [pffft_double.h:283](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L283) · [pffft_double.h:286](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L286)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_is_valid_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L286)


<a id="method-capi_cf0de83186bac8aa"></a>
## `pffftd_min_fft_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `transform` | `pffft_transform_t` | PFFFT_REAL or PFFFT_COMPLEX transform mode. † |

**LMX result type:** `int`.

```c
PFFFT_EXPORT int pffftd_min_fft_size ( pffft_transform_t transform )
```

simple helper to get minimum possible fft size

**Native result:** `int`.

**Call shape [`pffftd_min_fft_size`](../math.lm2#L41139):**

```lm2
math\transform\pffft\pffftd_min_fft_size(input_transform)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pffft_priv_impl.h:78 (FUNC_MIN_FFT_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-78)

Source: [pffft_double.h:280](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L280) · [pffft_double.h:281](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L281)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_min_fft_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L281)


<a id="method-capi_584b5da861efd983"></a>
## `pffftd_nearest_transform_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `int` | Transform length in samples, or the candidate length tested or rounded by the size helper. † |
| `cplx` | `pffft_transform_t` | PFFFT_REAL or PFFFT_COMPLEX transform mode. † |
| `higher` | `int` | bool-flag to find nearest higher value; else lower. |

**LMX result type:** `int`.

```c
PFFFT_EXPORT int pffftd_nearest_transform_size ( int N , pffft_transform_t cplx , int higher )
```

determine nearest valid transform size (by brute-force testing) - factorizable to pffft_min_fft_size() with factors 2, 3, 5.

**Native result:** `int`.

**Call shape [`pffftd_nearest_transform_size`](../math.lm2#L40746):**

```lm2
math\transform\pffft\pffftd_nearest_transform_size(input_N input_cplx input_higher)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pffft_priv_impl.h:100 (FUNC_NEAREST_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-100)

Source: [pffft_double.h:288](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L288) · [pffft_double.h:292](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L292)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_nearest_transform_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L292)


<a id="method-capi_ea58aafe997c0eef"></a>
## `pffftd_new_setup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `int` | Transform length in samples, or the candidate length tested or rounded by the size helper. † |
| `transform` | `pffft_transform_t` | PFFFT_REAL or PFFFT_COMPLEX transform mode. † |

**LMX result type:** `@PFFFTD_Setup`.

```c
PFFFT_EXPORT PFFFTD_Setup * pffftd_new_setup ( int N , pffft_transform_t transform )
```

prepare for performing transforms of size N -- the returned PFFFTD_Setup structure is read-only so it can safely be shared by multiple concurrent threads.

**Native result:** `PFFFTD_Setup *`.

**Call shape [`pffftd_new_setup`](../math.lm2#L40708):**

```lm2
math\transform\pffft\pffftd_new_setup(input_N input_transform)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pffft_priv_impl.h:2147 (FUNC_NEW_SETUP)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2147)

Source: [pffft_double.h:134](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L134) · [pffft_double.h:139](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L139)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_new_setup](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L139)


<a id="method-capi_7485ae620a95019d"></a>
## `pffftd_next_power_of_two`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `int` | Transform length in samples, or the candidate length tested or rounded by the size helper. † |

**LMX result type:** `int`.

```c
PFFFT_EXPORT int pffftd_next_power_of_two ( int N )
```

simple helper to determine next power of 2 - without inexact/rounding floating point operations

**Native result:** `int`.

**Call shape [`pffftd_next_power_of_two`](../math.lm2#L40656):**

```lm2
math\transform\pffft\pffftd_next_power_of_two(input_N)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pffft_common.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-54)

Source: [pffft_double.h:297](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L297) · [pffft_double.h:300](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L300)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_next_power_of_two](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L300)


<a id="method-capi_781b5fb639d7cc5f"></a>
## `pffftd_simd_arch`

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `const_char_ptr`.

```c
PFFFT_EXPORT const char * pffftd_simd_arch ( )
```

return string identifier of used architecture (AVX/..)

**Native result:** `const char *`.

**Call form `pffftd_simd_arch`:** C99 f() does not establish the argument contract

**Implementation in header:** [pffft_priv_impl.h:116 (FUNC_SIMD_ARCH)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-116)

Source: [pffft_double.h:277](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L277) · [pffft_double.h:278](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L278)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_simd_arch](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L278)


<a id="method-capi_08308df63450de47"></a>
## `pffftd_simd_size`

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `int`.

```c
PFFFT_EXPORT int pffftd_simd_size ( )
```

return 4 or 1 wether support AVX instructions was enabled when building pffft-double.c

**Native result:** `int`.

**Call form `pffftd_simd_size`:** C99 f() does not establish the argument contract

**Implementation in header:** [pffft_priv_impl.h:76 (FUNC_SIMD_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-76)

Source: [pffft_double.h:274](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L274) · [pffft_double.h:275](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L275)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_simd_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L275)


<a id="method-capi_5362253430a56a22"></a>
## `pffftd_transform`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `@const_PFFFTD_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `input` | `const_double_ptr` | Input data consumed by the operation. † |
| `output` | `@double` | Destination for forward spectral coefficients or backward time-domain samples. † |
| `work` | `@double` | Optional aligned scratch array of N real elements, or 2*N elements for a complex transform; null uses stack workspace. † |
| `direction` | `pffft_direction_t` | PFFFT_FORWARD or PFFFT_BACKWARD Fourier-transform direction. † |

```c
PFFFT_EXPORT void pffftd_transform ( const PFFFTD_Setup * setup , const double * input , double * output , double * work , pffft_direction_t direction )
```

Perform a Fourier transform , The z-domain data is stored in the most efficient order for transforming it back, or using it for convolution. If you need to have its content sorted in the "usual" way, that is as an array of interleaved complex numbers, either use pffft_transform_ordered , or call pffft_zreorder after the forward fft, and before the backward fft.

Transforms are not scaled: PFFFT_BACKWARD(PFFFT_FORWARD(x)) = N*x.
Typically you will want to scale the backward transform by 1/N.

The 'work' pointer should point to an area of N (2*N for complex
fft) doubles, properly aligned. If 'work' is NULL, then stack will
be used instead (this is probably the best strategy for small
FFTs, say for N < 16384). Threads usually have a small stack, that
there's no sufficient amount of memory, usually leading to a crash!
Use the heap with pffft_aligned_malloc() in this case.

input and output may alias.

**Native result:** `void`.

**Call shape [`pffftd_transform`](../math.lm2#L40913):**

```lm2
math\transform\pffft\pffftd_transform(input_setup input_input input_output input_work input_direction)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pffft_priv_impl.h:3026 (FUNC_TRANSFORM_UNORDRD)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-3026)

Source: [pffft_double.h:141](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L141) · [pffft_double.h:161](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L161)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_transform](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L161)


<a id="method-capi_a8d6ae5f8030bab3"></a>
## `pffftd_transform_ordered`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `@const_PFFFTD_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `input` | `const_double_ptr` | Input data consumed by the operation. † |
| `output` | `@double` | Destination for forward spectral coefficients or backward time-domain samples. † |
| `work` | `@double` | Optional aligned scratch array of N real elements, or 2*N elements for a complex transform; null uses stack workspace. † |
| `direction` | `pffft_direction_t` | PFFFT_FORWARD or PFFFT_BACKWARD Fourier-transform direction. † |

```c
PFFFT_EXPORT void pffftd_transform_ordered ( const PFFFTD_Setup * setup , const double * input , double * output , double * work , pffft_direction_t direction )
```

Similar to pffft_transform, but makes sure that the output is ordered as expected (interleaved complex numbers). This is similar to calling pffft_transform and then pffft_zreorder.

input and output may alias.

**Native result:** `void`.

**Call shape [`pffftd_transform_ordered`](../math.lm2#L40924):**

```lm2
math\transform\pffft\pffftd_transform_ordered(input_setup input_input input_output input_work input_direction)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pffft_priv_impl.h:3030 (FUNC_TRANSFORM_ORDERED)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-3030)

Source: [pffft_double.h:163](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L163) · [pffft_double.h:170](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L170)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_transform_ordered](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L170)


<a id="method-capi_cfd896b40ad5fd76"></a>
## `pffftd_zconvert_zp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `@const_PFFFTD_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `in` | `const_double_ptr` | Real-transform filter spectrum in internal order to convert to the special zero-phase representation. † |
| `out` | `@double` | Storage for the result produced by the operation. † |
| `scaling` | `double` | Additional filter gain applied on top of the built-in inverse-transform normalization. † |

**LMX result type:** `int`.

```c
PFFFT_EXPORT int pffftd_zconvert_zp ( const PFFFTD_Setup * setup , const double * in , double * out , double scaling )
```

Convert an unordered PFFFT_REAL forward-transform result (as produced by pffftd_transform(.., PFFFT_FORWARD)) into "zero-phase" form: imaginary vector lanes are zeroed, real lanes are multiplied by 'scaling' and normalized by 1/N. Useful for linear-phase FIR filters whose impulse response is centered at t = 0 with the left-hand taps wrapped around to the end of the transform block: their spectrum has no imaginary components. 'in' may alias 'out'.

With scaling == 1 the pipeline pffftd_transform(x, FORWARD) ->
pffftd_zconvolve_zp() -> pffftd_transform(.., BACKWARD) yields
the circular convolution of x with the filter at unit gain.
'scaling' specifies an additional gain on top of that.

Layout caveat: the unordered REAL layout packs the two real-valued
boundary coefficients F(0) and F(N/2) into the first lanes of the
first two vectors, where F(N/2) occupies an otherwise-imaginary
lane. pffftd_zconvert_zp() keeps that lane (scaled), so the output
is NOT a plain spectrum: multiply it only with pffftd_zconvolve_zp(),
never with pffftd_zconvolve_scale() or pffftd_zconvolve(), which
would cross-multiply the DC and Nyquist lanes.

Returns 0 on success, nonzero if setup was not created for
PFFFT_REAL.

**Native result:** `int`.

**Call shape [`pffftd_zconvert_zp`](../math.lm2#L40875):**

```lm2
math\transform\pffft\pffftd_zconvert_zp(input_setup input_in input_out input_scaling)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pffft_priv_impl.h:2774 (FUNC_ZCONVERT_ZP)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2774)

Source: [pffft_double.h:228](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L228) · [pffft_double.h:253](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L253)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_zconvert_zp](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L253)


<a id="method-capi_5da5784b4b91239c"></a>
## `pffftd_zconvolve`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `@const_PFFFTD_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `dft_a` | `const_double_ptr` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_b` | `const_double_ptr` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_ab` | `@double` | Destination spectrum replaced by the frequency-domain product. † |

```c
PFFFT_EXPORT void pffftd_zconvolve ( const PFFFTD_Setup * setup , const double * dft_a , const double * dft_b , double * dft_ab )
```

Perform a multiplication of the frequency components of dft_a and dft_b and put result in dft_ab, without accumulation and without scaling. The arrays should have been obtained with pffft_transform(.., PFFFT_FORWARD) and should *not* have been reordered with pffft_zreorder (otherwise just perform the operation yourself as the dft coefs are stored as interleaved complex numbers).

the operation performed is: dft_ab = dft_a * dft_b

The dft_a, dft_b and dft_ab pointers may alias.

**Native result:** `void`.

**Call shape [`pffftd_zconvolve`](../math.lm2#L40784):**

```lm2
math\transform\pffft\pffftd_zconvolve(input_setup input_dft_a input_dft_b input_dft_ab)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pffft_priv_impl.h:2723 (FUNC_ZCONVOLVE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2723)

Source: [pffft_double.h:214](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L214) · [pffft_double.h:226](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L226)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_zconvolve](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L226)


<a id="method-capi_d6952572548f3dd4"></a>
## `pffftd_zconvolve_accumulate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `@const_PFFFTD_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `dft_a` | `const_double_ptr` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_b` | `const_double_ptr` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_ab` | `@double` | Spectrum updated by adding dft_a*dft_b*scaling. † |
| `scaling` | `double` | Gain multiplying the spectral product. † |

```c
PFFFT_EXPORT void pffftd_zconvolve_accumulate ( const PFFFTD_Setup * setup , const double * dft_a , const double * dft_b , double * dft_ab , double scaling )
```

Perform a multiplication of the frequency components of dft_a and dft_b and accumulate them into dft_ab. The arrays should have been obtained with pffft_transform(.., PFFFT_FORWARD) and should not* have been reordered with pffft_zreorder (otherwise just perform the operation yourself as the dft coefs are stored as interleaved complex numbers).

the operation performed is: dft_ab += (dft_a * fdt_b)*scaling

The dft_a, dft_b and dft_ab pointers may alias.

**Native result:** `void`.

**Call shape [`pffftd_zconvolve_accumulate`](../math.lm2#L40824):**

```lm2
math\transform\pffft\pffftd_zconvolve_accumulate(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pffft_priv_impl.h:2619 (FUNC_ZCONVOLVE_ACCUMULATE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2619)

Source: [pffft_double.h:186](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L186) · [pffft_double.h:198](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L198)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_zconvolve_accumulate](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L198)


<a id="method-capi_cf0edb3ec8e6e267"></a>
## `pffftd_zconvolve_no_accu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `@const_PFFFTD_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `dft_a` | `const_double_ptr` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_b` | `const_double_ptr` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_ab` | `@double` | Destination spectrum replaced by the frequency-domain product. † |
| `scaling` | `double` | Gain multiplying the spectral product. † |

**LMX result type:** `void_PFFFT_DEPRECATED`.

```c
PFFFT_EXPORT void PFFFT_DEPRECATED pffftd_zconvolve_no_accu ( const PFFFTD_Setup * setup , const double * dft_a , const double * dft_b , double * dft_ab , double scaling )
```

deprecated synonym for pffftd_zconvolve_scale()

deprecated synonym for pffftd_zconvolve_scale() -- kept for ABI compatibility

**Native result:** `void PFFFT_DEPRECATED`.

**Call shape [`pffftd_zconvolve_no_accu`](../math.lm2#L40855):**

```lm2
math\transform\pffft\pffftd_zconvolve_no_accu(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pffft_double.c:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_double.c&lang=en#line-151)

Source: [pffft_double.c:150](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/src/pffft_double.c#L150) · [pffft_double.h:269](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L269) · [pffft_double.h:272](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L272)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_zconvolve_no_accu](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L272)


<a id="method-capi_abc7542406b96db3"></a>
## `pffftd_zconvolve_scale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `@const_PFFFTD_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `dft_a` | `const_double_ptr` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_b` | `const_double_ptr` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_ab` | `@double` | Destination spectrum replaced by the frequency-domain product. † |
| `scaling` | `double` | Gain multiplying the spectral product. † |

```c
PFFFT_EXPORT void pffftd_zconvolve_scale ( const PFFFTD_Setup * setup , const double * dft_a , const double * dft_b , double * dft_ab , double scaling )
```

Perform a multiplication of the frequency components of dft_a and dft_b and put result in dft_ab. The arrays should have been obtained with pffft_transform(.., PFFFT_FORWARD) and should not* have been reordered with pffft_zreorder (otherwise just perform the operation yourself as the dft coefs are stored as interleaved complex numbers).

the operation performed is: dft_ab = (dft_a * fdt_b)*scaling

The dft_a, dft_b and dft_ab pointers may alias.

**Native result:** `void`.

**Call shape [`pffftd_zconvolve_scale`](../math.lm2#L40837):**

```lm2
math\transform\pffft\pffftd_zconvolve_scale(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pffft_priv_impl.h:2671 (FUNC_ZCONVOLVE_SCALE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2671)

Source: [pffft_double.h:200](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L200) · [pffft_double.h:212](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L212)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_zconvolve_scale](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L212)


<a id="method-capi_a1632329012c18dc"></a>
## `pffftd_zconvolve_zp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `@const_PFFFTD_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `dft_x` | `const_double_ptr` | Unordered PFFFT_REAL forward spectrum of the input signal. † |
| `dft_hzp` | `const_double_ptr` | Special zero-phase filter spectrum produced by zconvert_zp, including its DC/Nyquist handling. † |
| `dft_ab` | `@double` | Destination spectrum replaced by the frequency-domain product. † |

**LMX result type:** `int`.

```c
PFFFT_EXPORT int pffftd_zconvolve_zp ( const PFFFTD_Setup * setup , const double * dft_x , const double * dft_hzp , double * dft_ab )
```

Frequency-domain multiply of an unordered PFFFT_REAL forward spectrum dft_x with a zero-phase filter spectrum dft_hzp produced by pffftd_zconvert_zp(): dft_ab = dft_x * dft_hzp. No accumulation. With a filter converted using scaling == 1, the pipeline pffftd_transform(x, FORWARD) -> zconvolve_zp() -> pffftd_transform(.., BACKWARD) yields the circular convolution at unit gain. All pointers may alias.

Returns 0 on success, nonzero if setup was not created for
PFFFT_REAL.

**Native result:** `int`.

**Call shape [`pffftd_zconvolve_zp`](../math.lm2#L40803):**

```lm2
math\transform\pffft\pffftd_zconvolve_zp(input_setup input_dft_x input_dft_hzp input_dft_ab)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pffft_priv_impl.h:2812 (FUNC_ZCONVOLVE_ZP)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2812)

Source: [pffft_double.h:255](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L255) · [pffft_double.h:267](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L267)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_zconvolve_zp](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L267)


<a id="method-capi_6d8f51fef65e0cd6"></a>
## `pffftd_zreorder`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `@const_PFFFTD_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `input` | `const_double_ptr` | Spectral array to convert between PFFFT internal and canonical interleaved ordering. † |
| `output` | `@double` | Destination spectral array in the order selected by direction. † |
| `direction` | `pffft_direction_t` | FORWARD converts internal order to canonical order; BACKWARD performs the reverse reorder. † |

```c
PFFFT_EXPORT void pffftd_zreorder ( const PFFFTD_Setup * setup , const double * input , double * output , pffft_direction_t direction )
```

call pffft_zreorder(.., PFFFT_FORWARD) after pffft_transform(..., PFFFT_FORWARD) if you want to have the frequency components in the correct "canonical" order, as interleaved complex numbers.

(for real transforms, both 0-frequency and half frequency
components, which are real, are assembled in the first entry as
F(0)+i*F(n/2+1). Note that the original fftpack did place
F(n/2+1) at the end of the arrays).

input and output should not alias.

**Native result:** `void`.

**Call shape [`pffftd_zreorder`](../math.lm2#L40892):**

```lm2
math\transform\pffft\pffftd_zreorder(input_setup input_input input_output input_direction)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pffft_priv_impl.h:2243 (FUNC_ZREORDER)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2243)

Source: [pffft_double.h:172](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L172) · [pffft_double.h:184](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L184)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_zreorder](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L184)
