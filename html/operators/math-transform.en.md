# Signal transforms

Signal transforms — the KISS FFT, PFFFT and wavelib libraries.

[All operator groups](../operators.en.md)

Group: `math\transform`.

Choose length, direction and real or complex format before transforming data. Repeated transforms of the same size use a prepared plan. Wavelet transforms additionally select a wavelet and decomposition levels.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| KISS FFT | [Help](../../docs/core_catalog/bindings/base_kissfft.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_kissfft.lm3) | Small mixed-radix Fourier transforms. |
| wavelib | [Help](../../docs/core_catalog/bindings/base_wavelib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_wavelib.lm3) | Discrete, packet and continuous wavelet transforms. |
| PFFFT | [Help](../../docs/core_catalog/bindings/numeric_extra_pffft.help.lmx) | [Adapters](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3) | Single- and double-precision FFT support with aligned buffers and transform-specific size restrictions. |

## Contents

- [Fourier transforms](#purpose-fft)
- [Wavelet transforms](#purpose-wavelets)
- [Plans, sizes and workspace](#purpose-plans)

<a id="purpose-fft"></a>
## Fourier transforms

Coefficient order and normalization are part of the transform contract. In PFFFT, a backward transform of a forward transform gives `N × input`; use a factor of `1/N` to restore the original scale.

- `math\transform\fft_init`
- `math\transform\fft_real_init`
- `math\transform\kfc_fft`
- `math\transform\kfc_ifft`
- `math\transform\kiss_fft`
- `math\transform\kiss_fft_alloc`
- `math\transform\kiss_fft_cleanup`
- `math\transform\kiss_fft_next_fast_size`
- `math\transform\kiss_fft_stride`
- `math\transform\kiss_fftnd`
- `math\transform\kiss_fftnd_alloc`
- `math\transform\kiss_fftndr`
- `math\transform\kiss_fftndr_alloc`
- `math\transform\kiss_fftndri`
- `math\transform\kiss_fftr`
- `math\transform\kiss_fftr_alloc`
- `math\transform\kiss_fftri`
- `math\transform\pffastconv_apply`
- `math\transform\pffastconv_destroy_setup`
- `math\transform\pffastconv_free`
- `math\transform\pffastconv_malloc`
- `math\transform\pffastconv_new_setup`
- `math\transform\pffastconv_simd_size`
- `math\transform\pffft_aligned_free`
- `math\transform\pffft_aligned_malloc`
- `math\transform\pffft_destroy_setup`
- `math\transform\pffft_is_power_of_two`
- `math\transform\pffft_is_valid_size`
- `math\transform\pffft_min_fft_size`
- `math\transform\pffft_nearest_transform_size`
- `math\transform\pffft_new_setup`
- `math\transform\pffft_next_power_of_two`
- `math\transform\pffft_simd_arch`
- `math\transform\pffft_simd_size`
- `math\transform\pffft_transform`
- `math\transform\pffft_transform_ordered`
- `math\transform\pffft_zconvert_zp`
- `math\transform\pffft_zconvolve`
- `math\transform\pffft_zconvolve_accumulate`
- `math\transform\pffft_zconvolve_no_accu`
- `math\transform\pffft_zconvolve_scale`
- `math\transform\pffft_zconvolve_zp`
- `math\transform\pffft_zreorder`
- `math\transform\pffftd_aligned_free`
- `math\transform\pffftd_aligned_malloc`
- `math\transform\pffftd_destroy_setup`
- `math\transform\pffftd_is_power_of_two`
- `math\transform\pffftd_is_valid_size`
- `math\transform\pffftd_min_fft_size`
- `math\transform\pffftd_nearest_transform_size`
- `math\transform\pffftd_new_setup`
- `math\transform\pffftd_next_power_of_two`
- `math\transform\pffftd_simd_arch`
- `math\transform\pffftd_simd_size`
- `math\transform\pffftd_transform`
- `math\transform\pffftd_transform_ordered`
- `math\transform\pffftd_zconvert_zp`
- `math\transform\pffftd_zconvolve`
- `math\transform\pffftd_zconvolve_accumulate`
- `math\transform\pffftd_zconvolve_no_accu`
- `math\transform\pffftd_zconvolve_scale`
- `math\transform\pffftd_zconvolve_zp`
- `math\transform\pffftd_zreorder`

<a id="example-capi_4488a19c73e22051"></a>
### Example: `math\transform\kiss_fft_next_fast_size`

Round a transform length up to a number factorable by 2, 3 and 5.

```lmx
Examples:
    usage:
        int: n 17
        return: int
        run:
            return: C99Direct_capi_4488a19c73e22051\invoke(n := n)
```

In CODE, call this example with concrete arguments:

```lmx
C99Help_base_kissfft\Examples\usage\run(17)
C99Help_base_kissfft\Examples\usage\run(30)
```

Results in order: `18`, `30`.


The example check expects: `18`.

[LMX example](../../docs/core_catalog/bindings/base_kissfft.help.lmx#L39) · [LMX test](../../docs/core_catalog/bindings/base_kissfft.help.lmx#L53)


<a id="example-capi_59749e9a3e6b7a49"></a>
### Example: `math\transform\pffft_next_power_of_two`

Round a requested working length of 17 upward to the next power of two.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_numeric_extra_pffft\capi_59749e9a3e6b7a49(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_N` | `17` — A positive input length well within the signed int range. |

Conditions of this example:

- This helper only rounds to a power of two. Before constructing a transform, still check the selected real/complex transform's supported minimum length and factorization.

The example check expects: `32`.

[LMX example](../../docs/core_catalog/bindings/numeric_extra_pffft.help.lmx#L45) · [LMX test](../../docs/core_catalog/bindings/numeric_extra_pffft.help.lmx#L62)


<a id="purpose-wavelets"></a>
## Wavelet transforms

- `math\transform\cwt`
- `math\transform\cwt_free`
- `math\transform\cwt_init`
- `math\transform\cwt_summary`
- `math\transform\dwt`
- `math\transform\dwt2`
- `math\transform\getCWTScaleLength`
- `math\transform\getDWTRecCoeff`
- `math\transform\icwt`
- `math\transform\idwt`
- `math\transform\idwt2`
- `math\transform\imodwt`
- `math\transform\imodwt2`
- `math\transform\modwt`
- `math\transform\modwt2`
- `math\transform\modwtshrink`
- `math\transform\setCWTPadding`
- `math\transform\setCWTScaleVector`
- `math\transform\setCWTScales`
- `math\transform\setDWT2Extension`
- `math\transform\setDWTExtension`

<a id="example-capi_083f8084ae837c48"></a>
### Example: `math\transform\getCWTScaleLength`

Compute the default CWT scale count for eight input samples.

```lmx
Examples:
    usage:
        int: N 8
        return: int
        run:
            return: C99Direct_capi_083f8084ae837c48\invoke(N := N)
```

In CODE, call this example with concrete arguments:

```lmx
C99Help_base_wavelib\Examples\usage\run(8)
```

Results in order: `4`.


The example check expects: `4`.

[LMX example](../../docs/core_catalog/bindings/base_wavelib.help.lmx#L39) · [LMX test](../../docs/core_catalog/bindings/base_wavelib.help.lmx#L53)


<a id="purpose-plans"></a>
## Plans, sizes and workspace

Plans and work buffers are created for a selected size and format. Check the permitted length and choose the next suitable size before allocating storage.

- `math\transform\conv_init`
- `math\transform\denoise`
- `math\transform\denoise_free`
- `math\transform\denoise_init`
- `math\transform\dispWT2Coeffs`
- `math\transform\dwpt`
- `math\transform\getDWPTCoeffs`
- `math\transform\getDWPTNodelength`
- `math\transform\getDWTmra`
- `math\transform\getMODWTmra`
- `math\transform\getSWTmra`
- `math\transform\getWT2Coeffs`
- `math\transform\getWTREECoeffs`
- `math\transform\getWTREENodelength`
- `math\transform\idwpt`
- `math\transform\iswt`
- `math\transform\iswt2`
- `math\transform\kfc_cleanup`
- `math\transform\mad`
- `math\transform\setDWPTEntropy`
- `math\transform\setDWPTExtension`
- `math\transform\setDenoiseMethod`
- `math\transform\setDenoiseParameters`
- `math\transform\setDenoiseWTExtension`
- `math\transform\setDenoiseWTMethod`
- `math\transform\setWTConv`
- `math\transform\setWTREEExtension`
- `math\transform\sureshrink`
- `math\transform\swt`
- `math\transform\swt2`
- `math\transform\visushrink`
- `math\transform\wave_free`
- `math\transform\wave_init`
- `math\transform\wave_summary`
- `math\transform\wpt_free`
- `math\transform\wpt_init`
- `math\transform\wpt_summary`
- `math\transform\wt2_free`
- `math\transform\wt2_init`
- `math\transform\wt2_summary`
- `math\transform\wt_free`
- `math\transform\wt_init`
- `math\transform\wt_summary`
- `math\transform\wtree`
- `math\transform\wtree_free`
- `math\transform\wtree_init`
- `math\transform\wtree_summary`

[All operator groups](../operators.en.md)
