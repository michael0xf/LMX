# numeric_extra:pffft — method reference

Pinned source version: `snapshot bffd965c3b07`. License: BSD-like NCAR/UCAR (3 conditions).

<a id="example"></a>
## LMX example · `pffft_next_power_of_two`

Pad 17 samples with zeros up to the next power of two.

```lm2
PaddingToPowerOfTwo:
    return: int
    run:
        int:
            samples := 17
            length := math.transform\pffft\pffft_next_power_of_two(samples)
        return: length - samples
```

The next length is 32, so append 15 zeros.

[`pffft_next_power_of_two`](#method-capi_59749e9a3e6b7a49)

## Practical examples

- [A constant signal and inverse FFT](#scenario-more_science_real_fft_roundtrip)

## Function examples

[`pffft_is_power_of_two`](#worked-capi_188a6ab40bb54de2) · [`pffft_min_fft_size`](#worked-capi_9e60a93b1dd3493c) · [`pffftd_next_power_of_two`](#worked-capi_7485ae620a95019d)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_8e7e537cd920f1cf"></a>
## `pffastconv_apply`

Perform the fast convolution.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@PFFASTCONV_Setup` | Convolution setup containing the transformed filter, FFT plan, and internal work buffers. † |
| `input` | `const: @float` | Input samples to filter; unprocessed tail samples must be retained for the next call. † |
| `inputLen` | `int` | Length or extent of the data referenced by `input`. † |
| `output` | `@float` | Destination for samples produced by the convolution. † |
| `applyFlush` | `int` | Process the remaining tail input even when it does not fill a normal processing block. † |

**LMX result type:** `int`.

```c
PFFASTCONV_EXPORT int pffastconv_apply ( PFFASTCONV_Setup * s , const float * input , int inputLen , float * output , int applyFlush )
```

**Native result:** `int`.

**Call shape [`pffastconv_apply`](../math.lm2#L40503):**

```lm2
math.transform\pffft\pffastconv_apply(input_s input_input input_inputLen input_output input_applyFlush)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [pffastconv.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=en#line-142)

Source: [pffastconv.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=en#line-149) · [LMX adapter: math.lm2:40488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40488) · [pffastconv.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=en#line-174) · [LMX adapter: math.lm2:40488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40488)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffastconv.h:174 (pffft: pffastconv_apply)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=en#line-174) · [LMX adapter: math.lm2:40488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40488)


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

**Call shape [`pffastconv_destroy_setup`](../math.lm2#L40928):**

```lm2
math.transform\pffft\pffastconv_destroy_setup(input_arg1)
```

**C implementation:** [pffastconv.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=en#line-128)

Source: [pffastconv.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=en#line-147) · [LMX adapter: math.lm2:40923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40923) · [pffastconv.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=en#line-128)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffastconv.h:147 (pffft: pffastconv_destroy_setup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=en#line-147) · [LMX adapter: math.lm2:40923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40923)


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

**Call shape [`pffastconv_free`](../math.lm2#L40908):**

```lm2
math.transform\pffft\pffastconv_free(input_arg1)
```

**C implementation:** [pffastconv.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=en#line-32)

Source: [pffastconv.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=en#line-177) · [LMX adapter: math.lm2:40904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40904) · [pffastconv.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=en#line-32)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffastconv.h:177 (pffft: pffastconv_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=en#line-177) · [LMX adapter: math.lm2:40904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40904)


<a id="method-capi_096bbfdadcade5ba"></a>
## `pffastconv_malloc`

detect compiler flavour

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nb_bytes` | `size_t` | Requested aligned allocation size in bytes. † |

**LMX result type:** `@`.

```c
PFFASTCONV_EXPORT void * pffastconv_malloc ( size_t nb_bytes )
```

**Native result:** `void *`.

**Call shape [`pffastconv_malloc`](../math.lm2#L40957):**

```lm2
math.transform\pffft\pffastconv_malloc(input_nb_bytes)
```

**C implementation:** [pffastconv.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=en#line-27)

Source: [pffastconv.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=en#line-18) · [pffastconv.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=en#line-176) · [LMX adapter: math.lm2:40951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40951)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffastconv.h:176 (pffft: pffastconv_malloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=en#line-176) · [LMX adapter: math.lm2:40951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40951)


<a id="method-capi_0a335932014b1ae5"></a>
## `pffastconv_new_setup`

prepare for performing fast convolution(s) of 'filterLen' with input 'blockLen'. The output 'blockLen' might be bigger to allow the fast convolution.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filterCoeffs` | `const: @float` | Time-domain coefficients of the convolution filter, or correlation filter when that flag is set. † |
| `filterLen` | `int` | Number of filter coefficients. † |
| `blockLen` | `@int` | Requested processing block length on entry; receives the adjusted block length chosen for FFT convolution. † |
| `flags` | `int` | PFFASTCONV_* bitmask controlling data layout, direct buffers, filter symmetry, and correlation mode. † |

**LMX result type:** `@PFFASTCONV_Setup`.

```c
PFFASTCONV_EXPORT PFFASTCONV_Setup * pffastconv_new_setup ( const float * filterCoeffs , int filterLen , int * blockLen , int flags )
```

**Native result:** `PFFASTCONV_Setup *`.

**Call shape [`pffastconv_new_setup`](../math.lm2#L40411):**

```lm2
math.transform\pffft\pffastconv_new_setup(input_filterCoeffs input_filterLen input_blockLen input_flags)
```

<details>
<summary>Details from the library documentation</summary>

'flags' are bitmask over the 'pffastconv_flags_t' enum.

PFFASTCONV_Setup structure can't be shared accross multiple filters
or concurrent threads.

</details>

**C implementation:** [pffastconv.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=en#line-57)

Source: [pffastconv.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=en#line-136) · [LMX adapter: math.lm2:40395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40395) · [pffastconv.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=en#line-145) · [LMX adapter: math.lm2:40395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40395)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffastconv.h:145 (pffft: pffastconv_new_setup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=en#line-145) · [LMX adapter: math.lm2:40395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40395)


<a id="method-capi_9c5dbab43042a659"></a>
## `pffastconv_simd_size`

return 4 or 1 wether support SSE/Altivec instructions was enabled when building pffft.c

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `int`.

```c
PFFASTCONV_EXPORT int pffastconv_simd_size ( )
```

**Native result:** `int`.

**Call form `pffastconv_simd_size`:** C99 f() does not establish the argument contract

**C implementation:** [pffastconv.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=en#line-37)

Source: [pffastconv.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=en#line-179) · [LMX description: numeric_extra_pffft.lmx:49](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=en#line-49) · [pffastconv.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=en#line-180) · [LMX description: numeric_extra_pffft.lmx:49](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=en#line-49)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffastconv.h:180 (pffft: pffastconv_simd_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=en#line-180) · [LMX description: numeric_extra_pffft.lmx:49](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=en#line-49)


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

**Call shape [`pffft_aligned_free`](../math.lm2#L40913):**

```lm2
math.transform\pffft\pffft_aligned_free(input_arg1)
```

**C implementation:** [pffft_common.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-48)

Source: [pffft.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-320) · [LMX adapter: math.lm2:40904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40904) · [pffft_common.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-48)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:320 (pffft: pffft_aligned_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-320) · [LMX adapter: math.lm2:40904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40904)


<a id="method-capi_3c43fd9c8cec40c2"></a>
## `pffft_aligned_malloc`

the float buffers must have the correct alignment (16-byte boundary on intel and powerpc). This function may be used to obtain such correctly aligned buffers.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nb_bytes` | `size_t` | Requested aligned allocation size in bytes. † |

**LMX result type:** `@`.

```c
PFFFT_EXPORT void * pffft_aligned_malloc ( size_t nb_bytes )
```

**Native result:** `void *`.

**Call shape [`pffft_aligned_malloc`](../math.lm2#L40964):**

```lm2
math.transform\pffft\pffft_aligned_malloc(input_nb_bytes)
```

**C implementation:** [pffft_common.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-47)

Source: [pffft.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-314) · [LMX adapter: math.lm2:40951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40951) · [pffft.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-319) · [LMX adapter: math.lm2:40951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40951)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:319 (pffft: pffft_aligned_malloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-319) · [LMX adapter: math.lm2:40951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40951)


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

**Call shape [`pffft_destroy_setup`](../math.lm2#L40946):**

```lm2
math.transform\pffft\pffft_destroy_setup(input_arg1)
```

**Implementation in header:** [pffft_priv_impl.h:2200 (FUNC_DESTROY)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2200) · [LMX adapter: math.lm2:40942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40942)

Source: [pffft.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-135) · [LMX adapter: math.lm2:40942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40942)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:135 (pffft: pffft_destroy_setup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-135) · [LMX adapter: math.lm2:40942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40942)


<a id="method-capi_188a6ab40bb54de2"></a>
## `pffft_is_power_of_two`

simple helper to determine if power of 2 - returns bool

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `int` | Transform length in samples, or the candidate length tested or rounded by the size helper. † |

**LMX result type:** `int`.

```c
PFFFT_EXPORT int pffft_is_power_of_two ( int N )
```

**Native result:** `int`.

**Call shape [`pffft_is_power_of_two`](../math.lm2#L40372):**

```lm2
math.transform\pffft\pffft_is_power_of_two(input_N)
```

<a id="worked-capi_188a6ab40bb54de2"></a>
**LMX example · `pffft_is_power_of_two`**

Check whether a block length of 768 is a power of two.

```lm2
BlockLength:
    return: int
    run:
        int: samples := 768
        return: math.transform\pffft\pffft_is_power_of_two(samples)
```

The result is 0. The length falls between 512 and 1,024.

**C implementation:** [pffft_common.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-50)

Source: [pffft.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-299) · [LMX adapter: math.lm2:40366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40366) · [pffft.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-300) · [LMX adapter: math.lm2:40366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40366)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:300 (pffft: pffft_is_power_of_two)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-300) · [LMX adapter: math.lm2:40366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40366)


<a id="method-capi_a3e174b4f11c18dc"></a>
## `pffft_is_valid_size`

simple helper to determine size N is valid - factorizable to pffft_min_fft_size() with factors 2, 3, 5 returns bool

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `int` | Transform length in samples, or the candidate length tested or rounded by the size helper. † |
| `cplx` | `pffft_transform_t` | PFFFT_REAL or PFFFT_COMPLEX transform mode. † |

**LMX result type:** `int`.

```c
PFFFT_EXPORT int pffft_is_valid_size ( int N , pffft_transform_t cplx )
```

**Native result:** `int`.

**Call shape [`pffft_is_valid_size`](../math.lm2#L40425):**

```lm2
math.transform\pffft\pffft_is_valid_size(input_N input_cplx)
```

**Implementation in header:** [pffft_priv_impl.h:91 (FUNC_IS_VALID_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-91) · [LMX adapter: math.lm2:40416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40416)

Source: [pffft.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-302) · [LMX adapter: math.lm2:40416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40416) · [pffft.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-306) · [LMX adapter: math.lm2:40416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40416)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:306 (pffft: pffft_is_valid_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-306) · [LMX adapter: math.lm2:40416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40416)


<a id="method-capi_9e60a93b1dd3493c"></a>
## `pffft_min_fft_size`

simple helper to get minimum possible fft size

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `transform` | `pffft_transform_t` | PFFFT_REAL or PFFFT_COMPLEX transform mode. † |

**LMX result type:** `int`.

```c
PFFFT_EXPORT int pffft_min_fft_size ( pffft_transform_t transform )
```

**Native result:** `int`.

**Call shape [`pffft_min_fft_size`](../math.lm2#L40893):**

```lm2
math.transform\pffft\pffft_min_fft_size(input_transform)
```

<a id="worked-capi_9e60a93b1dd3493c"></a>
**LMX example · `pffft_min_fft_size`**

Compare the result of `pffft_min_fft_size` with a threshold of 16, including the boundary.

```lm2
int:
    measured := math.transform\pffft\pffft_min_fft_size(transform)
    atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**Implementation in header:** [pffft_priv_impl.h:78 (FUNC_MIN_FFT_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-78) · [LMX adapter: math.lm2:40887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40887)

Source: [pffft.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-291) · [LMX adapter: math.lm2:40887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40887) · [pffft.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-292) · [LMX adapter: math.lm2:40887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40887)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:292 (pffft: pffft_min_fft_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-292) · [LMX adapter: math.lm2:40887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40887)


<a id="method-capi_f1cd2a169f04671b"></a>
## `pffft_nearest_transform_size`

determine nearest valid transform size (by brute-force testing) - factorizable to pffft_min_fft_size() with factors 2, 3, 5.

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

**Native result:** `int`.

**Call shape [`pffft_nearest_transform_size`](../math.lm2#L40474):**

```lm2
math.transform\pffft\pffft_nearest_transform_size(input_N input_cplx input_higher)
```

**Implementation in header:** [pffft_priv_impl.h:100 (FUNC_NEAREST_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-100) · [LMX adapter: math.lm2:40463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40463)

Source: [pffft.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-308) · [LMX adapter: math.lm2:40463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40463) · [pffft.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-312) · [LMX adapter: math.lm2:40463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40463)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:312 (pffft: pffft_nearest_transform_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-312) · [LMX adapter: math.lm2:40463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40463)


<a id="method-capi_c3302ee56493b5a8"></a>
## `pffft_new_setup`

prepare for performing transforms of size N -- the returned PFFFT_Setup structure is read-only so it can safely be shared by multiple concurrent threads.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `int` | Transform length in samples, or the candidate length tested or rounded by the size helper. † |
| `transform` | `pffft_transform_t` | PFFFT_REAL or PFFFT_COMPLEX transform mode. † |

**LMX result type:** `@PFFFT_Setup`.

```c
PFFFT_EXPORT PFFFT_Setup * pffft_new_setup ( int N , pffft_transform_t transform )
```

**Native result:** `PFFFT_Setup *`.

**Call shape [`pffft_new_setup`](../math.lm2#L40458):**

```lm2
math.transform\pffft\pffft_new_setup(input_N input_transform)
```

**Implementation in header:** [pffft_priv_impl.h:2147 (FUNC_NEW_SETUP)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2147) · [LMX adapter: math.lm2:40449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40449)

Source: [pffft.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-129) · [LMX adapter: math.lm2:40449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40449) · [pffft.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-134) · [LMX adapter: math.lm2:40449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40449)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:134 (pffft: pffft_new_setup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-134) · [LMX adapter: math.lm2:40449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40449)


<a id="method-capi_59749e9a3e6b7a49"></a>
## `pffft_next_power_of_two`

simple helper to determine next power of 2 - without inexact/rounding floating point operations

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `int` | Transform length in samples, or the candidate length tested or rounded by the size helper. † |

**LMX result type:** `int`.

```c
PFFFT_EXPORT int pffft_next_power_of_two ( int N )
```

**Native result:** `int`.

**Call shape [`pffft_next_power_of_two`](../math.lm2#L40378):**

```lm2
math.transform\pffft\pffft_next_power_of_two(input_N)
```

**C implementation:** [pffft_common.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-49)

Source: [pffft.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-294) · [LMX adapter: math.lm2:40366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40366) · [pffft.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-297) · [LMX adapter: math.lm2:40366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40366)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:297 (pffft: pffft_next_power_of_two)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-297) · [LMX adapter: math.lm2:40366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40366)


<a id="method-capi_ac88ada43f30995a"></a>
## `pffft_simd_arch`

return string identifier of used architecture (SSE/NEON/Altivec/..)

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
PFFFT_EXPORT const char * pffft_simd_arch ( void )
```

**Native result:** `const char *`.

**Call shape [`pffft_simd_arch`](../math.lm2#L40849):**

```lm2
math.transform\pffft\pffft_simd_arch()
```

**Implementation in header:** [pffft_priv_impl.h:116 (FUNC_SIMD_ARCH)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-116) · [LMX adapter: math.lm2:40843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40843)

Source: [pffft.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-285) · [LMX adapter: math.lm2:40843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40843) · [pffft.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-286) · [LMX adapter: math.lm2:40843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40843)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:286 (pffft: pffft_simd_arch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-286) · [LMX adapter: math.lm2:40843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40843)


<a id="method-capi_e894367463387d6e"></a>
## `pffft_simd_size`

return 4 or 1 wether support SSE/NEON/Altivec instructions was enabled when building pffft.c

### Arguments

No arguments.

**LMX result type:** `int`.

```c
PFFFT_EXPORT int pffft_simd_size ( void )
```

**Native result:** `int`.

**Call shape [`pffft_simd_size`](../math.lm2#L40858):**

```lm2
math.transform\pffft\pffft_simd_size()
```

**Implementation in header:** [pffft_priv_impl.h:76 (FUNC_SIMD_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-76) · [LMX adapter: math.lm2:40852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40852)

Source: [pffft.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-282) · [LMX adapter: math.lm2:40852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40852) · [pffft.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-283) · [LMX adapter: math.lm2:40852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40852)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:283 (pffft: pffft_simd_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-283) · [LMX adapter: math.lm2:40852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40852)


<a id="method-capi_33ae0ce19380a7d3"></a>
## `pffft_transform`

Perform a Fourier transform , The z-domain data is stored in the most efficient order for transforming it back, or using it for convolution. If you need to have its content sorted in the "usual" way, that is as an array of interleaved complex numbers, either use pffft_transform_ordered , or call pffft_zreorder after the forward fft, and before the backward fft.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `const: @PFFFT_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `input` | `const: @float` | Input data consumed by the operation. † |
| `output` | `@float` | Destination for forward spectral coefficients or backward time-domain samples. † |
| `work` | `@float` | Optional aligned scratch array of N real elements, or 2*N elements for a complex transform; null uses stack workspace. † |
| `direction` | `pffft_direction_t` | PFFFT_FORWARD or PFFFT_BACKWARD Fourier-transform direction. † |

```c
PFFFT_EXPORT void pffft_transform ( const PFFFT_Setup * setup , const float * input , float * output , float * work , pffft_direction_t direction )
```

**Native result:** `void`.

**Call shape [`pffft_transform`](../math.lm2#L40826):**

```lm2
math.transform\pffft\pffft_transform(input_setup input_input input_output input_work input_direction)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**Implementation in header:** [pffft_priv_impl.h:3026 (FUNC_TRANSFORM_UNORDRD)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-3026) · [LMX adapter: math.lm2:40809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40809)

Source: [pffft.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-136) · [LMX adapter: math.lm2:40809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40809) · [pffft.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-169) · [LMX adapter: math.lm2:40809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40809)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:169 (pffft: pffft_transform)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-169) · [LMX adapter: math.lm2:40809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40809)


<a id="method-capi_b49ad375cea68ddd"></a>
## `pffft_transform_ordered`

Similar to pffft_transform, but makes sure that the output is ordered as expected (interleaved complex numbers). This is similar to calling pffft_transform and then pffft_zreorder.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `const: @PFFFT_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `input` | `const: @float` | Input data consumed by the operation. † |
| `output` | `@float` | Destination for forward spectral coefficients or backward time-domain samples. † |
| `work` | `@float` | Optional aligned scratch array of N real elements, or 2*N elements for a complex transform; null uses stack workspace. † |
| `direction` | `pffft_direction_t` | PFFFT_FORWARD or PFFFT_BACKWARD Fourier-transform direction. † |

```c
PFFFT_EXPORT void pffft_transform_ordered ( const PFFFT_Setup * setup , const float * input , float * output , float * work , pffft_direction_t direction )
```

**Native result:** `void`.

**Call shape [`pffft_transform_ordered`](../math.lm2#L40839):**

```lm2
math.transform\pffft\pffft_transform_ordered(input_setup input_input input_output input_work input_direction)
```

<details>
<summary>Details from the library documentation</summary>

input and output may alias.

</details>

**Implementation in header:** [pffft_priv_impl.h:3030 (FUNC_TRANSFORM_ORDERED)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-3030) · [LMX adapter: math.lm2:40809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40809)

Source: [pffft.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-171) · [LMX adapter: math.lm2:40809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40809) · [pffft.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-178) · [LMX adapter: math.lm2:40809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40809)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:178 (pffft: pffft_transform_ordered)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-178) · [LMX adapter: math.lm2:40809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40809)

<a id="scenario-more_science_real_fft_roundtrip"></a>
**A constant signal and inverse FFT**

Transform 32 real samples, all equal to 1. In PFFFT’s ordered spectrum, the first element stores DC and the second stores the Nyquist component.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/numeric_extra_pffft.lm2"

RealFftRoundtrip:
    return: int
    run:
        @math.transform\pffft\PFFFT_Setup: plan := math.transform\pffft_new_setup(32 PffftNative\realTransform())
        @float:
            input := math.transform\pffft_aligned_malloc(32 * sizeof(float))
            spectrum := math.transform\pffft_aligned_malloc(32 * sizeof(float))
            output := math.transform\pffft_aligned_malloc(32 * sizeof(float))
        Standard\assert(plan != 0 && input != 0 && spectrum != 0 && output != 0)
        int: i := 0
        while: i < 32
            input[i] := 1
            i := i + 1
        math.transform\pffft_transform_ordered(plan input spectrum 0 PffftNative\forward())
        Standard\assert(math.fabsf(spectrum[0] - 32) < 1e-5)
        i := 1
        while: i < 32
            Standard\assert(math.fabsf(spectrum[i]) < 1e-5)
            i := i + 1
        math.transform\pffft_transform_ordered(plan spectrum output 0 PffftNative\backward())
        i := 0
        while: i < 32
            Standard\assert(math.fabsf(output[i] / 32 - 1) < 1e-5)
            i := i + 1
        math.transform\pffft_aligned_free(output)
        math.transform\pffft_aligned_free(spectrum)
        math.transform\pffft_aligned_free(input)
        math.transform\pffft_destroy_setup(plan)
        Standard\puts("DC = 32; inverse / 32 restores 32 unit samples")
        return: 0
```

DC equals 32 and every other coefficient is zero. Divide the inverse transform by 32 to recover the original ones within 10⁻⁵.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_real_fft_roundtrip.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_real_fft_roundtrip.lm3&lang=en&ref=main#line-1)


<a id="method-capi_7a606ef8e29c59c0"></a>
## `pffft_zconvert_zp`

Convert an unordered PFFFT_REAL forward-transform result (as produced by pffft_transform(.., PFFFT_FORWARD)) into "zero-phase" form: imaginary vector lanes are zeroed, real lanes are multiplied by 'scaling' and normalized by 1/N. Useful for linear-phase FIR filters whose impulse response is centered at t = 0 with the left-hand taps wrapped around to the end of the transform block: their spectrum has no imaginary components. 'in' may alias 'out'.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `const: @PFFFT_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `in` | `const: @float` | Real-transform filter spectrum in internal order to convert to the special zero-phase representation. † |
| `out` | `@float` | Storage for the result produced by the operation. † |
| `scaling` | `float` | Additional filter gain applied on top of the built-in inverse-transform normalization. † |

**LMX result type:** `int`.

```c
PFFFT_EXPORT int pffft_zconvert_zp ( const PFFFT_Setup * setup , const float * in , float * out , float scaling )
```

**Native result:** `int`.

**Call shape [`pffft_zconvert_zp`](../math.lm2#L40785):**

```lm2
math.transform\pffft\pffft_zconvert_zp(input_setup input_in input_out input_scaling)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**Implementation in header:** [pffft_priv_impl.h:2774 (FUNC_ZCONVERT_ZP)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2774) · [LMX adapter: math.lm2:40768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40768)

Source: [pffft.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-236) · [LMX adapter: math.lm2:40768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40768) · [pffft.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-261) · [LMX adapter: math.lm2:40768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40768)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:261 (pffft: pffft_zconvert_zp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-261) · [LMX adapter: math.lm2:40768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40768)


<a id="method-capi_db5b7a515f1cb600"></a>
## `pffft_zconvolve`

Perform a multiplication of the frequency components of dft_a and dft_b and put result in dft_ab, without accumulation and without scaling. The arrays should have been obtained with pffft_transform(.., PFFFT_FORWARD) and should *not* have been reordered with pffft_zreorder (otherwise just perform the operation yourself as the dft coefs are stored as interleaved complex numbers).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `const: @PFFFT_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `dft_a` | `const: @float` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_b` | `const: @float` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_ab` | `@float` | Destination spectrum replaced by the frequency-domain product. † |

```c
PFFFT_EXPORT void pffft_zconvolve ( const PFFFT_Setup * setup , const float * dft_a , const float * dft_b , float * dft_ab )
```

**Native result:** `void`.

**Call shape [`pffft_zconvolve`](../math.lm2#L40690):**

```lm2
math.transform\pffft\pffft_zconvolve(input_setup input_dft_a input_dft_b input_dft_ab)
```

<details>
<summary>Details from the library documentation</summary>

the operation performed is: dft_ab = dft_a * dft_b

The dft_a, dft_b and dft_ab pointers may alias.

</details>

**Implementation in header:** [pffft_priv_impl.h:2723 (FUNC_ZCONVOLVE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2723) · [LMX adapter: math.lm2:40676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40676)

Source: [pffft.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-222) · [LMX adapter: math.lm2:40676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40676) · [pffft.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-234) · [LMX adapter: math.lm2:40676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40676)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:234 (pffft: pffft_zconvolve)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-234) · [LMX adapter: math.lm2:40676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40676)


<a id="method-capi_b4aee48f806e89dc"></a>
## `pffft_zconvolve_accumulate`

Perform a multiplication of the frequency components of dft_a and dft_b and accumulate them into dft_ab. The arrays should have been obtained with pffft_transform(.., PFFFT_FORWARD) and should not* have been reordered with pffft_zreorder (otherwise just perform the operation yourself as the dft coefs are stored as interleaved complex numbers).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `const: @PFFFT_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `dft_a` | `const: @float` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_b` | `const: @float` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_ab` | `@float` | Spectrum updated by adding dft_a*dft_b*scaling. † |
| `scaling` | `float` | Gain multiplying the spectral product. † |

```c
PFFFT_EXPORT void pffft_zconvolve_accumulate ( const PFFFT_Setup * setup , const float * dft_a , const float * dft_b , float * dft_ab , float scaling )
```

**Native result:** `void`.

**Call shape [`pffft_zconvolve_accumulate`](../math.lm2#L40731):**

```lm2
math.transform\pffft\pffft_zconvolve_accumulate(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
```

<details>
<summary>Details from the library documentation</summary>

the operation performed is: dft_ab += (dft_a * fdt_b)*scaling

The dft_a, dft_b and dft_ab pointers may alias.

</details>

**Implementation in header:** [pffft_priv_impl.h:2619 (FUNC_ZCONVOLVE_ACCUMULATE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2619) · [LMX adapter: math.lm2:40715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40715)

Source: [pffft.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-194) · [LMX adapter: math.lm2:40715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40715) · [pffft.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-206) · [LMX adapter: math.lm2:40715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40715)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:206 (pffft: pffft_zconvolve_accumulate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-206) · [LMX adapter: math.lm2:40715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40715)


<a id="method-capi_0e75a16e23f8f315"></a>
## `pffft_zconvolve_no_accu`

deprecated synonym for pffft_zconvolve_scale()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `const: @PFFFT_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `dft_a` | `const: @float` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_b` | `const: @float` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_ab` | `@float` | Destination spectrum replaced by the frequency-domain product. † |
| `scaling` | `float` | Gain multiplying the spectral product. † |

**LMX result type:** `void_PFFFT_DEPRECATED`.

```c
PFFFT_EXPORT void PFFFT_DEPRECATED pffft_zconvolve_no_accu ( const PFFFT_Setup * setup , const float * dft_a , const float * dft_b , float * dft_ab , float scaling )
```

**Native result:** `void PFFFT_DEPRECATED`.

**Call shape [`pffft_zconvolve_no_accu`](../math.lm2#L40763):**

```lm2
math.transform\pffft\pffft_zconvolve_no_accu(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
```

<details>
<summary>Details from the library documentation</summary>

deprecated synonym for pffft_zconvolve_scale() -- kept for ABI compatibility

</details>

**C implementation:** [pffft.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft.c&lang=en#line-140)

Source: [pffft.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft.c&lang=en#line-139) · [pffft.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-277) · [LMX adapter: math.lm2:40749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40749) · [pffft.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-280) · [LMX adapter: math.lm2:40749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40749)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:280 (pffft: pffft_zconvolve_no_accu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-280) · [LMX adapter: math.lm2:40749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40749)


<a id="method-capi_9a3fe418ccbf59b2"></a>
## `pffft_zconvolve_scale`

Perform a multiplication of the frequency components of dft_a and dft_b and put result in dft_ab. The arrays should have been obtained with pffft_transform(.., PFFFT_FORWARD) and should not* have been reordered with pffft_zreorder (otherwise just perform the operation yourself as the dft coefs are stored as interleaved complex numbers).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `const: @PFFFT_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `dft_a` | `const: @float` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_b` | `const: @float` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_ab` | `@float` | Destination spectrum replaced by the frequency-domain product. † |
| `scaling` | `float` | Gain multiplying the spectral product. † |

```c
PFFFT_EXPORT void pffft_zconvolve_scale ( const PFFFT_Setup * setup , const float * dft_a , const float * dft_b , float * dft_ab , float scaling )
```

**Native result:** `void`.

**Call shape [`pffft_zconvolve_scale`](../math.lm2#L40745):**

```lm2
math.transform\pffft\pffft_zconvolve_scale(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
```

<details>
<summary>Details from the library documentation</summary>

the operation performed is: dft_ab = (dft_a * fdt_b)*scaling

The dft_a, dft_b and dft_ab pointers may alias.

</details>

**Implementation in header:** [pffft_priv_impl.h:2671 (FUNC_ZCONVOLVE_SCALE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2671) · [LMX adapter: math.lm2:40715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40715)

Source: [pffft.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-208) · [LMX adapter: math.lm2:40715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40715) · [pffft.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-220) · [LMX adapter: math.lm2:40715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40715)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:220 (pffft: pffft_zconvolve_scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-220) · [LMX adapter: math.lm2:40715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40715)


<a id="method-capi_dad96c7b27d27536"></a>
## `pffft_zconvolve_zp`

Frequency-domain multiply of an unordered PFFFT_REAL forward spectrum dft_x with a zero-phase filter spectrum dft_hzp produced by pffft_zconvert_zp(): dft_ab = dft_x * dft_hzp. No accumulation. With a filter converted using scaling == 1, the pipeline transform(x, FORWARD) -> zconvolve_zp() -> transform(.., BACKWARD) yields the circular convolution at unit gain. All pointers may alias.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `const: @PFFFT_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `dft_x` | `const: @float` | Unordered PFFFT_REAL forward spectrum of the input signal. † |
| `dft_hzp` | `const: @float` | Special zero-phase filter spectrum produced by zconvert_zp, including its DC/Nyquist handling. † |
| `dft_ab` | `@float` | Destination spectrum replaced by the frequency-domain product. † |

**LMX result type:** `int`.

```c
PFFFT_EXPORT int pffft_zconvolve_zp ( const PFFFT_Setup * setup , const float * dft_x , const float * dft_hzp , float * dft_ab )
```

**Native result:** `int`.

**Call shape [`pffft_zconvolve_zp`](../math.lm2#L40710):**

```lm2
math.transform\pffft\pffft_zconvolve_zp(input_setup input_dft_x input_dft_hzp input_dft_ab)
```

<details>
<summary>Details from the library documentation</summary>

Returns 0 on success, nonzero if setup was not created for
PFFFT_REAL.

</details>

**Implementation in header:** [pffft_priv_impl.h:2812 (FUNC_ZCONVOLVE_ZP)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2812) · [LMX adapter: math.lm2:40694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40694)

Source: [pffft.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-263) · [LMX adapter: math.lm2:40694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40694) · [pffft.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-275) · [LMX adapter: math.lm2:40694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40694)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:275 (pffft: pffft_zconvolve_zp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-275) · [LMX adapter: math.lm2:40694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40694)


<a id="method-capi_83cd2482efaad04e"></a>
## `pffft_zreorder`

call pffft_zreorder(.., PFFFT_FORWARD) after pffft_transform(..., PFFFT_FORWARD) if you want to have the frequency components in the correct "canonical" order, as interleaved complex numbers.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `const: @PFFFT_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `input` | `const: @float` | Spectral array to convert between PFFFT internal and canonical interleaved ordering. † |
| `output` | `@float` | Destination spectral array in the order selected by direction. † |
| `direction` | `pffft_direction_t` | FORWARD converts internal order to canonical order; BACKWARD performs the reverse reorder. † |

```c
PFFFT_EXPORT void pffft_zreorder ( const PFFFT_Setup * setup , const float * input , float * output , pffft_direction_t direction )
```

**Native result:** `void`.

**Call shape [`pffft_zreorder`](../math.lm2#L40804):**

```lm2
math.transform\pffft\pffft_zreorder(input_setup input_input input_output input_direction)
```

<details>
<summary>Details from the library documentation</summary>

(for real transforms, both 0-frequency and half frequency
components, which are real, are assembled in the first entry as
F(0)+i*F(n/2+1). Note that the original fftpack did place
F(n/2+1) at the end of the arrays).

input and output should not alias.

</details>

**Implementation in header:** [pffft_priv_impl.h:2243 (FUNC_ZREORDER)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2243) · [LMX adapter: math.lm2:40790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40790)

Source: [pffft.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-180) · [LMX adapter: math.lm2:40790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40790) · [pffft.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-192) · [LMX adapter: math.lm2:40790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40790)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:192 (pffft: pffft_zreorder)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-192) · [LMX adapter: math.lm2:40790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40790)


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

**Call shape [`pffftd_aligned_free`](../math.lm2#L40918):**

```lm2
math.transform\pffft\pffftd_aligned_free(input_arg1)
```

**C implementation:** [pffft_common.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-53)

Source: [pffft_double.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-314) · [LMX adapter: math.lm2:40904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40904) · [pffft_common.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-53)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:314 (pffft: pffftd_aligned_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-314) · [LMX adapter: math.lm2:40904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40904)


<a id="method-capi_ba4a1fea26e1dd13"></a>
## `pffftd_aligned_malloc`

the double buffers must have the correct alignment (32-byte boundary on intel and powerpc). This function may be used to obtain such correctly aligned buffers.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nb_bytes` | `size_t` | Requested aligned allocation size in bytes. † |

**LMX result type:** `@`.

```c
PFFFT_EXPORT void * pffftd_aligned_malloc ( size_t nb_bytes )
```

**Native result:** `void *`.

**Call shape [`pffftd_aligned_malloc`](../math.lm2#L40971):**

```lm2
math.transform\pffft\pffftd_aligned_malloc(input_nb_bytes)
```

**C implementation:** [pffft_common.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-52)

Source: [pffft_double.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-307) · [LMX adapter: math.lm2:40951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40951) · [pffft_double.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-312) · [LMX adapter: math.lm2:40951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40951)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:312 (pffft: pffftd_aligned_malloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-312) · [LMX adapter: math.lm2:40951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40951)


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

**Call shape [`pffftd_destroy_setup`](../math.lm2#L40937):**

```lm2
math.transform\pffft\pffftd_destroy_setup(input_arg1)
```

**Implementation in header:** [pffft_priv_impl.h:2200 (FUNC_DESTROY)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2200) · [LMX adapter: math.lm2:40933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40933)

Source: [pffft_double.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-140) · [LMX adapter: math.lm2:40933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40933)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:140 (pffft: pffftd_destroy_setup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-140) · [LMX adapter: math.lm2:40933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40933)


<a id="method-capi_a99734d03a6e4910"></a>
## `pffftd_is_power_of_two`

simple helper to determine if power of 2 - returns bool

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `int` | Transform length in samples, or the candidate length tested or rounded by the size helper. † |

**LMX result type:** `int`.

```c
PFFFT_EXPORT int pffftd_is_power_of_two ( int N )
```

**Native result:** `int`.

**Call shape [`pffftd_is_power_of_two`](../math.lm2#L40384):**

```lm2
math.transform\pffft\pffftd_is_power_of_two(input_N)
```

**C implementation:** [pffft_common.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-55)

Source: [pffft_double.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-303) · [LMX adapter: math.lm2:40366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40366) · [pffft_double.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-304) · [LMX adapter: math.lm2:40366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40366)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:304 (pffft: pffftd_is_power_of_two)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-304) · [LMX adapter: math.lm2:40366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40366)


<a id="method-capi_4829caf128e34c20"></a>
## `pffftd_is_valid_size`

simple helper to determine size N is valid - factorizable to pffft_min_fft_size() with factors 2, 3, 5

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `int` | Transform length in samples, or the candidate length tested or rounded by the size helper. † |
| `cplx` | `pffft_transform_t` | PFFFT_REAL or PFFFT_COMPLEX transform mode. † |

**LMX result type:** `int`.

```c
PFFFT_EXPORT int pffftd_is_valid_size ( int N , pffft_transform_t cplx )
```

**Native result:** `int`.

**Call shape [`pffftd_is_valid_size`](../math.lm2#L40432):**

```lm2
math.transform\pffft\pffftd_is_valid_size(input_N input_cplx)
```

**Implementation in header:** [pffft_priv_impl.h:91 (FUNC_IS_VALID_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-91) · [LMX adapter: math.lm2:40416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40416)

Source: [pffft_double.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-283) · [LMX adapter: math.lm2:40416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40416) · [pffft_double.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-286) · [LMX adapter: math.lm2:40416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40416)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:286 (pffft: pffftd_is_valid_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-286) · [LMX adapter: math.lm2:40416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40416)


<a id="method-capi_cf0de83186bac8aa"></a>
## `pffftd_min_fft_size`

simple helper to get minimum possible fft size

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `transform` | `pffft_transform_t` | PFFFT_REAL or PFFFT_COMPLEX transform mode. † |

**LMX result type:** `int`.

```c
PFFFT_EXPORT int pffftd_min_fft_size ( pffft_transform_t transform )
```

**Native result:** `int`.

**Call shape [`pffftd_min_fft_size`](../math.lm2#L40899):**

```lm2
math.transform\pffft\pffftd_min_fft_size(input_transform)
```

**Implementation in header:** [pffft_priv_impl.h:78 (FUNC_MIN_FFT_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-78) · [LMX adapter: math.lm2:40887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40887)

Source: [pffft_double.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-280) · [LMX adapter: math.lm2:40887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40887) · [pffft_double.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-281) · [LMX adapter: math.lm2:40887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40887)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:281 (pffft: pffftd_min_fft_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-281) · [LMX adapter: math.lm2:40887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40887)


<a id="method-capi_584b5da861efd983"></a>
## `pffftd_nearest_transform_size`

determine nearest valid transform size (by brute-force testing) - factorizable to pffft_min_fft_size() with factors 2, 3, 5.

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

**Native result:** `int`.

**Call shape [`pffftd_nearest_transform_size`](../math.lm2#L40483):**

```lm2
math.transform\pffft\pffftd_nearest_transform_size(input_N input_cplx input_higher)
```

**Implementation in header:** [pffft_priv_impl.h:100 (FUNC_NEAREST_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-100) · [LMX adapter: math.lm2:40463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40463)

Source: [pffft_double.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-288) · [LMX adapter: math.lm2:40463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40463) · [pffft_double.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-292) · [LMX adapter: math.lm2:40463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40463)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:292 (pffft: pffftd_nearest_transform_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-292) · [LMX adapter: math.lm2:40463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40463)


<a id="method-capi_ea58aafe997c0eef"></a>
## `pffftd_new_setup`

prepare for performing transforms of size N -- the returned PFFFTD_Setup structure is read-only so it can safely be shared by multiple concurrent threads.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `int` | Transform length in samples, or the candidate length tested or rounded by the size helper. † |
| `transform` | `pffft_transform_t` | PFFFT_REAL or PFFFT_COMPLEX transform mode. † |

**LMX result type:** `@PFFFTD_Setup`.

```c
PFFFT_EXPORT PFFFTD_Setup * pffftd_new_setup ( int N , pffft_transform_t transform )
```

**Native result:** `PFFFTD_Setup *`.

**Call shape [`pffftd_new_setup`](../math.lm2#L40445):**

```lm2
math.transform\pffft\pffftd_new_setup(input_N input_transform)
```

**Implementation in header:** [pffft_priv_impl.h:2147 (FUNC_NEW_SETUP)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2147) · [LMX adapter: math.lm2:40436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40436)

Source: [pffft_double.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-134) · [LMX adapter: math.lm2:40436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40436) · [pffft_double.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-139) · [LMX adapter: math.lm2:40436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40436)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:139 (pffft: pffftd_new_setup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-139) · [LMX adapter: math.lm2:40436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40436)


<a id="method-capi_7485ae620a95019d"></a>
## `pffftd_next_power_of_two`

simple helper to determine next power of 2 - without inexact/rounding floating point operations

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `int` | Transform length in samples, or the candidate length tested or rounded by the size helper. † |

**LMX result type:** `int`.

```c
PFFFT_EXPORT int pffftd_next_power_of_two ( int N )
```

**Native result:** `int`.

**Call shape [`pffftd_next_power_of_two`](../math.lm2#L40390):**

```lm2
math.transform\pffft\pffftd_next_power_of_two(input_N)
```

<a id="worked-capi_7485ae620a95019d"></a>
**LMX example · `pffftd_next_power_of_two`**

Find the next power of two for a block of 1,000 samples.

```lm2
TransformLength:
    return: int
    run:
        int: samples := 1000
        return: math.transform\pffft\pffftd_next_power_of_two(samples)
```

The result is 1,024. Padding the block takes 24 zeros.

**C implementation:** [pffft_common.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-54)

Source: [pffft_double.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-297) · [LMX adapter: math.lm2:40366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40366) · [pffft_double.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-300) · [LMX adapter: math.lm2:40366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40366)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:300 (pffft: pffftd_next_power_of_two)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-300) · [LMX adapter: math.lm2:40366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40366)


<a id="method-capi_781b5fb639d7cc5f"></a>
## `pffftd_simd_arch`

return string identifier of used architecture (AVX/..)

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `const: @char`.

```c
PFFFT_EXPORT const char * pffftd_simd_arch ( )
```

**Native result:** `const char *`.

**Call form `pffftd_simd_arch`:** C99 f() does not establish the argument contract

**Implementation in header:** [pffft_priv_impl.h:116 (FUNC_SIMD_ARCH)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-116) · [LMX description: numeric_extra_pffft.lmx:79](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=en#line-79)

Source: [pffft_double.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-277) · [LMX description: numeric_extra_pffft.lmx:79](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=en#line-79) · [pffft_double.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-278) · [LMX description: numeric_extra_pffft.lmx:79](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=en#line-79)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:278 (pffft: pffftd_simd_arch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-278) · [LMX description: numeric_extra_pffft.lmx:79](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=en#line-79)


<a id="method-capi_08308df63450de47"></a>
## `pffftd_simd_size`

return 4 or 1 wether support AVX instructions was enabled when building pffft-double.c

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `int`.

```c
PFFFT_EXPORT int pffftd_simd_size ( )
```

**Native result:** `int`.

**Call form `pffftd_simd_size`:** C99 f() does not establish the argument contract

**Implementation in header:** [pffft_priv_impl.h:76 (FUNC_SIMD_SIZE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-76) · [LMX description: numeric_extra_pffft.lmx:80](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=en#line-80)

Source: [pffft_double.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-274) · [LMX description: numeric_extra_pffft.lmx:80](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=en#line-80) · [pffft_double.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-275) · [LMX description: numeric_extra_pffft.lmx:80](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=en#line-80)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:275 (pffft: pffftd_simd_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-275) · [LMX description: numeric_extra_pffft.lmx:80](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=en#line-80)


<a id="method-capi_5362253430a56a22"></a>
## `pffftd_transform`

Perform a Fourier transform , The z-domain data is stored in the most efficient order for transforming it back, or using it for convolution. If you need to have its content sorted in the "usual" way, that is as an array of interleaved complex numbers, either use pffft_transform_ordered , or call pffft_zreorder after the forward fft, and before the backward fft.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `const: @PFFFTD_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `input` | `const: @double` | Input data consumed by the operation. † |
| `output` | `@double` | Destination for forward spectral coefficients or backward time-domain samples. † |
| `work` | `@double` | Optional aligned scratch array of N real elements, or 2*N elements for a complex transform; null uses stack workspace. † |
| `direction` | `pffft_direction_t` | PFFFT_FORWARD or PFFFT_BACKWARD Fourier-transform direction. † |

```c
PFFFT_EXPORT void pffftd_transform ( const PFFFTD_Setup * setup , const double * input , double * output , double * work , pffft_direction_t direction )
```

**Native result:** `void`.

**Call shape [`pffftd_transform`](../math.lm2#L40658):**

```lm2
math.transform\pffft\pffftd_transform(input_setup input_input input_output input_work input_direction)
```

<details>
<summary>Details from the library documentation</summary>

Transforms are not scaled: PFFFT_BACKWARD(PFFFT_FORWARD(x)) = N*x.
Typically you will want to scale the backward transform by 1/N.

The 'work' pointer should point to an area of N (2*N for complex
fft) doubles, properly aligned. If 'work' is NULL, then stack will
be used instead (this is probably the best strategy for small
FFTs, say for N < 16384). Threads usually have a small stack, that
there's no sufficient amount of memory, usually leading to a crash!
Use the heap with pffft_aligned_malloc() in this case.

input and output may alias.

</details>

**Implementation in header:** [pffft_priv_impl.h:3026 (FUNC_TRANSFORM_UNORDRD)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-3026) · [LMX adapter: math.lm2:40641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40641)

Source: [pffft_double.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-141) · [LMX adapter: math.lm2:40641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40641) · [pffft_double.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-161) · [LMX adapter: math.lm2:40641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40641)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:161 (pffft: pffftd_transform)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-161) · [LMX adapter: math.lm2:40641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40641)


<a id="method-capi_a8d6ae5f8030bab3"></a>
## `pffftd_transform_ordered`

Similar to pffft_transform, but makes sure that the output is ordered as expected (interleaved complex numbers). This is similar to calling pffft_transform and then pffft_zreorder.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `const: @PFFFTD_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `input` | `const: @double` | Input data consumed by the operation. † |
| `output` | `@double` | Destination for forward spectral coefficients or backward time-domain samples. † |
| `work` | `@double` | Optional aligned scratch array of N real elements, or 2*N elements for a complex transform; null uses stack workspace. † |
| `direction` | `pffft_direction_t` | PFFFT_FORWARD or PFFFT_BACKWARD Fourier-transform direction. † |

```c
PFFFT_EXPORT void pffftd_transform_ordered ( const PFFFTD_Setup * setup , const double * input , double * output , double * work , pffft_direction_t direction )
```

**Native result:** `void`.

**Call shape [`pffftd_transform_ordered`](../math.lm2#L40671):**

```lm2
math.transform\pffft\pffftd_transform_ordered(input_setup input_input input_output input_work input_direction)
```

<details>
<summary>Details from the library documentation</summary>

input and output may alias.

</details>

**Implementation in header:** [pffft_priv_impl.h:3030 (FUNC_TRANSFORM_ORDERED)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-3030) · [LMX adapter: math.lm2:40641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40641)

Source: [pffft_double.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-163) · [LMX adapter: math.lm2:40641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40641) · [pffft_double.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-170) · [LMX adapter: math.lm2:40641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40641)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:170 (pffft: pffftd_transform_ordered)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-170) · [LMX adapter: math.lm2:40641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40641)


<a id="method-capi_cfd896b40ad5fd76"></a>
## `pffftd_zconvert_zp`

Convert an unordered PFFFT_REAL forward-transform result (as produced by pffftd_transform(.., PFFFT_FORWARD)) into "zero-phase" form: imaginary vector lanes are zeroed, real lanes are multiplied by 'scaling' and normalized by 1/N. Useful for linear-phase FIR filters whose impulse response is centered at t = 0 with the left-hand taps wrapped around to the end of the transform block: their spectrum has no imaginary components. 'in' may alias 'out'.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `const: @PFFFTD_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `in` | `const: @double` | Real-transform filter spectrum in internal order to convert to the special zero-phase representation. † |
| `out` | `@double` | Storage for the result produced by the operation. † |
| `scaling` | `double` | Additional filter gain applied on top of the built-in inverse-transform normalization. † |

**LMX result type:** `int`.

```c
PFFFT_EXPORT int pffftd_zconvert_zp ( const PFFFTD_Setup * setup , const double * in , double * out , double scaling )
```

**Native result:** `int`.

**Call shape [`pffftd_zconvert_zp`](../math.lm2#L40617):**

```lm2
math.transform\pffft\pffftd_zconvert_zp(input_setup input_in input_out input_scaling)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**Implementation in header:** [pffft_priv_impl.h:2774 (FUNC_ZCONVERT_ZP)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2774) · [LMX adapter: math.lm2:40600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40600)

Source: [pffft_double.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-228) · [LMX adapter: math.lm2:40600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40600) · [pffft_double.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-253) · [LMX adapter: math.lm2:40600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40600)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:253 (pffft: pffftd_zconvert_zp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-253) · [LMX adapter: math.lm2:40600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40600)


<a id="method-capi_5da5784b4b91239c"></a>
## `pffftd_zconvolve`

Perform a multiplication of the frequency components of dft_a and dft_b and put result in dft_ab, without accumulation and without scaling. The arrays should have been obtained with pffft_transform(.., PFFFT_FORWARD) and should *not* have been reordered with pffft_zreorder (otherwise just perform the operation yourself as the dft coefs are stored as interleaved complex numbers).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `const: @PFFFTD_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `dft_a` | `const: @double` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_b` | `const: @double` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_ab` | `@double` | Destination spectrum replaced by the frequency-domain product. † |

```c
PFFFT_EXPORT void pffftd_zconvolve ( const PFFFTD_Setup * setup , const double * dft_a , const double * dft_b , double * dft_ab )
```

**Native result:** `void`.

**Call shape [`pffftd_zconvolve`](../math.lm2#L40522):**

```lm2
math.transform\pffft\pffftd_zconvolve(input_setup input_dft_a input_dft_b input_dft_ab)
```

<details>
<summary>Details from the library documentation</summary>

the operation performed is: dft_ab = dft_a * dft_b

The dft_a, dft_b and dft_ab pointers may alias.

</details>

**Implementation in header:** [pffft_priv_impl.h:2723 (FUNC_ZCONVOLVE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2723) · [LMX adapter: math.lm2:40508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40508)

Source: [pffft_double.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-214) · [LMX adapter: math.lm2:40508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40508) · [pffft_double.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-226) · [LMX adapter: math.lm2:40508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40508)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:226 (pffft: pffftd_zconvolve)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-226) · [LMX adapter: math.lm2:40508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40508)


<a id="method-capi_d6952572548f3dd4"></a>
## `pffftd_zconvolve_accumulate`

Perform a multiplication of the frequency components of dft_a and dft_b and accumulate them into dft_ab. The arrays should have been obtained with pffft_transform(.., PFFFT_FORWARD) and should not* have been reordered with pffft_zreorder (otherwise just perform the operation yourself as the dft coefs are stored as interleaved complex numbers).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `const: @PFFFTD_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `dft_a` | `const: @double` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_b` | `const: @double` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_ab` | `@double` | Spectrum updated by adding dft_a*dft_b*scaling. † |
| `scaling` | `double` | Gain multiplying the spectral product. † |

```c
PFFFT_EXPORT void pffftd_zconvolve_accumulate ( const PFFFTD_Setup * setup , const double * dft_a , const double * dft_b , double * dft_ab , double scaling )
```

**Native result:** `void`.

**Call shape [`pffftd_zconvolve_accumulate`](../math.lm2#L40563):**

```lm2
math.transform\pffft\pffftd_zconvolve_accumulate(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
```

<details>
<summary>Details from the library documentation</summary>

the operation performed is: dft_ab += (dft_a * fdt_b)*scaling

The dft_a, dft_b and dft_ab pointers may alias.

</details>

**Implementation in header:** [pffft_priv_impl.h:2619 (FUNC_ZCONVOLVE_ACCUMULATE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2619) · [LMX adapter: math.lm2:40547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40547)

Source: [pffft_double.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-186) · [LMX adapter: math.lm2:40547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40547) · [pffft_double.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-198) · [LMX adapter: math.lm2:40547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40547)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:198 (pffft: pffftd_zconvolve_accumulate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-198) · [LMX adapter: math.lm2:40547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40547)


<a id="method-capi_cf0edb3ec8e6e267"></a>
## `pffftd_zconvolve_no_accu`

deprecated synonym for pffftd_zconvolve_scale()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `const: @PFFFTD_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `dft_a` | `const: @double` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_b` | `const: @double` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_ab` | `@double` | Destination spectrum replaced by the frequency-domain product. † |
| `scaling` | `double` | Gain multiplying the spectral product. † |

**LMX result type:** `void_PFFFT_DEPRECATED`.

```c
PFFFT_EXPORT void PFFFT_DEPRECATED pffftd_zconvolve_no_accu ( const PFFFTD_Setup * setup , const double * dft_a , const double * dft_b , double * dft_ab , double scaling )
```

**Native result:** `void PFFFT_DEPRECATED`.

**Call shape [`pffftd_zconvolve_no_accu`](../math.lm2#L40595):**

```lm2
math.transform\pffft\pffftd_zconvolve_no_accu(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
```

<details>
<summary>Details from the library documentation</summary>

deprecated synonym for pffftd_zconvolve_scale() -- kept for ABI compatibility

</details>

**C implementation:** [pffft_double.c:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_double.c&lang=en#line-151)

Source: [pffft_double.c:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_double.c&lang=en#line-150) · [pffft_double.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-269) · [LMX adapter: math.lm2:40581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40581) · [pffft_double.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-272) · [LMX adapter: math.lm2:40581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40581)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:272 (pffft: pffftd_zconvolve_no_accu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-272) · [LMX adapter: math.lm2:40581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40581)


<a id="method-capi_abc7542406b96db3"></a>
## `pffftd_zconvolve_scale`

Perform a multiplication of the frequency components of dft_a and dft_b and put result in dft_ab. The arrays should have been obtained with pffft_transform(.., PFFFT_FORWARD) and should not* have been reordered with pffft_zreorder (otherwise just perform the operation yourself as the dft coefs are stored as interleaved complex numbers).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `const: @PFFFTD_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `dft_a` | `const: @double` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_b` | `const: @double` | Forward FFT spectrum in PFFFT internal, unreordered layout. † |
| `dft_ab` | `@double` | Destination spectrum replaced by the frequency-domain product. † |
| `scaling` | `double` | Gain multiplying the spectral product. † |

```c
PFFFT_EXPORT void pffftd_zconvolve_scale ( const PFFFTD_Setup * setup , const double * dft_a , const double * dft_b , double * dft_ab , double scaling )
```

**Native result:** `void`.

**Call shape [`pffftd_zconvolve_scale`](../math.lm2#L40577):**

```lm2
math.transform\pffft\pffftd_zconvolve_scale(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
```

<details>
<summary>Details from the library documentation</summary>

the operation performed is: dft_ab = (dft_a * fdt_b)*scaling

The dft_a, dft_b and dft_ab pointers may alias.

</details>

**Implementation in header:** [pffft_priv_impl.h:2671 (FUNC_ZCONVOLVE_SCALE)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2671) · [LMX adapter: math.lm2:40547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40547)

Source: [pffft_double.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-200) · [LMX adapter: math.lm2:40547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40547) · [pffft_double.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-212) · [LMX adapter: math.lm2:40547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40547)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:212 (pffft: pffftd_zconvolve_scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-212) · [LMX adapter: math.lm2:40547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40547)


<a id="method-capi_a1632329012c18dc"></a>
## `pffftd_zconvolve_zp`

Frequency-domain multiply of an unordered PFFFT_REAL forward spectrum dft_x with a zero-phase filter spectrum dft_hzp produced by pffftd_zconvert_zp(): dft_ab = dft_x * dft_hzp. No accumulation. With a filter converted using scaling == 1, the pipeline pffftd_transform(x, FORWARD) -> zconvolve_zp() -> pffftd_transform(.., BACKWARD) yields the circular convolution at unit gain. All pointers may alias.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `const: @PFFFTD_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `dft_x` | `const: @double` | Unordered PFFFT_REAL forward spectrum of the input signal. † |
| `dft_hzp` | `const: @double` | Special zero-phase filter spectrum produced by zconvert_zp, including its DC/Nyquist handling. † |
| `dft_ab` | `@double` | Destination spectrum replaced by the frequency-domain product. † |

**LMX result type:** `int`.

```c
PFFFT_EXPORT int pffftd_zconvolve_zp ( const PFFFTD_Setup * setup , const double * dft_x , const double * dft_hzp , double * dft_ab )
```

**Native result:** `int`.

**Call shape [`pffftd_zconvolve_zp`](../math.lm2#L40542):**

```lm2
math.transform\pffft\pffftd_zconvolve_zp(input_setup input_dft_x input_dft_hzp input_dft_ab)
```

<details>
<summary>Details from the library documentation</summary>

Returns 0 on success, nonzero if setup was not created for
PFFFT_REAL.

</details>

**Implementation in header:** [pffft_priv_impl.h:2812 (FUNC_ZCONVOLVE_ZP)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2812) · [LMX adapter: math.lm2:40526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40526)

Source: [pffft_double.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-255) · [LMX adapter: math.lm2:40526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40526) · [pffft_double.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-267) · [LMX adapter: math.lm2:40526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40526)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:267 (pffft: pffftd_zconvolve_zp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-267) · [LMX adapter: math.lm2:40526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40526)


<a id="method-capi_6d8f51fef65e0cd6"></a>
## `pffftd_zreorder`

call pffft_zreorder(.., PFFFT_FORWARD) after pffft_transform(..., PFFFT_FORWARD) if you want to have the frequency components in the correct "canonical" order, as interleaved complex numbers.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `setup` | `const: @PFFFTD_Setup` | Transform plan containing the FFT length, real/complex mode, and precomputed twiddle factors. † |
| `input` | `const: @double` | Spectral array to convert between PFFFT internal and canonical interleaved ordering. † |
| `output` | `@double` | Destination spectral array in the order selected by direction. † |
| `direction` | `pffft_direction_t` | FORWARD converts internal order to canonical order; BACKWARD performs the reverse reorder. † |

```c
PFFFT_EXPORT void pffftd_zreorder ( const PFFFTD_Setup * setup , const double * input , double * output , pffft_direction_t direction )
```

**Native result:** `void`.

**Call shape [`pffftd_zreorder`](../math.lm2#L40636):**

```lm2
math.transform\pffft\pffftd_zreorder(input_setup input_input input_output input_direction)
```

<details>
<summary>Details from the library documentation</summary>

(for real transforms, both 0-frequency and half frequency
components, which are real, are assembled in the first entry as
F(0)+i*F(n/2+1). Note that the original fftpack did place
F(n/2+1) at the end of the arrays).

input and output should not alias.

</details>

**Implementation in header:** [pffft_priv_impl.h:2243 (FUNC_ZREORDER)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2243) · [LMX adapter: math.lm2:40622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40622)

Source: [pffft_double.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-172) · [LMX adapter: math.lm2:40622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40622) · [pffft_double.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-184) · [LMX adapter: math.lm2:40622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40622)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:184 (pffft: pffftd_zreorder)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-184) · [LMX adapter: math.lm2:40622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40622)
