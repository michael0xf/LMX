# base:kissfft — method reference

Pinned source version: `131.1.0`. License: BSD-3-Clause.

<a id="example"></a>
## LMX example · `kiss_fft_next_fast_size`

The signal contains 17 samples. Ask KissFFT for the next length whose prime factors are drawn from 2, 3 and 5.

```lm2
PaddingForTransform:
    return: int
    run:
        int: samples := 17
        int: length := math\transform\kissfft\kiss_fft_next_fast_size(samples)
        return: length - samples
```

The length is 18, or 2 × 3 × 3. Subtracting the sample count gives the number of zeros to append, in this case one.

[`kiss_fft_next_fast_size`](#method-capi_4488a19c73e22051)

## Practical examples

- [Spectra of two interleaved channels](#scenario-kissfft-interleaved-channels)
- [A difference filter through the spectrum](#scenario-kissfft-linear-convolution)
- [The frequency of a short real signal](#scenario-kissfft-real-tone)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_99508543c44899a0"></a>
## `kfc_cleanup`

free all cached objects

### Arguments

No arguments.

```c
void KISS_FFT_API kfc_cleanup ( void )
```

**Native result:** `void`.

**Call shape [`kfc_cleanup`](../math.lm2#L40156):**

```lm2
math\transform\kissfft\kfc_cleanup()
```

**C implementation:** [kfc.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.c&lang=en#line-63)

Source: [kfc.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.h&lang=en#line-47) · [LMX adapter: math.lm2:40151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40151) · [kfc.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.h&lang=en#line-48) · [LMX adapter: math.lm2:40151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40151)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_efbe456a765fdfa1"></a>
## `kfc_fft`

forward complex FFT

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nfft` | `int` | Number of sample points in the one-dimensional Fourier transform. † |
| `fin` | `const: @kiss_fft_cpx` | Input array of complex Fourier-transform samples. † |
| `fout` | `@kiss_fft_cpx` | Destination array for the transformed complex samples. † |

```c
void KISS_FFT_API kfc_fft ( int nfft , const kiss_fft_cpx * fin , kiss_fft_cpx * fout )
```

**Native result:** `void`.

**Call shape [`kfc_fft`](../math.lm2#L40031):**

```lm2
math\transform\kissfft\kfc_fft(input_nfft input_fin input_fout)
```

**C implementation:** [kfc.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.c&lang=en#line-75)

Source: [kfc.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.h&lang=en#line-42) · [LMX adapter: math.lm2:40022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40022) · [kfc.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.h&lang=en#line-43) · [LMX adapter: math.lm2:40022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40022)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_4d486dcd91cde067"></a>
## `kfc_ifft`

reverse complex FFT

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nfft` | `int` | Number of sample points in the one-dimensional Fourier transform. † |
| `fin` | `const: @kiss_fft_cpx` | Input array of complex Fourier-transform samples. † |
| `fout` | `@kiss_fft_cpx` | Destination array for the transformed complex samples. † |

```c
void KISS_FFT_API kfc_ifft ( int nfft , const kiss_fft_cpx * fin , kiss_fft_cpx * fout )
```

**Native result:** `void`.

**Call shape [`kfc_ifft`](../math.lm2#L40039):**

```lm2
math\transform\kissfft\kfc_ifft(input_nfft input_fin input_fout)
```

**C implementation:** [kfc.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.c&lang=en#line-80)

Source: [kfc.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.h&lang=en#line-44) · [LMX adapter: math.lm2:40022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40022) · [kfc.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.h&lang=en#line-45) · [LMX adapter: math.lm2:40022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40022)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_fe71bec71a4ba0fb"></a>
## `kiss_fft`

kiss_fft(cfg,in_out_buf)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cfg` | `kiss_fft_cfg` | Prepared FFT configuration containing the transform dimensions, direction and precomputed twiddle factors. † |
| `fin` | `const: @kiss_fft_cpx` | Input array of complex Fourier-transform samples. † |
| `fout` | `@kiss_fft_cpx` | Destination array for the transformed complex samples. † |

```c
void KISS_FFT_API kiss_fft ( kiss_fft_cfg cfg , const kiss_fft_cpx * fin , kiss_fft_cpx * fout )
```

**Native result:** `void`.

**Call shape [`kiss_fft`](../math.lm2#L40054):**

```lm2
math\transform\kissfft\kiss_fft(input_cfg input_fin input_fout)
```

<details>
<summary>Details from the library documentation</summary>

Perform an FFT on a complex input buffer.
for a forward FFT,
fin should be  f[0] , f[1] , ... ,f[nfft-1]
fout will be   F[0] , F[1] , ... ,F[nfft-1]
Note that each element is complex and can be accessed like
f[k].r and f[k].i

</details>

**C implementation:** [kiss_fft.c:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=en#line-397)

Source: [kiss_fft.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=en#line-119) · [LMX adapter: math.lm2:40044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40044) · [kiss_fft.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=en#line-129) · [LMX adapter: math.lm2:40044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40044)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)

<a id="scenario-kissfft-linear-convolution"></a>
**A difference filter through the spectrum**

Apply filter [1,−1] to samples [1,2,3]. Their linear convolution has four elements, so pad both inputs with zeros to length 4. Transform them, multiply their complex frequency coefficients, and apply the inverse transform.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

KissfftLinearConvolution:
    return: int
    run:
        [4]float: values := [1.0, 2.0, 3.0, 0.0]
        [4]float: taps := [1.0, -1.0, 0.0, 0.0]
        [4]float: expected := [1.0, 1.0, 1.0, -3.0]
        [4]math\transform\kissfft\kiss_fft_cpx: input
        [4]math\transform\kissfft\kiss_fft_cpx: filter
        [4]math\transform\kissfft\kiss_fft_cpx: a
        [4]math\transform\kissfft\kiss_fft_cpx: b
        [4]math\transform\kissfft\kiss_fft_cpx: product
        [4]math\transform\kissfft\kiss_fft_cpx: output
        int: i := 0
        while: i < 4
            input[i]\r := values[i]
            input[i]\i := 0.0
            filter[i]\r := taps[i]
            filter[i]\i := 0.0
            i := i + 1
        math\transform\kissfft\kiss_fft_cfg: forward := math\transform\kiss_fft_alloc(4 0 0 0)
        math\transform\kissfft\kiss_fft_cfg: inverse := math\transform\kiss_fft_alloc(4 1 0 0)
        Standard\assert(forward != 0)
        Standard\assert(inverse != 0)
        math\transform\kiss_fft(forward @input[0] @a[0])
        math\transform\kiss_fft(forward @filter[0] @b[0])
        i := 0
        while: i < 4
            product[i]\r := a[i]\r * b[i]\r - a[i]\i * b[i]\i
            product[i]\i := a[i]\r * b[i]\i + a[i]\i * b[i]\r
            i := i + 1
        math\transform\kiss_fft(inverse @product[0] @output[0])
        i := 0
        while: i < 4
            Standard\assert(math\fabs(output[i]\r / 4.0 - expected[i]) < 1e-5)
            Standard\assert(math\fabs(output[i]\i) < 1e-5)
            i := i + 1
        Standard\free(inverse)
        Standard\free(forward)
        Standard\puts("filtered samples = [1, 1, 1, -3]")
        return: 0
```

Dividing the inverse result by 4 gives [1,1,1,−3]. Zero padding preserves the linear convolution, and both transform plans are released.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fkissfft-linear-convolution.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fkissfft-linear-convolution.lm3&lang=en&ref=main#line-1)


<a id="method-capi_8318dc5908d4364d"></a>
## `kiss_fft_alloc`

kiss_fft_alloc

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nfft` | `int` | Number of sample points in the one-dimensional Fourier transform. † |
| `inverse_fft` | `int` | Nonzero selects an inverse Fourier transform; zero selects the forward transform. † |
| `mem` | `@` | Optional caller-supplied storage for the transform configuration, used together with lenmem. † |
| `lenmem` | `@size_t` | Optional in/out configuration-buffer size in bytes: supplied capacity on entry and required/used size on return. † |

**LMX result type:** `kiss_fft_cfg`.

```c
kiss_fft_cfg KISS_FFT_API kiss_fft_alloc ( int nfft , int inverse_fft , void * mem , size_t * lenmem )
```

**Native result:** `kiss_fft_cfg`.

**Call shape [`kiss_fft_alloc`](../math.lm2#L40001):**

```lm2
math\transform\kissfft\kiss_fft_alloc(input_nfft input_inverse_fft input_mem input_lenmem)
```

<details>
<summary>Details from the library documentation</summary>

Initialize a FFT (or IFFT) algorithm's cfg/state buffer.

typical usage:      kiss_fft_cfg mycfg=kiss_fft_alloc(1024,0,NULL,NULL);

The return value from fft_alloc is a cfg buffer used internally
by the fft routine or NULL.

If lenmem is NULL, then kiss_fft_alloc will allocate a cfg buffer using malloc.
The returned value should be free()d when done to avoid memory leaks.

The state can be placed in a user supplied buffer 'mem':
If lenmem is not NULL and mem is not NULL and *lenmem is large enough,
then the function places the cfg in mem and the size used in *lenmem
and returns mem.

If lenmem is not NULL and ( mem is NULL or *lenmem is not large enough),
then the function returns NULL and places the minimum cfg
buffer size in *lenmem.

User-callable function to allocate all necessary storage space for the fft.

The return value is a contiguous block of memory, allocated with malloc.  As such,
It can be freed with free(), rather than a kiss_fft-specific function.

</details>

**C implementation:** [kiss_fft.c:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=en#line-337)

Source: [kiss_fft.c:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=en#line-330) · [kiss_fft.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=en#line-94) · [LMX adapter: math.lm2:39988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39988) · [kiss_fft.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=en#line-117) · [LMX adapter: math.lm2:39988](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39988)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_6b5e51bf4cb6ae9f"></a>
## `kiss_fft_cleanup`

Cleans up some memory that gets managed internally. Not necessary to call, but it might clean up your compiler output to call this before you exit.

### Arguments

No arguments.

```c
void KISS_FFT_API kiss_fft_cleanup ( void )
```

**Native result:** `void`.

**Call shape [`kiss_fft_cleanup`](../math.lm2#L40163):**

```lm2
math\transform\kissfft\kiss_fft_cleanup()
```

**C implementation:** [kiss_fft.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=en#line-403)

Source: [kiss_fft.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=en#line-140) · [LMX adapter: math.lm2:40151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40151) · [kiss_fft.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=en#line-144) · [LMX adapter: math.lm2:40151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40151)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_4488a19c73e22051"></a>
## `kiss_fft_next_fast_size`

Returns the smallest integer k, such that k>=n and k has only "fast" factors (2,3,5)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Minimum transform length; the result is the next length having only factors 2, 3 and 5. † |

**LMX result type:** `int`.

```c
int KISS_FFT_API kiss_fft_next_fast_size ( int n )
```

**Native result:** `int`.

**LMX example:**

```lm2
math\transform\kissfft\kiss_fft_next_fast_size(17)
```

Expected result — `18`.

**Call shape [`kiss_fft_next_fast_size`](../math.lm2#L39886):**

```lm2
math\transform\kissfft\kiss_fft_next_fast_size(input_n)
```

**C implementation:** [kiss_fft.c:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=en#line-408)

Source: [kiss_fft.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=en#line-147) · [LMX adapter: math.lm2:39880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39880) · [kiss_fft.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=en#line-150) · [LMX adapter: math.lm2:39880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39880)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_55a4d7c587d73fca"></a>
## `kiss_fft_stride`

A more generic version of the above function. It reads its input from every Nth sample.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cfg` | `kiss_fft_cfg` | Prepared FFT configuration containing the transform dimensions, direction and precomputed twiddle factors. † |
| `fin` | `const: @kiss_fft_cpx` | Input array of complex Fourier-transform samples. † |
| `fout` | `@kiss_fft_cpx` | Destination array for the transformed complex samples. † |
| `fin_stride` | `int` | Distance between successive input samples, measured in complex elements. † |

```c
void KISS_FFT_API kiss_fft_stride ( kiss_fft_cfg cfg , const kiss_fft_cpx * fin , kiss_fft_cpx * fout , int fin_stride )
```

**Native result:** `void`.

**Call shape [`kiss_fft_stride`](../math.lm2#L40071):**

```lm2
math\transform\kissfft\kiss_fft_stride(input_cfg input_fin input_fout input_fin_stride)
```

**C implementation:** [kiss_fft.c:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=en#line-371)

Source: [kiss_fft.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=en#line-131) · [LMX adapter: math.lm2:40059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40059) · [kiss_fft.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=en#line-134) · [LMX adapter: math.lm2:40059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40059)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)

<a id="scenario-kissfft-interleaved-channels"></a>
**Spectra of two interleaved channels**

One buffer interleaves left-channel samples [1,0,−1,0] with right-channel samples [2,2,2,2]. A stride of 2 reads every second element directly. Start one element later to select the right channel.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

KissfftInterleavedChannels:
    return: int
    run:
        [8]float: values := [1.0, 2.0, 0.0, 2.0, -1.0, 2.0, 0.0, 2.0]
        [8]math\transform\kissfft\kiss_fft_cpx: interleaved
        [4]math\transform\kissfft\kiss_fft_cpx: left
        [4]math\transform\kissfft\kiss_fft_cpx: right
        int: i := 0
        while: i < 8
            interleaved[i]\r := values[i]
            interleaved[i]\i := 0.0
            i := i + 1
        math\transform\kissfft\kiss_fft_cfg: plan := math\transform\kiss_fft_alloc(4 0 0 0)
        Standard\assert(plan != 0)
        math\transform\kiss_fft_stride(plan @interleaved[0] @left[0] 2)
        math\transform\kiss_fft_stride(plan @interleaved[1] @right[0] 2)
        Standard\assert(math\fabs(left[0]\r) < 1e-5)
        Standard\assert(math\fabs(left[1]\r - 2.0) < 1e-5)
        Standard\assert(math\fabs(right[0]\r - 8.0) < 1e-5)
        i := 1
        while: i < 4
            Standard\assert(math\fabs(right[i]\r) < 1e-5)
            Standard\assert(math\fabs(right[i]\i) < 1e-5)
            i := i + 1
        Standard\free(plan)
        Standard\puts("left bin 1 = 2; right DC = 8")
        return: 0
```

The left channel has value 2 at bin 1, and the right channel has DC value 8. The other checked components are zero; neither channel needed a separate input copy.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fkissfft-interleaved-channels.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fkissfft-interleaved-channels.lm3&lang=en&ref=main#line-1)


<a id="method-capi_c4861bb39d1b570d"></a>
## `kiss_fftnd`

This works by tackling one dimension at a time.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cfg` | `kiss_fftnd_cfg` | Prepared FFT configuration containing the transform dimensions, direction and precomputed twiddle factors. † |
| `fin` | `const: @kiss_fft_cpx` | Input array of complex Fourier-transform samples. † |
| `fout` | `@kiss_fft_cpx` | Destination array for the transformed complex samples. † |

```c
void KISS_FFT_API kiss_fftnd ( kiss_fftnd_cfg cfg , const kiss_fft_cpx * fin , kiss_fft_cpx * fout )
```

**Native result:** `void`.

**Call shape [`kiss_fftnd`](../math.lm2#L40086):**

```lm2
math\transform\kissfft\kiss_fftnd(input_cfg input_fin input_fout)
```

<details>
<summary>Details from the library documentation</summary>

In effect,
Each stage starts out by reshaping the matrix into a DixSi 2d matrix.
A Di-sized fft is taken of each column, transposing the matrix as it goes.

Here's a 3-d example:
Take a 2x3x4 matrix, laid out in memory as a contiguous buffer
[ [ [ a b c d ] [ e f g h ] [ i j k l ] ]
[ [ m n o p ] [ q r s t ] [ u v w x ] ] ]

Stage 0 ( D=2): treat the buffer as a 2x12 matrix
[ [a b ... k l]
[m n ... w x] ]

FFT each column with size 2.
Transpose the matrix at the same time using kiss_fft_stride.

[ [ a+m a-m ]
[ b+n b-n]
...
[ k+w k-w ]
[ l+x l-x ] ]

Note fft([x y]) == [x+y x-y]

Stage 1 ( D=3) treats the buffer (the output of stage D=2) as an 3x8 matrix,
[ [ a+m a-m b+n b-n c+o c-o d+p d-p ]
[ e+q e-q f+r f-r g+s g-s h+t h-t ]
[ i+u i-u j+v j-v k+w k-w l+x l-x ] ]

And perform FFTs (size=3) on each of the columns as above, transposing
the matrix as it goes.  The output of stage 1 is
(Legend: ap = [ a+m e+q i+u ]
am = [ a-m e-q i-u ] )

[ [ sum(ap) fft(ap)[0] fft(ap)[1] ]
[ sum(am) fft(am)[0] fft(am)[1] ]
[ sum(bp) fft(bp)[0] fft(bp)[1] ]
[ sum(bm) fft(bm)[0] fft(bm)[1] ]
[ sum(cp) fft(cp)[0] fft(cp)[1] ]
[ sum(cm) fft(cm)[0] fft(cm)[1] ]
[ sum(dp) fft(dp)[0] fft(dp)[1] ]
[ sum(dm) fft(dm)[0] fft(dm)[1] ]  ]

Stage 2 ( D=4) treats this buffer as a 4*6 matrix,
[ [ sum(ap) fft(ap)[0] fft(ap)[1] sum(am) fft(am)[0] fft(am)[1] ]
[ sum(bp) fft(bp)[0] fft(bp)[1] sum(bm) fft(bm)[0] fft(bm)[1] ]
[ sum(cp) fft(cp)[0] fft(cp)[1] sum(cm) fft(cm)[0] fft(cm)[1] ]
[ sum(dp) fft(dp)[0] fft(dp)[1] sum(dm) fft(dm)[0] fft(dm)[1] ]  ]

Then FFTs each column, transposing as it goes.

The resulting matrix is the 3d FFT of the 2x3x4 input matrix.

Note as a sanity check that the first element of the final
stage's output (DC term) is
sum( [ sum(ap) sum(bp) sum(cp) sum(dp) ] )
, i.e. the summation of all 24 input elements.

</details>

**C implementation:** [kiss_fftnd.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftnd.c&lang=en#line-156)

Source: [kiss_fftnd.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftnd.c&lang=en#line-94) · [kiss_fftnd.h:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftnd.h&lang=en#line-21) · [LMX adapter: math.lm2:40076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40076)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_e00b29335be3d451"></a>
## `kiss_fftnd_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dims` | `const: @int` | Array of transform lengths, one length for each of the ndims axes. † |
| `ndims` | `int` | Number of entries in `dims`. † |
| `inverse_fft` | `int` | Nonzero selects an inverse Fourier transform; zero selects the forward transform. † |
| `mem` | `@` | Optional caller-supplied storage for the transform configuration, used together with lenmem. † |
| `lenmem` | `@size_t` | Optional in/out configuration-buffer size in bytes: supplied capacity on entry and required/used size on return. † |

**LMX result type:** `kiss_fftnd_cfg`.

```c
kiss_fftnd_cfg KISS_FFT_API kiss_fftnd_alloc ( const int * dims , int ndims , int inverse_fft , void * mem , size_t * lenmem )
```

**Native result:** `kiss_fftnd_cfg`.

**Call shape [`kiss_fftnd_alloc`](../math.lm2#L39965):**

```lm2
math\transform\kissfft\kiss_fftnd_alloc(input_dims input_ndims input_inverse_fft input_mem input_lenmem)
```

**C implementation:** [kiss_fftnd.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftnd.c&lang=en#line-20)

Source: [kiss_fftnd.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftnd.h&lang=en#line-20) · [LMX adapter: math.lm2:39951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39951)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_4ca8e1bfccf3006f"></a>
## `kiss_fftndr`

dims[0] must be even

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cfg` | `kiss_fftndr_cfg` | Prepared FFT configuration containing the transform dimensions, direction and precomputed twiddle factors. † |
| `timedata` | `const: @kiss_fft_scalar` | Input real samples in the time/spatial domain. † |
| `freqdata` | `@kiss_fft_cpx` | Output complex spectrum of the real input transform. † |

```c
void KISS_FFT_API kiss_fftndr ( kiss_fftndr_cfg cfg , const kiss_fft_scalar * timedata , kiss_fft_cpx * freqdata )
```

**Native result:** `void`.

**Call shape [`kiss_fftndr`](../math.lm2#L40117):**

```lm2
math\transform\kissfft\kiss_fftndr(input_cfg input_timedata input_freqdata)
```

<details>
<summary>Details from the library documentation</summary>

If you don't care to allocate space, use mem = lenmem = NULL

</details>

**C implementation:** [kiss_fftndr.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.c&lang=en#line-74)

Source: [kiss_fftndr.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.h&lang=en#line-24) · [LMX adapter: math.lm2:40107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40107) · [kiss_fftndr.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.h&lang=en#line-31) · [LMX adapter: math.lm2:40107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40107)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_853c2de1df470a8e"></a>
## `kiss_fftndr_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dims` | `const: @int` | Array of transform lengths, one length for each of the ndims axes. † |
| `ndims` | `int` | Number of entries in `dims`. † |
| `inverse_fft` | `int` | Nonzero selects an inverse Fourier transform; zero selects the forward transform. † |
| `mem` | `@` | Optional caller-supplied storage for the transform configuration, used together with lenmem. † |
| `lenmem` | `@size_t` | Optional in/out configuration-buffer size in bytes: supplied capacity on entry and required/used size on return. † |

**LMX result type:** `kiss_fftndr_cfg`.

```c
kiss_fftndr_cfg KISS_FFT_API kiss_fftndr_alloc ( const int * dims , int ndims , int inverse_fft , void * mem , size_t * lenmem )
```

**Native result:** `kiss_fftndr_cfg`.

**Call shape [`kiss_fftndr_alloc`](../math.lm2#L39983):**

```lm2
math\transform\kissfft\kiss_fftndr_alloc(input_dims input_ndims input_inverse_fft input_mem input_lenmem)
```

**C implementation:** [kiss_fftndr.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.c&lang=en#line-30)

Source: [kiss_fftndr.h:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.h&lang=en#line-23) · [LMX adapter: math.lm2:39969](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39969)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_4214401cc8fa50ce"></a>
## `kiss_fftndri`

input timedata has dims[0] X dims[1] X ... X dims[ndims-1] scalar points output freqdata has dims[0] X dims[1] X ... X dims[ndims-1]/2+1 complex points

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cfg` | `kiss_fftndr_cfg` | Prepared FFT configuration containing the transform dimensions, direction and precomputed twiddle factors. † |
| `freqdata` | `const: @kiss_fft_cpx` | Input complex spectrum for the inverse real transform. † |
| `timedata` | `@kiss_fft_scalar` | Destination real samples reconstructed by the inverse transform. † |

```c
void KISS_FFT_API kiss_fftndri ( kiss_fftndr_cfg cfg , const kiss_fft_cpx * freqdata , kiss_fft_scalar * timedata )
```

**Native result:** `void`.

**Call shape [`kiss_fftndri`](../math.lm2#L40102):**

```lm2
math\transform\kissfft\kiss_fftndri(input_cfg input_freqdata input_timedata)
```

**C implementation:** [kiss_fftndr.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.c&lang=en#line-100)

Source: [kiss_fftndr.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.h&lang=en#line-35) · [LMX adapter: math.lm2:40091](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40091) · [kiss_fftndr.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.h&lang=en#line-40) · [LMX adapter: math.lm2:40091](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40091)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_a3e765d3dfc10e81"></a>
## `kiss_fftr`

nfft must be even

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cfg` | `kiss_fftr_cfg` | Prepared FFT configuration containing the transform dimensions, direction and precomputed twiddle factors. † |
| `timedata` | `const: @kiss_fft_scalar` | Input real samples in the time/spatial domain. † |
| `freqdata` | `@kiss_fft_cpx` | Output complex spectrum of the real input transform. † |

```c
void KISS_FFT_API kiss_fftr ( kiss_fftr_cfg cfg , const kiss_fft_scalar * timedata , kiss_fft_cpx * freqdata )
```

**Native result:** `void`.

**Call shape [`kiss_fftr`](../math.lm2#L40147):**

```lm2
math\transform\kissfft\kiss_fftr(input_cfg input_timedata input_freqdata)
```

<details>
<summary>Details from the library documentation</summary>

If you don't care to allocate space, use mem = lenmem = NULL

</details>

**C implementation:** [kiss_fftr.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.c&lang=en#line-63)

Source: [kiss_fftr.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.h&lang=en#line-30) · [LMX adapter: math.lm2:40137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40137) · [kiss_fftr.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.h&lang=en#line-37) · [LMX adapter: math.lm2:40137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40137)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)

<a id="scenario-kissfft-real-tone"></a>
**The frequency of a short real signal**

Eight samples [1,0,−1,0,1,0,−1,0] contain two cosine periods. A real fast Fourier transform converts them to five complex frequency coefficients. The inverse transform, divided by eight, restores the samples.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

KissfftRealTone:
    return: int
    run:
        [8]math\transform\kissfft\kiss_fft_scalar: input := [1.0, 0.0, -1.0, 0.0, 1.0, 0.0, -1.0, 0.0]
        [8]math\transform\kissfft\kiss_fft_scalar: restored
        [5]math\transform\kissfft\kiss_fft_cpx: spectrum
        math\transform\kissfft\kiss_fftr_cfg: forward := math\transform\kiss_fftr_alloc(8 0 0 0)
        math\transform\kissfft\kiss_fftr_cfg: inverse := math\transform\kiss_fftr_alloc(8 1 0 0)
        Standard\assert(forward != 0)
        Standard\assert(inverse != 0)
        math\transform\kiss_fftr(forward @input[0] @spectrum[0])
        int: k := 0
        while: k < 5
            float: expected := 0.0
            if: k = 2
                expected := 4.0
            Standard\assert(math\fabs(spectrum[k]\r - expected) < 1e-5)
            Standard\assert(math\fabs(spectrum[k]\i) < 1e-5)
            k := k + 1
        math\transform\kiss_fftri(inverse @spectrum[0] @restored[0])
        int: i := 0
        while: i < 8
            Standard\assert(math\fabs(restored[i] / 8.0 - input[i]) < 1e-5)
            i := i + 1
        Standard\free(inverse)
        Standard\free(forward)
        Standard\puts("bin 2 = 4; eight samples restored")
        return: 0
```

The only nonzero coefficient in the stored half-spectrum is bin 2 with value 4. Recovered samples match the input; both transform plans are released after use.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fkissfft-real-tone.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fkissfft-real-tone.lm3&lang=en&ref=main#line-1)


<a id="method-capi_1bd7eeaf6e1b9b01"></a>
## `kiss_fftr_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nfft` | `int` | Number of sample points in the one-dimensional Fourier transform. † |
| `inverse_fft` | `int` | Nonzero selects an inverse Fourier transform; zero selects the forward transform. † |
| `mem` | `@` | Optional caller-supplied storage for the transform configuration, used together with lenmem. † |
| `lenmem` | `@size_t` | Optional in/out configuration-buffer size in bytes: supplied capacity on entry and required/used size on return. † |

**LMX result type:** `kiss_fftr_cfg`.

```c
kiss_fftr_cfg KISS_FFT_API kiss_fftr_alloc ( int nfft , int inverse_fft , void * mem , size_t * lenmem )
```

**Native result:** `kiss_fftr_cfg`.

**Call shape [`kiss_fftr_alloc`](../math.lm2#L40017):**

```lm2
math\transform\kissfft\kiss_fftr_alloc(input_nfft input_inverse_fft input_mem input_lenmem)
```

**C implementation:** [kiss_fftr.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.c&lang=en#line-21)

Source: [kiss_fftr.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.h&lang=en#line-29) · [LMX adapter: math.lm2:40005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40005)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_f184bbf783bbdf1e"></a>
## `kiss_fftri`

input timedata has nfft scalar points output freqdata has nfft/2+1 complex points

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cfg` | `kiss_fftr_cfg` | Prepared FFT configuration containing the transform dimensions, direction and precomputed twiddle factors. † |
| `freqdata` | `const: @kiss_fft_cpx` | Input complex spectrum for the inverse real transform. † |
| `timedata` | `@kiss_fft_scalar` | Destination real samples reconstructed by the inverse transform. † |

```c
void KISS_FFT_API kiss_fftri ( kiss_fftr_cfg cfg , const kiss_fft_cpx * freqdata , kiss_fft_scalar * timedata )
```

**Native result:** `void`.

**Call shape [`kiss_fftri`](../math.lm2#L40132):**

```lm2
math\transform\kissfft\kiss_fftri(input_cfg input_freqdata input_timedata)
```

**C implementation:** [kiss_fftr.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.c&lang=en#line-119)

Source: [kiss_fftr.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.h&lang=en#line-38) · [LMX adapter: math.lm2:40122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40122) · [kiss_fftr.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.h&lang=en#line-43) · [LMX adapter: math.lm2:40122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40122)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)
