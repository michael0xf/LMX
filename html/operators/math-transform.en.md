# Signal transforms

Signal transforms — the KISS FFT, PFFFT and wavelib libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Meaning and use |
| --- | --- |
| `setup`, `cfg` | FFT plan prepared for the length and real/complex format. |
| `N`, `nfft` | Transform length in samples. |
| `input`, `output`, `fin`, `fout`, `timedata`, `freqdata` | Input/output arrays; a length-N real FFT uses N real samples and the corresponding packed frequency representation. |
| `direction`, `inverse_fft` | Transform direction. PFFFT is unnormalized: forward followed by backward gives N×input. |
| `dft_a`, `dft_b`, `dft_ab`, `scaling` | Two input spectra, destination for their convolution spectrum and scaling factor. |
| `mem`, `lenmem` | Preallocated plan storage and its byte size; a size query allows advance allocation. |

- [`math\transform\fft_init`](../../docs/core_catalog/bindings/base_wavelib.lm3#L791)
- [`math\transform\fft_real_init`](../../docs/core_catalog/bindings/base_wavelib.lm3#L804)
- [`math\transform\kfc_fft`](../../docs/core_catalog/bindings/base_kissfft.lm3#L148)
- [`math\transform\kfc_ifft`](../../docs/core_catalog/bindings/base_kissfft.lm3#L162)
- [`math\transform\kiss_fft`](../../docs/core_catalog/bindings/base_kissfft.lm3#L176)
- [`math\transform\kiss_fft_alloc`](../../docs/core_catalog/bindings/base_kissfft.lm3#L190)
- [`math\transform\kiss_fft_cleanup`](../../docs/core_catalog/bindings/base_kissfft.lm3#L133)
- [`math\transform\kiss_fft_next_fast_size`](../../docs/core_catalog/bindings/base_kissfft.lm3#L138)
- [`math\transform\kiss_fft_stride`](../../docs/core_catalog/bindings/base_kissfft.lm3#L205)
- [`math\transform\kiss_fftnd`](../../docs/core_catalog/bindings/base_kissfft.lm3#L220)
- [`math\transform\kiss_fftnd_alloc`](../../docs/core_catalog/bindings/base_kissfft.lm3#L234)
- [`math\transform\kiss_fftndr`](../../docs/core_catalog/bindings/base_kissfft.lm3#L250)
- [`math\transform\kiss_fftndr_alloc`](../../docs/core_catalog/bindings/base_kissfft.lm3#L264)
- [`math\transform\kiss_fftndri`](../../docs/core_catalog/bindings/base_kissfft.lm3#L280)
- [`math\transform\kiss_fftr`](../../docs/core_catalog/bindings/base_kissfft.lm3#L294)
- [`math\transform\kiss_fftr_alloc`](../../docs/core_catalog/bindings/base_kissfft.lm3#L308)
- [`math\transform\kiss_fftri`](../../docs/core_catalog/bindings/base_kissfft.lm3#L323)
- [`math\transform\pffastconv_apply`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L422)
- [`math\transform\pffastconv_destroy_setup`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L438)
- [`math\transform\pffastconv_free`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L450)
- [`math\transform\pffastconv_malloc`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L462)
- [`math\transform\pffastconv_new_setup`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L474)
- [`math\transform\pffastconv_simd_size`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L489)
- [`math\transform\pffft_aligned_free`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L500)
- [`math\transform\pffft_aligned_malloc`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L512)
- [`math\transform\pffft_destroy_setup`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L524)
- [`math\transform\pffft_is_power_of_two`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L536)
- [`math\transform\pffft_is_valid_size`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L548)
- [`math\transform\pffft_min_fft_size`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L561)
- [`math\transform\pffft_nearest_transform_size`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L573)
- [`math\transform\pffft_new_setup`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L587)
- [`math\transform\pffft_next_power_of_two`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L600)
- [`math\transform\pffft_simd_arch`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L612)
- [`math\transform\pffft_simd_size`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L398)
- [`math\transform\pffft_transform`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L623)
- [`math\transform\pffft_transform_ordered`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L639)
- [`math\transform\pffft_zconvert_zp`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L655)
- [`math\transform\pffft_zconvolve`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L670)
- [`math\transform\pffft_zconvolve_accumulate`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L685)
- [`math\transform\pffft_zconvolve_no_accu`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L701)
- [`math\transform\pffft_zconvolve_scale`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L717)
- [`math\transform\pffft_zconvolve_zp`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L733)
- [`math\transform\pffft_zreorder`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L748)
- [`math\transform\pffftd_aligned_free`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L763)
- [`math\transform\pffftd_aligned_malloc`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L775)
- [`math\transform\pffftd_destroy_setup`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L787)
- [`math\transform\pffftd_is_power_of_two`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L404)
- [`math\transform\pffftd_is_valid_size`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L799)
- [`math\transform\pffftd_min_fft_size`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L812)
- [`math\transform\pffftd_nearest_transform_size`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L824)
- [`math\transform\pffftd_new_setup`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L838)
- [`math\transform\pffftd_next_power_of_two`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L412)
- [`math\transform\pffftd_simd_arch`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L851)
- [`math\transform\pffftd_simd_size`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L862)
- [`math\transform\pffftd_transform`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L873)
- [`math\transform\pffftd_transform_ordered`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L889)
- [`math\transform\pffftd_zconvert_zp`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L905)
- [`math\transform\pffftd_zconvolve`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L920)
- [`math\transform\pffftd_zconvolve_accumulate`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L935)
- [`math\transform\pffftd_zconvolve_no_accu`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L951)
- [`math\transform\pffftd_zconvolve_scale`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L967)
- [`math\transform\pffftd_zconvolve_zp`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L983)
- [`math\transform\pffftd_zreorder`](../../docs/core_catalog/bindings/numeric_extra_pffft.lm3#L998)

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

| Arguments | Meaning and use |
| --- | --- |
| `wt`, `object` | Prepared wavelet-transform object and decomposition settings. |
| `inp`, `oup`, `wavecoeff` | Input signal, reconstructed output signal and decomposition coefficients. |
| `siglength`, `N`, `J` | Signal sample count and decomposition level count. |
| `ext`, `extension`, `dwtop` | Boundary extension and DWT computation variant. |
| `dt`, `s0`, `dj` | Input-signal spacing, initial scale and CWT scale increment. |

- [`math\transform\cwt`](../../docs/core_catalog/bindings/base_wavelib.lm3#L645)
- [`math\transform\cwt_free`](../../docs/core_catalog/bindings/base_wavelib.lm3#L658)
- [`math\transform\cwt_init`](../../docs/core_catalog/bindings/base_wavelib.lm3#L670)
- [`math\transform\cwt_summary`](../../docs/core_catalog/bindings/base_wavelib.lm3#L686)
- [`math\transform\dwt`](../../docs/core_catalog/bindings/base_wavelib.lm3#L765)
- [`math\transform\dwt2`](../../docs/core_catalog/bindings/base_wavelib.lm3#L778)
- [`math\transform\getCWTScaleLength`](../../docs/core_catalog/bindings/base_wavelib.lm3#L622)
- [`math\transform\getDWTRecCoeff`](../../docs/core_catalog/bindings/base_wavelib.lm3#L846)
- [`math\transform\icwt`](../../docs/core_catalog/bindings/base_wavelib.lm3#L953)
- [`math\transform\idwt`](../../docs/core_catalog/bindings/base_wavelib.lm3#L979)
- [`math\transform\idwt2`](../../docs/core_catalog/bindings/base_wavelib.lm3#L992)
- [`math\transform\imodwt`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1006)
- [`math\transform\imodwt2`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1019)
- [`math\transform\modwt`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1073)
- [`math\transform\modwt2`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1086)
- [`math\transform\modwtshrink`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1099)
- [`math\transform\setCWTPadding`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1118)
- [`math\transform\setCWTScaleVector`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1131)
- [`math\transform\setCWTScales`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1147)
- [`math\transform\setDWT2Extension`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1190)
- [`math\transform\setDWTExtension`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1203)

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

| Arguments | Meaning and use |
| --- | --- |
| `wt`, `obj`, `object` | Plan object whose settings are read/changed or storage released. |
| `wname`, `wave`, `method`, `extension`, `J`, `siglength`, `N` | Wavelet, method, boundary extension, decomposition levels and signal length. |
| `inp`, `signal`, `X`, `Y`, `wavecoeffs`, `coeffs`, `rows` | Input signal/matrix and coefficients; `rows` specifies the row count for 2D processing. |
| `denoised`, `thresh`, `level` | Denoised output signal, threshold method and selected level. |

- [`math\transform\conv_init`](../../docs/core_catalog/bindings/base_wavelib.lm3#L632)
- [`math\transform\denoise`](../../docs/core_catalog/bindings/base_wavelib.lm3#L698)
- [`math\transform\denoise_free`](../../docs/core_catalog/bindings/base_wavelib.lm3#L712)
- [`math\transform\denoise_init`](../../docs/core_catalog/bindings/base_wavelib.lm3#L724)
- [`math\transform\dispWT2Coeffs`](../../docs/core_catalog/bindings/base_wavelib.lm3#L738)
- [`math\transform\dwpt`](../../docs/core_catalog/bindings/base_wavelib.lm3#L752)
- [`math\transform\getDWPTCoeffs`](../../docs/core_catalog/bindings/base_wavelib.lm3#L817)
- [`math\transform\getDWPTNodelength`](../../docs/core_catalog/bindings/base_wavelib.lm3#L833)
- [`math\transform\getDWTmra`](../../docs/core_catalog/bindings/base_wavelib.lm3#L868)
- [`math\transform\getMODWTmra`](../../docs/core_catalog/bindings/base_wavelib.lm3#L881)
- [`math\transform\getSWTmra`](../../docs/core_catalog/bindings/base_wavelib.lm3#L894)
- [`math\transform\getWT2Coeffs`](../../docs/core_catalog/bindings/base_wavelib.lm3#L907)
- [`math\transform\getWTREECoeffs`](../../docs/core_catalog/bindings/base_wavelib.lm3#L924)
- [`math\transform\getWTREENodelength`](../../docs/core_catalog/bindings/base_wavelib.lm3#L940)
- [`math\transform\idwpt`](../../docs/core_catalog/bindings/base_wavelib.lm3#L966)
- [`math\transform\iswt`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1033)
- [`math\transform\iswt2`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1046)
- [`math\transform\kfc_cleanup`](../../docs/core_catalog/bindings/base_kissfft.lm3#L128)
- [`math\transform\mad`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1060)
- [`math\transform\setDWPTEntropy`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1163)
- [`math\transform\setDWPTExtension`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1177)
- [`math\transform\setDenoiseMethod`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1216)
- [`math\transform\setDenoiseParameters`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1229)
- [`math\transform\setDenoiseWTExtension`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1243)
- [`math\transform\setDenoiseWTMethod`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1256)
- [`math\transform\setWTConv`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1269)
- [`math\transform\setWTREEExtension`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1282)
- [`math\transform\sureshrink`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1295)
- [`math\transform\swt`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1315)
- [`math\transform\swt2`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1328)
- [`math\transform\visushrink`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1341)
- [`math\transform\wave_free`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1361)
- [`math\transform\wave_init`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1373)
- [`math\transform\wave_summary`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1385)
- [`math\transform\wpt_free`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1397)
- [`math\transform\wpt_init`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1409)
- [`math\transform\wpt_summary`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1423)
- [`math\transform\wt2_free`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1435)
- [`math\transform\wt2_init`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1447)
- [`math\transform\wt2_summary`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1463)
- [`math\transform\wt_free`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1475)
- [`math\transform\wt_init`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1487)
- [`math\transform\wt_summary`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1502)
- [`math\transform\wtree`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1514)
- [`math\transform\wtree_free`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1527)
- [`math\transform\wtree_init`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1539)
- [`math\transform\wtree_summary`](../../docs/core_catalog/bindings/base_wavelib.lm3#L1553)

[All operator groups](../operators.en.md)
