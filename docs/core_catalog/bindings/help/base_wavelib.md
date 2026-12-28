# base:wavelib — method reference

Pinned source version: `snapshot 2025-12-12`. License: BSD-3-Clause.

<a id="example"></a>
## LMX example · `getCWTScaleLength`

Estimate the grid size for a continuous wavelet transform of eight samples. Each scale describes the signal at one level of detail.

```lm2
ScalePositions:
    return: int
    run:
        int:
            samples := 8, scales := math.transform\wavelib\getCWTScaleLength(samples)
        return: scales * samples
```

The library suggests 4 scales. Eight positions at each scale make 32 grid positions.

[`getCWTScaleLength`](#method-capi_083f8084ae837c48)

## Practical examples

- [Haar decomposition and reconstruction](#scenario-more_science_haar_reconstruction)

## Function examples

[`cwt_free`](#worked-capi_bc0457d07f3f13ac) · [`getDWPTNodelength`](#worked-capi_4a1f3d25be4691a1)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_211e472aa0d2e50a"></a>
## `conv_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `int` | Length of the first input sequence to convolve. † |
| `L` | `int` | Length of the second input sequence to convolve. † |

**LMX result type:** `conv_object`.

```c
conv_object conv_init ( int N , int L )
```

**Native result:** `conv_object`.

**Call shape [`conv_init`](../math.lm2#L40077):**

```lm2
math.transform\wavelib\conv_init(input_N input_L)
```

**C implementation:** [conv.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fconv.c&lang=en#line-55)

Source: [wavelib.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-74) · [LMX adapter: math.lm2:40071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40071)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_d675fb6f8a0a8996"></a>
## `cwt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `cwt_object` | Continuous-wavelet state with mother wavelet, sampling interval, scales, periods, and complex coefficient storage. † |
| `inp` | `const: @double` | Input signal samples to decompose. † |

```c
void cwt ( cwt_object wt , const double * inp )
```

**Native result:** `void`.

**Call shape [`cwt`](../math.lm2#L40130):**

```lm2
math.transform\wavelib\cwt(input_wt input_inp)
```

**C implementation:** [wavelib.c:1569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1569)

Source: [wavelib.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-265) · [LMX adapter: math.lm2:40123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40123)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_bc0457d07f3f13ac"></a>
## `cwt_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `cwt_object` | Continuous-wavelet state with mother wavelet, sampling interval, scales, periods, and complex coefficient storage. † |

```c
void cwt_free ( cwt_object object )
```

**Native result:** `void`.

**Call shape [`cwt_free`](../math.lm2#L40048):**

```lm2
math.transform\wavelib\cwt_free(input_object)
```

<a id="worked-capi_bc0457d07f3f13ac"></a>
**LMX example · `cwt_free`**

Finish using the resource once, even when control reaches this code repeatedly.

```lm2
if: releasePending
    math.transform\wavelib\cwt_free(object)
    releasePending := 0
```

The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `cwt_free`.

**C implementation:** [wavelib.c:4280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4280)

Source: [wavelib.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-307) · [LMX adapter: math.lm2:40043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40043)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_de5b76bbc2a5a5df"></a>
## `cwt_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wave` | `const: @char` | Continuous mother-wavelet name, such as Morlet, Paul, or derivative of Gaussian. † |
| `param` | `double` | Mother-wavelet shape/order parameter; zero selects the implementation's family-specific default. † |
| `siglength` | `int` | Number of samples in the original signal. † |
| `dt` | `double` | Time interval between adjacent input samples, defining the scale units. † |
| `J` | `int` | Number of continuous-wavelet scales; a supplied vector must match the initialized transform. † |

**LMX result type:** `cwt_object`.

```c
cwt_object cwt_init ( const char * wave , double param , int siglength , double dt , int J )
```

**Native result:** `cwt_object`.

**Call shape [`cwt_init`](../math.lm2#L40118):**

```lm2
math.transform\wavelib\cwt_init(input_wave input_param input_siglength input_dt input_J)
```

**C implementation:** [wavelib.c:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-274)

Source: [wavelib.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-169) · [LMX adapter: math.lm2:40104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40104)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_a89e9ec527fed634"></a>
## `cwt_summary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `cwt_object` | Continuous-wavelet state with mother wavelet, sampling interval, scales, periods, and complex coefficient storage. † |

```c
void cwt_summary ( cwt_object wt )
```

**Native result:** `void`.

**Call shape [`cwt_summary`](../math.lm2#L40057):**

```lm2
math.transform\wavelib\cwt_summary(input_wt)
```

**C implementation:** [wavelib.c:4199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4199)

Source: [wavelib.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-295) · [LMX adapter: math.lm2:40052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40052)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_d610d69a996555e0"></a>
## `denoise`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `denoise_object` | Denoising settings containing signal length, wavelet/transform method, threshold rule, and noise-estimation policy. † |
| `signal` | `@double` | Noisy input signal samples. † |
| `denoised` | `@double` | Destination for the signal reconstructed after coefficient thresholding. † |

```c
void denoise ( denoise_object obj , double * signal , double * denoised )
```

**Native result:** `void`.

**Call form `denoise`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=en#line-37) · [LMX description: base_wavelib.lmx:51](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=en#line-51)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_9642732f986c3705"></a>
## `denoise_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `denoise_object` | Denoising settings containing signal length, wavelet/transform method, threshold rule, and noise-estimation policy. † |

```c
void denoise_free ( denoise_object object )
```

**Native result:** `void`.

**Call form `denoise_free`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=en#line-47) · [LMX description: base_wavelib.lmx:52](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=en#line-52)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_db1209f59b05c66c"></a>
## `denoise_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `length` | `int` | Number of samples in signals processed by this denoiser. † |
| `J` | `int` | Number of wavelet decomposition levels. † |
| `wname` | `const: @char` | Wavelet-family name selecting its analysis and reconstruction filters. † |

**LMX result type:** `denoise_object`.

```c
denoise_object denoise_init ( int length , int J , const char * wname )
```

**Native result:** `denoise_object`.

**Call form `denoise_init`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=en#line-15) · [LMX description: base_wavelib.lmx:53](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=en#line-53)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_f6555ebbfb3adab5"></a>
## `dispWT2Coeffs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `A` | `@double` | Row-major coefficient matrix to display. † |
| `row` | `int` | Number of matrix rows. † |
| `col` | `int` | Number of matrix columns. † |

```c
void dispWT2Coeffs ( double * A , int row , int col )
```

**Native result:** `void`.

**Call shape [`dispWT2Coeffs`](../math.lm2#L40200):**

```lm2
math.transform\wavelib\dispWT2Coeffs(input_A input_row input_col)
```

**C implementation:** [wavelib.c:4047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4047)

Source: [wavelib.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-285) · [LMX adapter: math.lm2:40193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40193)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_43f032a6b968a7fa"></a>
## `dwpt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wpt_object` | Wavelet-packet state with entropy selection, best-basis costs, node indices, and packet coefficients. † |
| `inp` | `const: @double` | Input signal samples to decompose. † |

```c
void dwpt ( wpt_object wt , const double * inp )
```

**Native result:** `void`.

**Call shape [`dwpt`](../math.lm2#L40299):**

```lm2
math.transform\wavelib\dwpt(input_wt input_inp)
```

**C implementation:** [wavelib.c:1150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1150)

Source: [wavelib.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-223) · [LMX adapter: math.lm2:40292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40292)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_895eada2929b4390"></a>
## `dwt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt_object` | One-dimensional wavelet transform state with filter bank, signal length, levels, boundary mode, coefficient lengths, and coefficient storage. † |
| `inp` | `const: @double` | Input signal samples to decompose. † |

```c
void dwt ( wt_object wt , const double * inp )
```

**Native result:** `void`.

**Call shape [`dwt`](../math.lm2#L40468):**

```lm2
math.transform\wavelib\dwt(input_wt input_inp)
```

**C implementation:** [wavelib.c:728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-728)

Source: [wavelib.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-215) · [LMX adapter: math.lm2:40461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40461)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)

<a id="scenario-more_science_haar_reconstruction"></a>
**Haar decomposition and reconstruction**

Decompose eight samples [1,…,8] for one level with the Haar wavelet. Its coefficients separate local averages from changes between neighboring samples.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

HaarReconstruction:
    return: int
    run:
        [8]double:
            input := [1, 2, 3, 4, 5, 6, 7, 8]
            output
        wave :math.transform\wavelib\wave_object math.transform\wave_init("haar")
        standard.assert(wave != 0)
        transform :math.transform\wavelib\wt_object math.transform\wt_init(wave "dwt" 8 1)
        standard.assert(transform != 0)
        math.transform\dwt(transform @input[0])
        math.transform\idwt(transform @output[0])
        i :int 0
        while: i < 8
            standard.assert(math.fabs(output[i] - input[i]) < 1e-12)
            i := i + 1
        math.transform\wt_free(transform)
        math.transform\wave_free(wave)
        standard.puts("Haar reconstruction = [1, 2, 3, 4, 5, 6, 7, 8]")
        return: 0
```

The inverse transform restores all eight values with absolute error below 10⁻¹². Free the transform object, then the wavelet, after checking.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_haar_reconstruction.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_haar_reconstruction.lm3&lang=en&ref=main#line-1)


<a id="method-capi_91055192f2ec3460"></a>
## `dwt2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt2_object` | Two-dimensional transform settings containing input rows/columns, levels, filters, and subband offsets/dimensions. † |
| `inp` | `@double` | Row-major input matrix of signal/image samples. † |

**LMX result type:** `@double`.

```c
double * dwt2 ( wt2_object wt , double * inp )
```

**Native result:** `double *`.

**Call shape [`dwt2`](../math.lm2#L40366):**

```lm2
math.transform\wavelib\dwt2(input_wt input_inp)
```

**C implementation:** [wavelib.c:3362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3362)

Source: [wavelib.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-271) · [LMX adapter: math.lm2:40358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40358)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_f17cead4809255ae"></a>
## `fft_init`

hsfft.c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `int` | Number of samples in the planned Fourier transform. † |
| `sgn` | `int` | Sign selector controlling forward or inverse Fourier-transform phase. † |

**LMX result type:** `fft_object`.

```c
fft_object fft_init ( int N , int sgn )
```

**Native result:** `fft_object`.

**Call shape [`fft_init`](../math.lm2#L40088):**

```lm2
math.transform\wavelib\fft_init(input_N input_sgn)
```

<details>
<summary>Details from the library documentation</summary>

Created on: Apr 14, 2013
Author: Rafat Hussain

</details>

**C implementation:** [hsfft.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fhsfft.c&lang=en#line-11)

Source: [hsfft.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fhsfft.c&lang=en#line-1) · [wavelib.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-52) · [LMX adapter: math.lm2:40081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40081)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_f9816f5992956126"></a>
## `fft_real_init`

real.c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `int` | Number of samples in the planned Fourier transform. † |
| `sgn` | `int` | Sign selector controlling forward or inverse Fourier-transform phase. † |

**LMX result type:** `fft_real_object`.

```c
fft_real_object fft_real_init ( int N , int sgn )
```

**Native result:** `fft_real_object`.

**Call shape [`fft_real_init`](../math.lm2#L40099):**

```lm2
math.transform\wavelib\fft_real_init(input_N input_sgn)
```

<details>
<summary>Details from the library documentation</summary>

Created on: Apr 20, 2013
Author: Rafat Hussain

</details>

**C implementation:** [real.c:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Freal.c&lang=en#line-10)

Source: [real.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Freal.c&lang=en#line-1) · [wavelib.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-65) · [LMX adapter: math.lm2:40092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40092)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_083f8084ae837c48"></a>
## `getCWTScaleLength`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `int` | Number of input signal samples. † |

**LMX result type:** `int`.

```c
int getCWTScaleLength ( int N )
```

**Native result:** `int`.

**LMX example:**

```lm2
math.transform\wavelib\getCWTScaleLength(8)
```

Expected result — `4`.

**Call shape [`getCWTScaleLength`](../math.lm2#L40067):**

```lm2
math.transform\wavelib\getCWTScaleLength(input_N)
```

**C implementation:** [wavelib.c:1506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1506)

Source: [wavelib.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-269) · [LMX adapter: math.lm2:40062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40062)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_e570752fc1ab069e"></a>
## `getDWPTCoeffs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wpt_object` | Wavelet-packet state with entropy selection, best-basis costs, node indices, and packet coefficients. † |
| `X` | `int` | Decomposition level selecting a row of the packet/tree hierarchy. † |
| `Y` | `int` | Zero-based node index within decomposition level X. † |
| `coeffs` | `@double` | Destination for coefficients of the selected tree node. † |
| `N` | `int` | Number of coefficients copied from the selected node. † |

```c
void getDWPTCoeffs ( wpt_object wt , int X , int Y , double * coeffs , int N )
```

**Native result:** `void`.

**Call shape [`getDWPTCoeffs`](../math.lm2#L40329):**

```lm2
math.transform\wavelib\getDWPTCoeffs(input_wt input_X input_Y input_coeffs input_N)
```

**C implementation:** [wavelib.c:1455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1455)

Source: [wavelib.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-257) · [LMX adapter: math.lm2:40317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40317)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_4a1f3d25be4691a1"></a>
## `getDWPTNodelength`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wpt_object` | Wavelet-packet state with entropy selection, best-basis costs, node indices, and packet coefficients. † |
| `X` | `int` | Decomposition level selecting a row of the packet/tree hierarchy. † |

**LMX result type:** `int`.

```c
int getDWPTNodelength ( wpt_object wt , int X )
```

**Native result:** `int`.

**Call shape [`getDWPTNodelength`](../math.lm2#L40312):**

```lm2
math.transform\wavelib\getDWPTNodelength(input_wt input_X)
```

<a id="worked-capi_4a1f3d25be4691a1"></a>
**LMX example · `getDWPTNodelength`**

Compare the result of `getDWPTNodelength` with a threshold of 16, including the boundary.

```lm2
int:
    measured := math.transform\wavelib\getDWPTNodelength(wt X)
    atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [wavelib.c:1400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1400)

Source: [wavelib.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-255) · [LMX adapter: math.lm2:40304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40304)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_0c1d0e18a62c03e8"></a>
## `getDWTRecCoeff`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `coeff` | `@double` | Approximation or detail coefficients for the selected reconstruction level. † |
| `length` | `@int` | Per-level coefficient-length vector from the wavelet decomposition. † |
| `ctype` | `const: @char` | Coefficient kind: appx for approximation or det for detail reconstruction. † |
| `ext` | `const: @char` | Boundary extension mode: periodic (per) or symmetric (sym). † |
| `level` | `int` | Decomposition level whose coefficients are reconstructed or accessed. † |
| `J` | `int` | Number of wavelet decomposition levels. † |
| `lpr` | `@double` | Low-pass reconstruction-filter coefficients. † |
| `hpr` | `@double` | High-pass reconstruction-filter coefficients. † |
| `lf` | `int` | Number of coefficients in the reconstruction filters. † |
| `siglength` | `int` | Number of samples in the original signal. † |
| `reccoeff` | `@double` | Destination for the reconstructed signal component. † |

```c
void getDWTRecCoeff ( double * coeff , int * length , const char * ctype , const char * ext , int level , int J , double * lpr , double * hpr , int lf , int siglength , double * reccoeff )
```

**Native result:** `void`.

**Call form `getDWTRecCoeff`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=en#line-49) · [LMX description: base_wavelib.lmx:63](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=en#line-63)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_868cb5a788edd286"></a>
## `getDWTmra`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt_object` | One-dimensional wavelet transform state with filter bank, signal length, levels, boundary mode, coefficient lengths, and coefficient storage. † |
| `wavecoeffs` | `@double` | Compatibility argument unused by the retained implementation; reconstruction reads coefficients from wt->output. † |

**LMX result type:** `@double`.

```c
double * getDWTmra ( wt_object wt , double * wavecoeffs )
```

**Native result:** `double *`.

**Call shape [`getDWTmra`](../math.lm2#L40525):**

```lm2
math.transform\wavelib\getDWTmra(input_wt input_wavecoeffs)
```

**C implementation:** [wavelib.c:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-986)

Source: [wavelib.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-219) · [LMX adapter: math.lm2:40516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40516) · [wavelib.c:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-986) · [wavelib.c:2468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-2468) · [wavelib.c:2943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-2943)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_4e368fa64c89e437"></a>
## `getMODWTmra`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt_object` | One-dimensional wavelet transform state with filter bank, signal length, levels, boundary mode, coefficient lengths, and coefficient storage. † |
| `wavecoeffs` | `@double` | Compatibility argument unused by the retained implementation; reconstruction reads coefficients from wt->output. † |

**LMX result type:** `@double`.

```c
double * getMODWTmra ( wt_object wt , double * wavecoeffs )
```

**Native result:** `double *`.

**Call shape [`getMODWTmra`](../math.lm2#L40533):**

```lm2
math.transform\wavelib\getMODWTmra(input_wt input_wavecoeffs)
```

**C implementation:** [wavelib.c:2943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-2943)

Source: [wavelib.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-237) · [LMX adapter: math.lm2:40516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40516) · [wavelib.c:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-986) · [wavelib.c:2468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-2468) · [wavelib.c:2943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-2943)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_b2f5e120252935c9"></a>
## `getSWTmra`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt_object` | One-dimensional wavelet transform state with filter bank, signal length, levels, boundary mode, coefficient lengths, and coefficient storage. † |
| `wavecoeffs` | `@double` | Compatibility argument unused by the retained implementation; reconstruction reads coefficients from wt->output. † |

**LMX result type:** `@double`.

```c
double * getSWTmra ( wt_object wt , double * wavecoeffs )
```

**Native result:** `double *`.

**Call shape [`getSWTmra`](../math.lm2#L40541):**

```lm2
math.transform\wavelib\getSWTmra(input_wt input_wavecoeffs)
```

**C implementation:** [wavelib.c:2468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-2468)

Source: [wavelib.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-231) · [LMX adapter: math.lm2:40516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40516) · [wavelib.c:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-986) · [wavelib.c:2468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-2468) · [wavelib.c:2943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-2943)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_7decb97f79f1ddb0"></a>
## `getWT2Coeffs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt2_object` | Two-dimensional transform settings containing input rows/columns, levels, filters, and subband offsets/dimensions. † |
| `wcoeffs` | `@double` | Complete coefficient storage from the two-dimensional transform. † |
| `level` | `int` | Decomposition level whose coefficients are reconstructed or accessed. † |
| `type` | `@char` | Subband selector A, H, V, or D for approximation or directional details. † |
| `rows` | `@int` | Receives the number of rows in the selected subband. † |
| `cols` | `@int` | Receives the number of columns in the selected subband. † |

**LMX result type:** `@double`.

```c
double * getWT2Coeffs ( wt2_object wt , double * wcoeffs , int level , char * type , int * rows , int * cols )
```

**Native result:** `double *`.

**Call shape [`getWT2Coeffs`](../math.lm2#L40400):**

```lm2
math.transform\wavelib\getWT2Coeffs(input_wt input_wcoeffs input_level input_type input_rows input_cols)
```

**C implementation:** [wavelib.c:4001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4001)

Source: [wavelib.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-283) · [LMX adapter: math.lm2:40385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40385)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_60ebd134b37cc450"></a>
## `getWTREECoeffs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wtree_object` | Wavelet-tree state containing per-level node lengths and the complete decomposition coefficient tree. † |
| `X` | `int` | Decomposition level selecting a row of the packet/tree hierarchy. † |
| `Y` | `int` | Zero-based node index within decomposition level X. † |
| `coeffs` | `@double` | Destination for coefficients of the selected tree node. † |
| `N` | `int` | Number of coefficients copied from the selected node. † |

```c
void getWTREECoeffs ( wtree_object wt , int X , int Y , double * coeffs , int N )
```

**Native result:** `void`.

**Call shape [`getWTREECoeffs`](../math.lm2#L40595):**

```lm2
math.transform\wavelib\getWTREECoeffs(input_wt input_X input_Y input_coeffs input_N)
```

**C implementation:** [wavelib.c:1416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1416)

Source: [wavelib.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-253) · [LMX adapter: math.lm2:40583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40583)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_beeaeb65e382cfa3"></a>
## `getWTREENodelength`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wtree_object` | Wavelet-tree state containing per-level node lengths and the complete decomposition coefficient tree. † |
| `X` | `int` | Decomposition level selecting a row of the packet/tree hierarchy. † |

**LMX result type:** `int`.

```c
int getWTREENodelength ( wtree_object wt , int X )
```

**Native result:** `int`.

**Call shape [`getWTREENodelength`](../math.lm2#L40578):**

```lm2
math.transform\wavelib\getWTREENodelength(input_wt input_X)
```

**C implementation:** [wavelib.c:1384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1384)

Source: [wavelib.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-251) · [LMX adapter: math.lm2:40570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40570)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_d6cd8b2ded2a6820"></a>
## `icwt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `cwt_object` | Continuous-wavelet state with mother wavelet, sampling interval, scales, periods, and complex coefficient storage. † |
| `cwtop` | `@double` | Destination for the reconstructed time-domain signal. † |

```c
void icwt ( cwt_object wt , double * cwtop )
```

**Native result:** `void`.

**Call shape [`icwt`](../math.lm2#L40188):**

```lm2
math.transform\wavelib\icwt(input_wt input_cwtop)
```

**C implementation:** [wavelib.c:1601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1601)

Source: [wavelib.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-267) · [LMX adapter: math.lm2:40181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40181)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_9db07e5a0b125fec"></a>
## `idwpt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wpt_object` | Wavelet-packet state with entropy selection, best-basis costs, node indices, and packet coefficients. † |
| `dwtop` | `@double` | Destination for the reconstructed time-domain signal. † |

```c
void idwpt ( wpt_object wt , double * dwtop )
```

**Native result:** `void`.

**Call shape [`idwpt`](../math.lm2#L40341):**

```lm2
math.transform\wavelib\idwpt(input_wt input_dwtop)
```

**C implementation:** [wavelib.c:1894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1894)

Source: [wavelib.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-225) · [LMX adapter: math.lm2:40334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40334)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_5279029d14eeb6b2"></a>
## `idwt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt_object` | One-dimensional wavelet transform state with filter bank, signal length, levels, boundary mode, coefficient lengths, and coefficient storage. † |
| `dwtop` | `@double` | Destination for the reconstructed time-domain signal. † |

```c
void idwt ( wt_object wt , double * dwtop )
```

**Native result:** `void`.

**Call shape [`idwt`](../math.lm2#L40494):**

```lm2
math.transform\wavelib\idwt(input_wt input_dwtop)
```

**C implementation:** [wavelib.c:1677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1677)

Source: [wavelib.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-217) · [LMX adapter: math.lm2:40487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40487)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_f4b9fc531a026ab8"></a>
## `idwt2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt2_object` | Two-dimensional transform settings containing input rows/columns, levels, filters, and subband offsets/dimensions. † |
| `wavecoeff` | `@double` | Wavelet subband coefficients to reconstruct using the transform layout. † |
| `oup` | `@double` | Destination for the reconstructed row-major matrix. † |

```c
void idwt2 ( wt2_object wt , double * wavecoeff , double * oup )
```

**Native result:** `void`.

**Call shape [`idwt2`](../math.lm2#L40413):**

```lm2
math.transform\wavelib\idwt2(input_wt input_wavecoeff input_oup)
```

**C implementation:** [wavelib.c:3509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3509)

Source: [wavelib.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-273) · [LMX adapter: math.lm2:40405](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40405)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_a8e56604ba74221f"></a>
## `imodwt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt_object` | One-dimensional wavelet transform state with filter bank, signal length, levels, boundary mode, coefficient lengths, and coefficient storage. † |
| `dwtop` | `@double` | Destination for the reconstructed time-domain signal. † |

```c
void imodwt ( wt_object wt , double * dwtop )
```

**Native result:** `void`.

**Call shape [`imodwt`](../math.lm2#L40501):**

```lm2
math.transform\wavelib\imodwt(input_wt input_dwtop)
```

**C implementation:** [wavelib.c:3250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3250)

Source: [wavelib.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-235) · [LMX adapter: math.lm2:40487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40487)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_eb8b5adcab67359f"></a>
## `imodwt2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt2_object` | Two-dimensional transform settings containing input rows/columns, levels, filters, and subband offsets/dimensions. † |
| `wavecoeff` | `@double` | Wavelet subband coefficients to reconstruct using the transform layout. † |
| `oup` | `@double` | Destination for the reconstructed row-major matrix. † |

```c
void imodwt2 ( wt2_object wt , double * wavecoeff , double * oup )
```

**Native result:** `void`.

**Call shape [`imodwt2`](../math.lm2#L40421):**

```lm2
math.transform\wavelib\imodwt2(input_wt input_wavecoeff input_oup)
```

**C implementation:** [wavelib.c:3940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3940)

Source: [wavelib.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-281) · [LMX adapter: math.lm2:40405](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40405)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_d5e7efd9b40849da"></a>
## `iswt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt_object` | One-dimensional wavelet transform state with filter bank, signal length, levels, boundary mode, coefficient lengths, and coefficient storage. † |
| `swtop` | `@double` | Destination for the reconstructed time-domain signal. † |

```c
void iswt ( wt_object wt , double * swtop )
```

**Native result:** `void`.

**Call shape [`iswt`](../math.lm2#L40512):**

```lm2
math.transform\wavelib\iswt(input_wt input_swtop)
```

**C implementation:** [wavelib.c:2490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-2490)

Source: [wavelib.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-229) · [LMX adapter: math.lm2:40505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40505)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_5f9fa70e79c28176"></a>
## `iswt2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt2_object` | Two-dimensional transform settings containing input rows/columns, levels, filters, and subband offsets/dimensions. † |
| `wavecoeffs` | `@double` | Wavelet subband coefficients to reconstruct using the transform layout. † |
| `oup` | `@double` | Destination for the reconstructed row-major matrix. † |

```c
void iswt2 ( wt2_object wt , double * wavecoeffs , double * oup )
```

**Native result:** `void`.

**Call shape [`iswt2`](../math.lm2#L40433):**

```lm2
math.transform\wavelib\iswt2(input_wt input_wavecoeffs input_oup)
```

**C implementation:** [wavelib.c:3764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3764)

Source: [wavelib.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-277) · [LMX adapter: math.lm2:40425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40425)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_953e0b2b1aed8f89"></a>
## `mad`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@double` | Sample values used to estimate median absolute deviation. † |
| `N` | `int` | Number of input signal samples. † |

**LMX result type:** `double`.

```c
double mad ( double * x , int N )
```

**Native result:** `double`.

**Call form `mad`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=en#line-52) · [LMX description: base_wavelib.lmx:78](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=en#line-78)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_4cbfdb077a9212a6"></a>
## `modwt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt_object` | One-dimensional wavelet transform state with filter bank, signal length, levels, boundary mode, coefficient lengths, and coefficient storage. † |
| `inp` | `const: @double` | Input signal samples to decompose. † |

```c
void modwt ( wt_object wt , const double * inp )
```

**Native result:** `void`.

**Call shape [`modwt`](../math.lm2#L40475):**

```lm2
math.transform\wavelib\modwt(input_wt input_inp)
```

**C implementation:** [wavelib.c:2852](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-2852)

Source: [wavelib.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-233) · [LMX adapter: math.lm2:40461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40461)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_93500a763908665b"></a>
## `modwt2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt2_object` | Two-dimensional transform settings containing input rows/columns, levels, filters, and subband offsets/dimensions. † |
| `inp` | `@double` | Row-major input matrix of signal/image samples. † |

**LMX result type:** `@double`.

```c
double * modwt2 ( wt2_object wt , double * inp )
```

**Native result:** `double *`.

**Call shape [`modwt2`](../math.lm2#L40373):**

```lm2
math.transform\wavelib\modwt2(input_wt input_inp)
```

**C implementation:** [wavelib.c:3852](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3852)

Source: [wavelib.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-279) · [LMX adapter: math.lm2:40358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40358)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_b0e045fa22c4dbad"></a>
## `modwtshrink`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `signal` | `@double` | Noisy input signal samples. † |
| `N` | `int` | Number of input signal samples. † |
| `J` | `int` | Number of wavelet decomposition levels. † |
| `wname` | `const: @char` | Wavelet-family name selecting its analysis and reconstruction filters. † |
| `cmethod` | `const: @char` | Convolution implementation selected as direct or FFT. † |
| `ext` | `const: @char` | Boundary extension mode: periodic (per) or symmetric (sym). † |
| `thresh` | `const: @char` | Soft or hard thresholding rule for wavelet coefficients. † |
| `denoised` | `@double` | Destination for the signal reconstructed after coefficient thresholding. † |

```c
void modwtshrink ( double * signal , int N , int J , const char * wname , const char * cmethod , const char * ext , const char * thresh , double * denoised )
```

**Native result:** `void`.

**Call form `modwtshrink`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=en#line-35) · [LMX description: base_wavelib.lmx:81](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=en#line-81)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_6480121d76a261bc"></a>
## `setCWTPadding`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `cwt_object` | Continuous-wavelet state with mother wavelet, sampling interval, scales, periods, and complex coefficient storage. † |
| `pad` | `int` | Enable or disable padding of the signal for continuous-wavelet processing. † |

```c
void setCWTPadding ( cwt_object wt , int pad )
```

**Native result:** `void`.

**Call shape [`setCWTPadding`](../math.lm2#L40176):**

```lm2
math.transform\wavelib\setCWTPadding(input_wt input_pad)
```

**C implementation:** [wavelib.c:1560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1560)

Source: [wavelib.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-263) · [LMX adapter: math.lm2:40169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40169)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_2b8053aa691877ca"></a>
## `setCWTScaleVector`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `cwt_object` | Continuous-wavelet state with mother wavelet, sampling interval, scales, periods, and complex coefficient storage. † |
| `scale` | `const: @double` | Explicit list of continuous-wavelet scales. † |
| `J` | `int` | Number of continuous-wavelet scales; a supplied vector must match the initialized transform. † |
| `s0` | `double` | Initial/smallest scale associated with the scale grid. † |
| `dj` | `double` | Spacing parameter of the linear or power scale grid. † |

```c
void setCWTScaleVector ( cwt_object wt , const double * scale , int J , double s0 , double dj )
```

**Native result:** `void`.

**Call shape [`setCWTScaleVector`](../math.lm2#L40147):**

```lm2
math.transform\wavelib\setCWTScaleVector(input_wt input_scale input_J input_s0 input_dj)
```

**C implementation:** [wavelib.c:1544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1544)

Source: [wavelib.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-261) · [LMX adapter: math.lm2:40135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40135)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_4fc875d5f0ca72b6"></a>
## `setCWTScales`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `cwt_object` | Continuous-wavelet state with mother wavelet, sampling interval, scales, periods, and complex coefficient storage. † |
| `s0` | `double` | Initial/smallest scale associated with the scale grid. † |
| `dj` | `double` | Spacing parameter of the linear or power scale grid. † |
| `type` | `const: @char` | Linear or power-law scale-grid selector. † |
| `power` | `int` | Exponential base used by the power scale grid. † |

```c
void setCWTScales ( cwt_object wt , double s0 , double dj , const char * type , int power )
```

**Native result:** `void`.

**Call shape [`setCWTScales`](../math.lm2#L40164):**

```lm2
math.transform\wavelib\setCWTScales(input_wt input_s0 input_dj input_type input_power)
```

**C implementation:** [wavelib.c:1518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1518)

Source: [wavelib.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-259) · [LMX adapter: math.lm2:40152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40152)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_a065b04b72bbe16a"></a>
## `setDWPTEntropy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wpt_object` | Wavelet-packet state with entropy selection, best-basis costs, node indices, and packet coefficients. † |
| `entropy` | `const: @char` | Best-basis cost selector such as Shannon entropy, threshold, norm, or log-energy. † |
| `eparam` | `double` | Threshold or norm parameter used by the selected packet cost; unused for parameter-free cost types. † |

```c
void setDWPTEntropy ( wpt_object wt , const char * entropy , double eparam )
```

**Native result:** `void`.

**Call shape [`setDWPTEntropy`](../math.lm2#L40287):**

```lm2
math.transform\wavelib\setDWPTEntropy(input_wt input_entropy input_eparam)
```

**C implementation:** [wavelib.c:3328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3328)

Source: [wavelib.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-247) · [LMX adapter: math.lm2:40277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40277)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_4c62ac78d2aa3162"></a>
## `setDWPTExtension`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wpt_object` | Wavelet-packet state with entropy selection, best-basis costs, node indices, and packet coefficients. † |
| `extension` | `const: @char` | Boundary extension mode: periodic (per) or symmetric (sym). † |

```c
void setDWPTExtension ( wpt_object wt , const char * extension )
```

**Native result:** `void`.

**Call shape [`setDWPTExtension`](../math.lm2#L40272):**

```lm2
math.transform\wavelib\setDWPTExtension(input_wt input_extension)
```

**C implementation:** [wavelib.c:3290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3290)

Source: [wavelib.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-243) · [LMX adapter: math.lm2:40265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40265)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_a96fe56d3993c3d2"></a>
## `setDWT2Extension`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt2_object` | Two-dimensional transform settings containing input rows/columns, levels, filters, and subband offsets/dimensions. † |
| `extension` | `const: @char` | Boundary extension mode: periodic (per) or symmetric (sym). † |

```c
void setDWT2Extension ( wt2_object wt , const char * extension )
```

**Native result:** `void`.

**Call shape [`setDWT2Extension`](../math.lm2#L40353):**

```lm2
math.transform\wavelib\setDWT2Extension(input_wt input_extension)
```

**C implementation:** [wavelib.c:3303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3303)

Source: [wavelib.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-245) · [LMX adapter: math.lm2:40346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40346)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_b82e62778c552dbe"></a>
## `setDWTExtension`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt_object` | One-dimensional wavelet transform state with filter bank, signal length, levels, boundary mode, coefficient lengths, and coefficient storage. † |
| `extension` | `const: @char` | Boundary extension mode: periodic (per) or symmetric (sym). † |

```c
void setDWTExtension ( wt_object wt , const char * extension )
```

**Native result:** `void`.

**Call shape [`setDWTExtension`](../math.lm2#L40456):**

```lm2
math.transform\wavelib\setDWTExtension(input_wt input_extension)
```

**C implementation:** [wavelib.c:3264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3264)

Source: [wavelib.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-239) · [LMX adapter: math.lm2:40449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40449)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_48c76368f5cc260a"></a>
## `setDenoiseMethod`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `denoise_object` | Denoising settings containing signal length, wavelet/transform method, threshold rule, and noise-estimation policy. † |
| `dmethod` | `const: @char` | Wavelet denoising algorithm, such as sureshrink or visushrink. † |

```c
void setDenoiseMethod ( denoise_object obj , const char * dmethod )
```

**Native result:** `void`.

**Call form `setDenoiseMethod`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=en#line-39) · [LMX description: base_wavelib.lmx:89](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=en#line-89)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_91b5dfa30ee38f07"></a>
## `setDenoiseParameters`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `denoise_object` | Denoising settings containing signal length, wavelet/transform method, threshold rule, and noise-estimation policy. † |
| `thresh` | `const: @char` | Soft or hard thresholding rule for wavelet coefficients. † |
| `level` | `const: @char` | Noise-estimation policy using the first level or all decomposition levels. † |

```c
void setDenoiseParameters ( denoise_object obj , const char * thresh , const char * level )
```

**Native result:** `void`.

**Call form `setDenoiseParameters`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=en#line-45) · [LMX description: base_wavelib.lmx:90](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=en#line-90)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_4c3dca67b4a11b16"></a>
## `setDenoiseWTExtension`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `denoise_object` | Denoising settings containing signal length, wavelet/transform method, threshold rule, and noise-estimation policy. † |
| `extension` | `const: @char` | Boundary extension mode: periodic (per) or symmetric (sym). † |

```c
void setDenoiseWTExtension ( denoise_object obj , const char * extension )
```

**Native result:** `void`.

**Call form `setDenoiseWTExtension`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=en#line-43) · [LMX description: base_wavelib.lmx:91](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=en#line-91)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_4590f3bda001078f"></a>
## `setDenoiseWTMethod`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `denoise_object` | Denoising settings containing signal length, wavelet/transform method, threshold rule, and noise-estimation policy. † |
| `wmethod` | `const: @char` | Wavelet transform variant such as DWT, SWT, or MODWT as supported by this operation. † |

```c
void setDenoiseWTMethod ( denoise_object obj , const char * wmethod )
```

**Native result:** `void`.

**Call form `setDenoiseWTMethod`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=en#line-41) · [LMX description: base_wavelib.lmx:92](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=en#line-92)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_e417438a54aed4ef"></a>
## `setWTConv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt_object` | One-dimensional wavelet transform state with filter bank, signal length, levels, boundary mode, coefficient lengths, and coefficient storage. † |
| `cmethod` | `const: @char` | Convolution implementation selected as direct or FFT. † |

```c
void setWTConv ( wt_object wt , const char * cmethod )
```

**Native result:** `void`.

**Call shape [`setWTConv`](../math.lm2#L40445):**

```lm2
math.transform\wavelib\setWTConv(input_wt input_cmethod)
```

**C implementation:** [wavelib.c:3349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3349)

Source: [wavelib.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-249) · [LMX adapter: math.lm2:40438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40438)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_d7beeea8e21e2cf4"></a>
## `setWTREEExtension`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wtree_object` | Wavelet-tree state containing per-level node lengths and the complete decomposition coefficient tree. † |
| `extension` | `const: @char` | Boundary extension mode: periodic (per) or symmetric (sym). † |

```c
void setWTREEExtension ( wtree_object wt , const char * extension )
```

**Native result:** `void`.

**Call shape [`setWTREEExtension`](../math.lm2#L40553):**

```lm2
math.transform\wavelib\setWTREEExtension(input_wt input_extension)
```

**C implementation:** [wavelib.c:3277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3277)

Source: [wavelib.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-241) · [LMX adapter: math.lm2:40546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40546)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_b628ba5f93808aad"></a>
## `sureshrink`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `signal` | `@double` | Noisy input signal samples. † |
| `N` | `int` | Number of input signal samples. † |
| `J` | `int` | Number of wavelet decomposition levels. † |
| `wname` | `const: @char` | Wavelet-family name selecting its analysis and reconstruction filters. † |
| `method` | `const: @char` | Wavelet transform variant such as DWT, SWT, or MODWT as supported by this operation. † |
| `ext` | `const: @char` | Boundary extension mode: periodic (per) or symmetric (sym). † |
| `thresh` | `const: @char` | Soft or hard thresholding rule for wavelet coefficients. † |
| `level` | `const: @char` | Noise-estimation policy using the first level or all decomposition levels. † |
| `denoised` | `@double` | Destination for the signal reconstructed after coefficient thresholding. † |

```c
void sureshrink ( double * signal , int N , int J , const char * wname , const char * method , const char * ext , const char * thresh , const char * level , double * denoised )
```

**Native result:** `void`.

**Call form `sureshrink`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=en#line-33) · [LMX description: base_wavelib.lmx:95](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=en#line-95)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_b772e5a05fcfeb27"></a>
## `swt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt_object` | One-dimensional wavelet transform state with filter bank, signal length, levels, boundary mode, coefficient lengths, and coefficient storage. † |
| `inp` | `const: @double` | Input signal samples to decompose. † |

```c
void swt ( wt_object wt , const double * inp )
```

**Native result:** `void`.

**Call shape [`swt`](../math.lm2#L40482):**

```lm2
math.transform\wavelib\swt(input_wt input_inp)
```

**C implementation:** [wavelib.c:2311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-2311)

Source: [wavelib.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-227) · [LMX adapter: math.lm2:40461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40461)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_9c91e9acabef4a4c"></a>
## `swt2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt2_object` | Two-dimensional transform settings containing input rows/columns, levels, filters, and subband offsets/dimensions. † |
| `inp` | `@double` | Row-major input matrix of signal/image samples. † |

**LMX result type:** `@double`.

```c
double * swt2 ( wt2_object wt , double * inp )
```

**Native result:** `double *`.

**Call shape [`swt2`](../math.lm2#L40380):**

```lm2
math.transform\wavelib\swt2(input_wt input_inp)
```

**C implementation:** [wavelib.c:3684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3684)

Source: [wavelib.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-275) · [LMX adapter: math.lm2:40358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40358)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_70adcb569b4fe9bf"></a>
## `visushrink`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `signal` | `@double` | Noisy input signal samples. † |
| `N` | `int` | Number of input signal samples. † |
| `J` | `int` | Number of wavelet decomposition levels. † |
| `wname` | `const: @char` | Wavelet-family name selecting its analysis and reconstruction filters. † |
| `method` | `const: @char` | Wavelet transform variant such as DWT, SWT, or MODWT as supported by this operation. † |
| `ext` | `const: @char` | Boundary extension mode: periodic (per) or symmetric (sym). † |
| `thresh` | `const: @char` | Soft or hard thresholding rule for wavelet coefficients. † |
| `level` | `const: @char` | Noise-estimation policy using the first level or all decomposition levels. † |
| `denoised` | `@double` | Destination for the signal reconstructed after coefficient thresholding. † |

```c
void visushrink ( double * signal , int N , int J , const char * wname , const char * method , const char * ext , const char * thresh , const char * level , double * denoised )
```

**Native result:** `void`.

**Call form `visushrink`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [wauxlib.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=en#line-31) · [LMX description: base_wavelib.lmx:98](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=en#line-98)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_a03d2a1a7379fb65"></a>
## `wave_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `wave_object` | Wavelet filter bank containing decomposition/reconstruction low-pass and high-pass coefficients and lengths. † |

```c
void wave_free ( wave_object object )
```

**Native result:** `void`.

**Call shape [`wave_free`](../math.lm2#L40614):**

```lm2
math.transform\wavelib\wave_free(input_object)
```

**C implementation:** [wavelib.c:4264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4264)

Source: [wavelib.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-299) · [LMX adapter: math.lm2:40609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40609)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_32b928228bb44578"></a>
## `wave_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wname` | `const: @char` | Wavelet-family name selecting its analysis and reconstruction filters. † |

**LMX result type:** `wave_object`.

```c
wave_object wave_init ( const char * wname )
```

**Native result:** `wave_object`.

**Call shape [`wave_init`](../math.lm2#L40038):**

```lm2
math.transform\wavelib\wave_init(input_wname)
```

**C implementation:** [wavelib.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-14)

Source: [wavelib.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-29) · [LMX adapter: math.lm2:40033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40033)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_8769c93ac9a85ba3"></a>
## `wave_summary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `obj` | `wave_object` | Wavelet filter bank containing decomposition/reconstruction low-pass and high-pass coefficients and lengths. † |

```c
void wave_summary ( wave_object obj )
```

**Native result:** `void`.

**Call shape [`wave_summary`](../math.lm2#L40605):**

```lm2
math.transform\wavelib\wave_summary(input_obj)
```

**C implementation:** [wavelib.c:4060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4060)

Source: [wavelib.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-287) · [LMX adapter: math.lm2:40600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40600)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_163639cb77e47a2a"></a>
## `wpt_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `wpt_object` | Wavelet-packet state with entropy selection, best-basis costs, node indices, and packet coefficients. † |

```c
void wpt_free ( wpt_object object )
```

**Native result:** `void`.

**Call shape [`wpt_free`](../math.lm2#L40624):**

```lm2
math.transform\wavelib\wpt_free(input_object)
```

**C implementation:** [wavelib.c:4276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4276)

Source: [wavelib.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-305) · [LMX adapter: math.lm2:40619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40619)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_6b5751ec676b5fc7"></a>
## `wpt_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wave` | `wave_object` | Wavelet filter bank containing decomposition/reconstruction low-pass and high-pass coefficients and lengths. † |
| `siglength` | `int` | Number of samples in the original signal. † |
| `J` | `int` | Number of wavelet decomposition levels. † |

**LMX result type:** `wpt_object`.

```c
wpt_object wpt_init ( wave_object wave , int siglength , int J )
```

**Native result:** `wpt_object`.

**Call shape [`wpt_init`](../math.lm2#L40247):**

```lm2
math.transform\wavelib\wpt_init(input_wave input_siglength input_J)
```

**C implementation:** [wavelib.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-198)

Source: [wavelib.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-139) · [LMX adapter: math.lm2:40238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40238)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_acd1d5ad4a3e735e"></a>
## `wpt_summary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wpt_object` | Wavelet-packet state with entropy selection, best-basis costs, node indices, and packet coefficients. † |

```c
void wpt_summary ( wpt_object wt )
```

**Native result:** `void`.

**Call shape [`wpt_summary`](../math.lm2#L40633):**

```lm2
math.transform\wavelib\wpt_summary(input_wt)
```

**C implementation:** [wavelib.c:4158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4158)

Source: [wavelib.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-293) · [LMX adapter: math.lm2:40628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40628)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_496716d982e9e6dc"></a>
## `wt2_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt2_object` | Two-dimensional transform settings containing input rows/columns, levels, filters, and subband offsets/dimensions. † |

```c
void wt2_free ( wt2_object wt )
```

**Native result:** `void`.

**Call shape [`wt2_free`](../math.lm2#L40643):**

```lm2
math.transform\wavelib\wt2_free(input_wt)
```

**C implementation:** [wavelib.c:4284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4284)

Source: [wavelib.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-309) · [LMX adapter: math.lm2:40638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40638)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_e417b9633363c89d"></a>
## `wt2_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wave` | `wave_object` | Wavelet filter bank containing decomposition/reconstruction low-pass and high-pass coefficients and lengths. † |
| `method` | `const: @char` | Wavelet transform variant such as DWT, SWT, or MODWT as supported by this operation. † |
| `rows` | `int` | Number of matrix rows. † |
| `cols` | `int` | Number of matrix columns. † |
| `J` | `int` | Number of wavelet decomposition levels. † |

**LMX result type:** `wt2_object`.

```c
wt2_object wt2_init ( wave_object wave , const char * method , int rows , int cols , int J )
```

**Native result:** `wt2_object`.

**Call shape [`wt2_init`](../math.lm2#L40233):**

```lm2
math.transform\wavelib\wt2_init(input_wave input_method input_rows input_cols input_J)
```

**C implementation:** [wavelib.c:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-369)

Source: [wavelib.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-196) · [LMX adapter: math.lm2:40221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40221)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_21eee4040705c64e"></a>
## `wt2_summary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt2_object` | Two-dimensional transform settings containing input rows/columns, levels, filters, and subband offsets/dimensions. † |

```c
void wt2_summary ( wt2_object wt )
```

**Native result:** `void`.

**Call shape [`wt2_summary`](../math.lm2#L40649):**

```lm2
math.transform\wavelib\wt2_summary(input_wt)
```

**C implementation:** [wavelib.c:4223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4223)

Source: [wavelib.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-297) · [LMX adapter: math.lm2:40638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40638)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_b2b384b494bafc16"></a>
## `wt_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `wt_object` | One-dimensional wavelet transform state with filter bank, signal length, levels, boundary mode, coefficient lengths, and coefficient storage. † |

```c
void wt_free ( wt_object object )
```

**Native result:** `void`.

**Call shape [`wt_free`](../math.lm2#L40659):**

```lm2
math.transform\wavelib\wt_free(input_object)
```

**C implementation:** [wavelib.c:4268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4268)

Source: [wavelib.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-301) · [LMX adapter: math.lm2:40654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40654)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_5376050f6d67c1a1"></a>
## `wt_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wave` | `wave_object` | Wavelet filter bank containing decomposition/reconstruction low-pass and high-pass coefficients and lengths. † |
| `method` | `const: @char` | Wavelet transform variant such as DWT, SWT, or MODWT as supported by this operation. † |
| `siglength` | `int` | Number of samples in the original signal. † |
| `J` | `int` | Number of wavelet decomposition levels. † |

**LMX result type:** `wt_object`.

```c
wt_object wt_init ( wave_object wave , const char * method , int siglength , int J )
```

**Native result:** `wt_object`.

**Call shape [`wt_init`](../math.lm2#L40216):**

```lm2
math.transform\wavelib\wt_init(input_wave input_method input_siglength input_J)
```

**C implementation:** [wavelib.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-40)

Source: [wavelib.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-86) · [LMX adapter: math.lm2:40205](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40205)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_32fcd698d8ec8ca5"></a>
## `wt_summary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wt_object` | One-dimensional wavelet transform state with filter bank, signal length, levels, boundary mode, coefficient lengths, and coefficient storage. † |

```c
void wt_summary ( wt_object wt )
```

**Native result:** `void`.

**Call shape [`wt_summary`](../math.lm2#L40668):**

```lm2
math.transform\wavelib\wt_summary(input_wt)
```

**C implementation:** [wavelib.c:4093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4093)

Source: [wavelib.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-289) · [LMX adapter: math.lm2:40663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40663)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_1728cff4783058d9"></a>
## `wtree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wtree_object` | Wavelet-tree state containing per-level node lengths and the complete decomposition coefficient tree. † |
| `inp` | `const: @double` | Input signal samples to decompose. † |

```c
void wtree ( wtree_object wt , const double * inp )
```

**Native result:** `void`.

**Call shape [`wtree`](../math.lm2#L40565):**

```lm2
math.transform\wavelib\wtree(input_wt input_inp)
```

**C implementation:** [wavelib.c:1008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1008)

Source: [wavelib.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-221) · [LMX adapter: math.lm2:40558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40558)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_4c69c8588e95ea15"></a>
## `wtree_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `object` | `wtree_object` | Wavelet-tree state containing per-level node lengths and the complete decomposition coefficient tree. † |

```c
void wtree_free ( wtree_object object )
```

**Native result:** `void`.

**Call shape [`wtree_free`](../math.lm2#L40678):**

```lm2
math.transform\wavelib\wtree_free(input_object)
```

**C implementation:** [wavelib.c:4272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4272)

Source: [wavelib.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-303) · [LMX adapter: math.lm2:40673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40673)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_3cdd0875904a0ed8"></a>
## `wtree_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wave` | `wave_object` | Wavelet filter bank containing decomposition/reconstruction low-pass and high-pass coefficients and lengths. † |
| `siglength` | `int` | Number of samples in the original signal. † |
| `J` | `int` | Number of wavelet decomposition levels. † |

**LMX result type:** `wtree_object`.

```c
wtree_object wtree_init ( wave_object wave , int siglength , int J )
```

**Native result:** `wtree_object`.

**Call shape [`wtree_init`](../math.lm2#L40260):**

```lm2
math.transform\wavelib\wtree_init(input_wave input_siglength input_J)
```

**C implementation:** [wavelib.c:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-136)

Source: [wavelib.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-112) · [LMX adapter: math.lm2:40251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40251)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)


<a id="method-capi_d1a6083cb1671f35"></a>
## `wtree_summary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wt` | `wtree_object` | Wavelet-tree state containing per-level node lengths and the complete decomposition coefficient tree. † |

```c
void wtree_summary ( wtree_object wt )
```

**Native result:** `void`.

**Call shape [`wtree_summary`](../math.lm2#L40687):**

```lm2
math.transform\wavelib\wtree_summary(input_wt)
```

**C implementation:** [wavelib.c:4126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4126)

Source: [wavelib.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-291) · [LMX adapter: math.lm2:40682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40682)

[Explore: How frequency and scale reveal the structure of a signal](../../../../html/read.html?doc=html/reading/fourier.en.md&lang=en)
