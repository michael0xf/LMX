# Signal transforms

Signal transforms — the KISS FFT, PFFFT and wavelib libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\transform`.

Choose length, direction and real or complex format before transforming data. Repeated transforms of the same size use a prepared plan. Wavelet transforms additionally select a wavelet and decomposition levels.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| KISS FFT | [Help](../../docs/core_catalog/bindings/base_kissfft.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L37359) | Small mixed-radix Fourier transforms. |
| wavelib | [Help](../../docs/core_catalog/bindings/base_wavelib.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L38243) | Discrete, packet and continuous wavelet transforms. |
| PFFFT | [Help](../../docs/core_catalog/bindings/numeric_extra_pffft.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L37607) | Single- and double-precision FFT support with aligned buffers and transform-specific size restrictions. |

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

- [`math\transform\fft_init`](../../docs/core_catalog/bindings/math.lm2#L38383)

  hsfft.c

  **Call shape:**

  ```lm2
  math\transform\wavelib\fft_init(N := input_N; sgn := input_sgn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hsfft.c:1](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/src/hsfft.c#L1) · [wavelib.h:52](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_f17cead4809255ae).

- [`math\transform\fft_real_init`](../../docs/core_catalog/bindings/math.lm2#L38395)

  real.c

  **Call shape:**

  ```lm2
  math\transform\wavelib\fft_real_init(N := input_N; sgn := input_sgn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [real.c:1](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/src/real.c#L1) · [wavelib.h:65](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_f9816f5992956126).

- [`math\transform\kfc_fft`](../../docs/core_catalog/bindings/math.lm2#L37518)

  forward complex FFT

  **Call shape:**

  ```lm2
  math\transform\kissfft\kfc_fft(nfft := input_nfft; fin := input_fin; fout := input_fout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kfc.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L42) · [kfc.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_efbe456a765fdfa1).

- [`math\transform\kfc_ifft`](../../docs/core_catalog/bindings/math.lm2#L37526)

  reverse complex FFT

  **Call shape:**

  ```lm2
  math\transform\kissfft\kfc_ifft(nfft := input_nfft; fin := input_fin; fout := input_fout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kfc.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L44) · [kfc.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_4d486dcd91cde067).

- [`math\transform\kiss_fft`](../../docs/core_catalog/bindings/math.lm2#L37382)

  kiss_fft(cfg,in_out_buf)

  **Call shape:**

  ```lm2
  math\transform\kissfft\kiss_fft(cfg := input_cfg; fin := input_fin; fout := input_fout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kiss_fft.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L119) · [kiss_fft.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_fe71bec71a4ba0fb).

- [`math\transform\kiss_fft_alloc`](../../docs/core_catalog/bindings/math.lm2#L37543)

  kiss_fft_alloc

  **Call shape:**

  ```lm2
  math\transform\kissfft\kiss_fft_alloc(nfft := input_nfft; inverse_fft := input_inverse_fft; mem := input_mem; lenmem := input_lenmem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kiss_fft.c:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.c#L330) · [kiss_fft.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_8318dc5908d4364d).

- [`math\transform\kiss_fft_cleanup`](../../docs/core_catalog/bindings/math.lm2#L37574)

  Cleans up some memory that gets managed internally. Not necessary to call, but it might clean up your compiler output to call this before you exit.

  **Call shape:**

  ```lm2
  math\transform\kissfft\kiss_fft_cleanup()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [kiss_fft.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L140) · [kiss_fft.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_6b5e51bf4cb6ae9f).

- [`math\transform\kiss_fft_next_fast_size`](../../docs/core_catalog/bindings/math.lm2#L37368)

  Returns the smallest integer k, such that k>=n and k has only "fast" factors (2,3,5)

  **LMX example:**

  ```lm2
  math\transform\kissfft\kiss_fft_next_fast_size(17)
  ```

  Source-grounded example from the component help. Expected result: 18. Execution: NOT_RUN.

  Source: [kiss_fft.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L147) · [kiss_fft.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_4488a19c73e22051).

- [`math\transform\kiss_fft_stride`](../../docs/core_catalog/bindings/math.lm2#L37398)

  A more generic version of the above function. It reads its input from every Nth sample.

  **Call shape:**

  ```lm2
  math\transform\kissfft\kiss_fft_stride(cfg := input_cfg; fin := input_fin; fout := input_fout; fin_stride := input_fin_stride)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kiss_fft.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L131) · [kiss_fft.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_55a4d7c587d73fca).

- [`math\transform\kiss_fftnd`](../../docs/core_catalog/bindings/math.lm2#L37412)

  This works by tackling one dimension at a time.

  **Call shape:**

  ```lm2
  math\transform\kissfft\kiss_fftnd(cfg := input_cfg; fin := input_fin; fout := input_fout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kiss_fftnd.c:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftnd.c#L94) · [kiss_fftnd.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftnd.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_c4861bb39d1b570d).

- [`math\transform\kiss_fftnd_alloc`](../../docs/core_catalog/bindings/math.lm2#L37487)

  **Call shape:**

  ```lm2
  math\transform\kissfft\kiss_fftnd_alloc(dims := input_dims; ndims := input_ndims; inverse_fft := input_inverse_fft; mem := input_mem; lenmem := input_lenmem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kiss_fftnd.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftnd.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_e00b29335be3d451).

- [`math\transform\kiss_fftndr`](../../docs/core_catalog/bindings/math.lm2#L37441)

  dims[0] must be even

  **Call shape:**

  ```lm2
  math\transform\kissfft\kiss_fftndr(cfg := input_cfg; timedata := input_timedata; freqdata := input_freqdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kiss_fftndr.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftndr.h#L24) · [kiss_fftndr.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftndr.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_4ca8e1bfccf3006f).

- [`math\transform\kiss_fftndr_alloc`](../../docs/core_catalog/bindings/math.lm2#L37504)

  **Call shape:**

  ```lm2
  math\transform\kissfft\kiss_fftndr_alloc(dims := input_dims; ndims := input_ndims; inverse_fft := input_inverse_fft; mem := input_mem; lenmem := input_lenmem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kiss_fftndr.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftndr.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_853c2de1df470a8e).

- [`math\transform\kiss_fftndri`](../../docs/core_catalog/bindings/math.lm2#L37427)

  input timedata has dims[0] X dims[1] X ... X dims[ndims-1] scalar points output freqdata has dims[0] X dims[1] X ... X dims[ndims-1]/2+1 complex points

  **Call shape:**

  ```lm2
  math\transform\kissfft\kiss_fftndri(cfg := input_cfg; freqdata := input_freqdata; timedata := input_timedata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kiss_fftndr.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftndr.h#L35) · [kiss_fftndr.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftndr.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_4214401cc8fa50ce).

- [`math\transform\kiss_fftr`](../../docs/core_catalog/bindings/math.lm2#L37469)

  nfft must be even

  **Call shape:**

  ```lm2
  math\transform\kissfft\kiss_fftr(cfg := input_cfg; timedata := input_timedata; freqdata := input_freqdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kiss_fftr.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftr.h#L30) · [kiss_fftr.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftr.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_a3e765d3dfc10e81).

- [`math\transform\kiss_fftr_alloc`](../../docs/core_catalog/bindings/math.lm2#L37558)

  **Call shape:**

  ```lm2
  math\transform\kissfft\kiss_fftr_alloc(nfft := input_nfft; inverse_fft := input_inverse_fft; mem := input_mem; lenmem := input_lenmem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kiss_fftr.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftr.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_1bd7eeaf6e1b9b01).

- [`math\transform\kiss_fftri`](../../docs/core_catalog/bindings/math.lm2#L37455)

  input timedata has nfft scalar points output freqdata has nfft/2+1 complex points

  **Call shape:**

  ```lm2
  math\transform\kissfft\kiss_fftri(cfg := input_cfg; freqdata := input_freqdata; timedata := input_timedata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [kiss_fftr.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftr.h#L38) · [kiss_fftr.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftr.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_f184bbf783bbdf1e).

- [`math\transform\pffastconv_apply`](../../docs/core_catalog/bindings/math.lm2#L38078)

  Perform the fast convolution.

  **Call shape:**

  ```lm2
  math\transform\pffft\pffastconv_apply(s := input_s; input := input_input; inputLen := input_inputLen; output := input_output; applyFlush := input_applyFlush)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffastconv.h:149](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L149) · [pffastconv.h:174](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_8e7e537cd920f1cf).

- [`math\transform\pffastconv_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L38125)

  **Call shape:**

  ```lm2
  math\transform\pffft\pffastconv_destroy_setup(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffastconv.h:147](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_afff1c9f7173eae8).

- [`math\transform\pffastconv_free`](../../docs/core_catalog/bindings/math.lm2#L38106)

  **Call shape:**

  ```lm2
  math\transform\pffft\pffastconv_free(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffastconv.h:177](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L177)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_23848ec2258efce2).

- [`math\transform\pffastconv_malloc`](../../docs/core_catalog/bindings/math.lm2#L38154)

  detect compiler flavour

  **Call shape:**

  ```lm2
  math\transform\pffft\pffastconv_malloc(nb_bytes := input_nb_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffastconv.c:18](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/src/pffastconv.c#L18) · [pffastconv.h:176](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_096bbfdadcade5ba).

- [`math\transform\pffastconv_new_setup`](../../docs/core_catalog/bindings/math.lm2#L37987)

  prepare for performing fast convolution(s) of 'filterLen' with input 'blockLen'. The output 'blockLen' might be bigger to allow the fast convolution.

  **Call shape:**

  ```lm2
  math\transform\pffft\pffastconv_new_setup(filterCoeffs := input_filterCoeffs; filterLen := input_filterLen; blockLen := input_blockLen; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffastconv.h:136](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L136) · [pffastconv.h:145](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_0a335932014b1ae5).

- [`math\transform\pffastconv_simd_size`](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_9c5dbab43042a659)

  return 4 or 1 wether support SSE/Altivec instructions was enabled when building pffft.c

  **Call form:** C99 f() does not establish the argument contract

  Source: [pffastconv.h:179](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L179) · [pffastconv.h:180](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L180)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_9c5dbab43042a659).

- [`math\transform\pffft_aligned_free`](../../docs/core_catalog/bindings/math.lm2#L38111)

  **Call shape:**

  ```lm2
  math\transform\pffft\pffft_aligned_free(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft.h:320](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L320)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_625135b660c577ff).

- [`math\transform\pffft_aligned_malloc`](../../docs/core_catalog/bindings/math.lm2#L38161)

  the float buffers must have the correct alignment (16-byte boundary on intel and powerpc). This function may be used to obtain such correctly aligned buffers.

  **Call shape:**

  ```lm2
  math\transform\pffft\pffft_aligned_malloc(nb_bytes := input_nb_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft.h:314](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L314) · [pffft.h:319](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L319)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_3c43fd9c8cec40c2).

- [`math\transform\pffft_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L38143)

  **Call shape:**

  ```lm2
  math\transform\pffft\pffft_destroy_setup(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft.h:135](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_bb07286e208ce8a1).

- [`math\transform\pffft_is_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L37633)

  simple helper to determine if power of 2 - returns bool

  **Call shape:**

  ```lm2
  math\transform\pffft\pffft_is_power_of_two(N := input_N)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft.h:299](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L299) · [pffft.h:300](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L300)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_188a6ab40bb54de2).

- [`math\transform\pffft_is_valid_size`](../../docs/core_catalog/bindings/math.lm2#L38001)

  simple helper to determine size N is valid - factorizable to pffft_min_fft_size() with factors 2, 3, 5 returns bool

  **Call shape:**

  ```lm2
  math\transform\pffft\pffft_is_valid_size(N := input_N; cplx := input_cplx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft.h:302](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L302) · [pffft.h:306](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L306)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_a3e174b4f11c18dc).

- [`math\transform\pffft_min_fft_size`](../../docs/core_catalog/bindings/math.lm2#L37616)

  simple helper to get minimum possible fft size

  **Call shape:**

  ```lm2
  math\transform\pffft\pffft_min_fft_size(transform := input_transform)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft.h:291](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L291) · [pffft.h:292](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L292)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_9e60a93b1dd3493c).

- [`math\transform\pffft_nearest_transform_size`](../../docs/core_catalog/bindings/math.lm2#L38050)

  determine nearest valid transform size (by brute-force testing) - factorizable to pffft_min_fft_size() with factors 2, 3, 5.

  **Call shape:**

  ```lm2
  math\transform\pffft\pffft_nearest_transform_size(N := input_N; cplx := input_cplx; higher := input_higher)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft.h:308](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L308) · [pffft.h:312](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L312)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_f1cd2a169f04671b).

- [`math\transform\pffft_new_setup`](../../docs/core_catalog/bindings/math.lm2#L38034)

  prepare for performing transforms of size N -- the returned PFFFT_Setup structure is read-only so it can safely be shared by multiple concurrent threads.

  **Call shape:**

  ```lm2
  math\transform\pffft\pffft_new_setup(N := input_N; transform := input_transform)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft.h:129](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L129) · [pffft.h:134](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_c3302ee56493b5a8).

- [`math\transform\pffft_next_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L37639)

  simple helper to determine next power of 2 - without inexact/rounding floating point operations

  **Call shape:**

  ```lm2
  math\transform\pffft\pffft_next_power_of_two(N := input_N)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft.h:294](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L294) · [pffft.h:297](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L297)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_59749e9a3e6b7a49).

- [`math\transform\pffft_simd_arch`](../../docs/core_catalog/bindings/math.lm2#L38088)

  return string identifier of used architecture (SSE/NEON/Altivec/..)

  **Call shape:**

  ```lm2
  math\transform\pffft\pffft_simd_arch()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [pffft.h:285](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L285) · [pffft.h:286](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L286)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_ac88ada43f30995a).

- [`math\transform\pffft_simd_size`](../../docs/core_catalog/bindings/math.lm2#L38097)

  return 4 or 1 wether support SSE/NEON/Altivec instructions was enabled when building pffft.c

  **Call shape:**

  ```lm2
  math\transform\pffft\pffft_simd_size()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [pffft.h:282](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L282) · [pffft.h:283](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_e894367463387d6e).

- [`math\transform\pffft_transform`](../../docs/core_catalog/bindings/math.lm2#L37831)

  Perform a Fourier transform , The z-domain data is stored in the most efficient order for transforming it back, or using it for convolution. If you need to have its content sorted in the "usual" way, that is as an array of interleaved complex numbers, either use pffft_transform_ordered , or call pffft_zreorder after the forward fft, and before the backward fft.

  **Call shape:**

  ```lm2
  math\transform\pffft\pffft_transform(setup := input_setup; input := input_input; output := input_output; work := input_work; direction := input_direction)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft.h:136](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L136) · [pffft.h:169](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_33ae0ce19380a7d3).

- [`math\transform\pffft_transform_ordered`](../../docs/core_catalog/bindings/math.lm2#L37842)

  Similar to pffft_transform, but makes sure that the output is ordered as expected (interleaved complex numbers). This is similar to calling pffft_transform and then pffft_zreorder.

  **Call shape:**

  ```lm2
  math\transform\pffft\pffft_transform_ordered(setup := input_setup; input := input_input; output := input_output; work := input_work; direction := input_direction)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft.h:171](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L171) · [pffft.h:178](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L178)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_b49ad375cea68ddd).

- [`math\transform\pffft_zconvert_zp`](../../docs/core_catalog/bindings/math.lm2#L37931)

  Convert an unordered PFFFT_REAL forward-transform result (as produced by pffft_transform(.., PFFFT_FORWARD)) into "zero-phase" form: imaginary vector lanes are zeroed, real lanes are multiplied by 'scaling' and normalized by 1/N. Useful for linear-phase FIR filters whose impulse response is centered at t = 0 with the left-hand taps wrapped around to the end of the transform block: their spectrum has no imaginary components. 'in' may alias 'out'.

  **Call shape:**

  ```lm2
  math\transform\pffft\pffft_zconvert_zp(setup := input_setup; in := input_in; out := input_out; scaling := input_scaling)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft.h:236](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L236) · [pffft.h:261](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_7a606ef8e29c59c0).

- [`math\transform\pffft_zconvolve`](../../docs/core_catalog/bindings/math.lm2#L37950)

  Perform a multiplication of the frequency components of dft_a and dft_b and put result in dft_ab, without accumulation and without scaling. The arrays should have been obtained with pffft_transform(.., PFFFT_FORWARD) and should *not* have been reordered with pffft_zreorder (otherwise just perform the operation yourself as the dft coefs are stored as interleaved complex numbers).

  **Call shape:**

  ```lm2
  math\transform\pffft\pffft_zconvolve(setup := input_setup; dft_a := input_dft_a; dft_b := input_dft_b; dft_ab := input_dft_ab)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft.h:222](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L222) · [pffft.h:234](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_db5b7a515f1cb600).

- [`math\transform\pffft_zconvolve_accumulate`](../../docs/core_catalog/bindings/math.lm2#L37898)

  Perform a multiplication of the frequency components of dft_a and dft_b and accumulate them into dft_ab. The arrays should have been obtained with pffft_transform(.., PFFFT_FORWARD) and should not* have been reordered with pffft_zreorder (otherwise just perform the operation yourself as the dft coefs are stored as interleaved complex numbers).

  **Call shape:**

  ```lm2
  math\transform\pffft\pffft_zconvolve_accumulate(setup := input_setup; dft_a := input_dft_a; dft_b := input_dft_b; dft_ab := input_dft_ab; scaling := input_scaling)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft.h:194](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L194) · [pffft.h:206](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L206)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_b4aee48f806e89dc).

- [`math\transform\pffft_zconvolve_no_accu`](../../docs/core_catalog/bindings/math.lm2#L37878)

  deprecated synonym for pffft_zconvolve_scale()

  **Call shape:**

  ```lm2
  math\transform\pffft\pffft_zconvolve_no_accu(setup := input_setup; dft_a := input_dft_a; dft_b := input_dft_b; dft_ab := input_dft_ab; scaling := input_scaling)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft.c:139](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/src/pffft.c#L139) · [pffft.h:277](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_0e75a16e23f8f315).

- [`math\transform\pffft_zconvolve_scale`](../../docs/core_catalog/bindings/math.lm2#L37911)

  Perform a multiplication of the frequency components of dft_a and dft_b and put result in dft_ab. The arrays should have been obtained with pffft_transform(.., PFFFT_FORWARD) and should not* have been reordered with pffft_zreorder (otherwise just perform the operation yourself as the dft coefs are stored as interleaved complex numbers).

  **Call shape:**

  ```lm2
  math\transform\pffft\pffft_zconvolve_scale(setup := input_setup; dft_a := input_dft_a; dft_b := input_dft_b; dft_ab := input_dft_ab; scaling := input_scaling)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft.h:208](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L208) · [pffft.h:220](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L220)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_9a3fe418ccbf59b2).

- [`math\transform\pffft_zconvolve_zp`](../../docs/core_catalog/bindings/math.lm2#L37969)

  Frequency-domain multiply of an unordered PFFFT_REAL forward spectrum dft_x with a zero-phase filter spectrum dft_hzp produced by pffft_zconvert_zp(): dft_ab = dft_x * dft_hzp. No accumulation. With a filter converted using scaling == 1, the pipeline transform(x, FORWARD) -> zconvolve_zp() -> transform(.., BACKWARD) yields the circular convolution at unit gain. All pointers may alias.

  **Call shape:**

  ```lm2
  math\transform\pffft\pffft_zconvolve_zp(setup := input_setup; dft_x := input_dft_x; dft_hzp := input_dft_hzp; dft_ab := input_dft_ab)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft.h:263](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L263) · [pffft.h:275](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L275)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_dad96c7b27d27536).

- [`math\transform\pffft_zreorder`](../../docs/core_catalog/bindings/math.lm2#L37859)

  call pffft_zreorder(.., PFFFT_FORWARD) after pffft_transform(..., PFFFT_FORWARD) if you want to have the frequency components in the correct "canonical" order, as interleaved complex numbers.

  **Call shape:**

  ```lm2
  math\transform\pffft\pffft_zreorder(setup := input_setup; input := input_input; output := input_output; direction := input_direction)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft.h:180](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L180) · [pffft.h:192](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_83cd2482efaad04e).

- [`math\transform\pffftd_aligned_free`](../../docs/core_catalog/bindings/math.lm2#L38116)

  **Call shape:**

  ```lm2
  math\transform\pffft\pffftd_aligned_free(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft_double.h:314](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L314)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_00bd0b300b25ffa7).

- [`math\transform\pffftd_aligned_malloc`](../../docs/core_catalog/bindings/math.lm2#L38168)

  the double buffers must have the correct alignment (32-byte boundary on intel and powerpc). This function may be used to obtain such correctly aligned buffers.

  **Call shape:**

  ```lm2
  math\transform\pffft\pffftd_aligned_malloc(nb_bytes := input_nb_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft_double.h:307](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L307) · [pffft_double.h:312](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L312)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_ba4a1fea26e1dd13).

- [`math\transform\pffftd_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L38134)

  **Call shape:**

  ```lm2
  math\transform\pffft\pffftd_destroy_setup(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft_double.h:140](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_111168c5ab8ee2d3).

- [`math\transform\pffftd_is_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L37645)

  simple helper to determine if power of 2 - returns bool

  **Call shape:**

  ```lm2
  math\transform\pffft\pffftd_is_power_of_two(N := input_N)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft_double.h:303](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L303) · [pffft_double.h:304](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L304)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_a99734d03a6e4910).

- [`math\transform\pffftd_is_valid_size`](../../docs/core_catalog/bindings/math.lm2#L38008)

  simple helper to determine size N is valid - factorizable to pffft_min_fft_size() with factors 2, 3, 5

  **Call shape:**

  ```lm2
  math\transform\pffft\pffftd_is_valid_size(N := input_N; cplx := input_cplx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft_double.h:283](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L283) · [pffft_double.h:286](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L286)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_4829caf128e34c20).

- [`math\transform\pffftd_min_fft_size`](../../docs/core_catalog/bindings/math.lm2#L37622)

  simple helper to get minimum possible fft size

  **Call shape:**

  ```lm2
  math\transform\pffft\pffftd_min_fft_size(transform := input_transform)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft_double.h:280](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L280) · [pffft_double.h:281](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_cf0de83186bac8aa).

- [`math\transform\pffftd_nearest_transform_size`](../../docs/core_catalog/bindings/math.lm2#L38059)

  determine nearest valid transform size (by brute-force testing) - factorizable to pffft_min_fft_size() with factors 2, 3, 5.

  **Call shape:**

  ```lm2
  math\transform\pffft\pffftd_nearest_transform_size(N := input_N; cplx := input_cplx; higher := input_higher)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft_double.h:288](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L288) · [pffft_double.h:292](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L292)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_584b5da861efd983).

- [`math\transform\pffftd_new_setup`](../../docs/core_catalog/bindings/math.lm2#L38021)

  prepare for performing transforms of size N -- the returned PFFFTD_Setup structure is read-only so it can safely be shared by multiple concurrent threads.

  **Call shape:**

  ```lm2
  math\transform\pffft\pffftd_new_setup(N := input_N; transform := input_transform)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft_double.h:134](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L134) · [pffft_double.h:139](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_ea58aafe997c0eef).

- [`math\transform\pffftd_next_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L37651)

  simple helper to determine next power of 2 - without inexact/rounding floating point operations

  **Call shape:**

  ```lm2
  math\transform\pffft\pffftd_next_power_of_two(N := input_N)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft_double.h:297](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L297) · [pffft_double.h:300](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L300)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_7485ae620a95019d).

- [`math\transform\pffftd_simd_arch`](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_781b5fb639d7cc5f)

  return string identifier of used architecture (AVX/..)

  **Call form:** C99 f() does not establish the argument contract

  Source: [pffft_double.h:277](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L277) · [pffft_double.h:278](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_781b5fb639d7cc5f).

- [`math\transform\pffftd_simd_size`](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_08308df63450de47)

  return 4 or 1 wether support AVX instructions was enabled when building pffft-double.c

  **Call form:** C99 f() does not establish the argument contract

  Source: [pffft_double.h:274](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L274) · [pffft_double.h:275](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L275)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_08308df63450de47).

- [`math\transform\pffftd_transform`](../../docs/core_catalog/bindings/math.lm2#L37692)

  Perform a Fourier transform , The z-domain data is stored in the most efficient order for transforming it back, or using it for convolution. If you need to have its content sorted in the "usual" way, that is as an array of interleaved complex numbers, either use pffft_transform_ordered , or call pffft_zreorder after the forward fft, and before the backward fft.

  **Call shape:**

  ```lm2
  math\transform\pffft\pffftd_transform(setup := input_setup; input := input_input; output := input_output; work := input_work; direction := input_direction)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft_double.h:141](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L141) · [pffft_double.h:161](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_5362253430a56a22).

- [`math\transform\pffftd_transform_ordered`](../../docs/core_catalog/bindings/math.lm2#L37703)

  Similar to pffft_transform, but makes sure that the output is ordered as expected (interleaved complex numbers). This is similar to calling pffft_transform and then pffft_zreorder.

  **Call shape:**

  ```lm2
  math\transform\pffft\pffftd_transform_ordered(setup := input_setup; input := input_input; output := input_output; work := input_work; direction := input_direction)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft_double.h:163](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L163) · [pffft_double.h:170](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_a8d6ae5f8030bab3).

- [`math\transform\pffftd_zconvert_zp`](../../docs/core_catalog/bindings/math.lm2#L37671)

  Convert an unordered PFFFT_REAL forward-transform result (as produced by pffftd_transform(.., PFFFT_FORWARD)) into "zero-phase" form: imaginary vector lanes are zeroed, real lanes are multiplied by 'scaling' and normalized by 1/N. Useful for linear-phase FIR filters whose impulse response is centered at t = 0 with the left-hand taps wrapped around to the end of the transform block: their spectrum has no imaginary components. 'in' may alias 'out'.

  **Call shape:**

  ```lm2
  math\transform\pffft\pffftd_zconvert_zp(setup := input_setup; in := input_in; out := input_out; scaling := input_scaling)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft_double.h:228](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L228) · [pffft_double.h:253](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L253)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_cfd896b40ad5fd76).

- [`math\transform\pffftd_zconvolve`](../../docs/core_catalog/bindings/math.lm2#L37722)

  Perform a multiplication of the frequency components of dft_a and dft_b and put result in dft_ab, without accumulation and without scaling. The arrays should have been obtained with pffft_transform(.., PFFFT_FORWARD) and should *not* have been reordered with pffft_zreorder (otherwise just perform the operation yourself as the dft coefs are stored as interleaved complex numbers).

  **Call shape:**

  ```lm2
  math\transform\pffft\pffftd_zconvolve(setup := input_setup; dft_a := input_dft_a; dft_b := input_dft_b; dft_ab := input_dft_ab)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft_double.h:214](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L214) · [pffft_double.h:226](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L226)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_5da5784b4b91239c).

- [`math\transform\pffftd_zconvolve_accumulate`](../../docs/core_catalog/bindings/math.lm2#L37780)

  Perform a multiplication of the frequency components of dft_a and dft_b and accumulate them into dft_ab. The arrays should have been obtained with pffft_transform(.., PFFFT_FORWARD) and should not* have been reordered with pffft_zreorder (otherwise just perform the operation yourself as the dft coefs are stored as interleaved complex numbers).

  **Call shape:**

  ```lm2
  math\transform\pffft\pffftd_zconvolve_accumulate(setup := input_setup; dft_a := input_dft_a; dft_b := input_dft_b; dft_ab := input_dft_ab; scaling := input_scaling)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft_double.h:186](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L186) · [pffft_double.h:198](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_d6952572548f3dd4).

- [`math\transform\pffftd_zconvolve_no_accu`](../../docs/core_catalog/bindings/math.lm2#L37760)

  deprecated synonym for pffftd_zconvolve_scale()

  **Call shape:**

  ```lm2
  math\transform\pffft\pffftd_zconvolve_no_accu(setup := input_setup; dft_a := input_dft_a; dft_b := input_dft_b; dft_ab := input_dft_ab; scaling := input_scaling)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft_double.c:150](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/src/pffft_double.c#L150) · [pffft_double.h:269](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L269)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_cf0edb3ec8e6e267).

- [`math\transform\pffftd_zconvolve_scale`](../../docs/core_catalog/bindings/math.lm2#L37793)

  Perform a multiplication of the frequency components of dft_a and dft_b and put result in dft_ab. The arrays should have been obtained with pffft_transform(.., PFFFT_FORWARD) and should not* have been reordered with pffft_zreorder (otherwise just perform the operation yourself as the dft coefs are stored as interleaved complex numbers).

  **Call shape:**

  ```lm2
  math\transform\pffft\pffftd_zconvolve_scale(setup := input_setup; dft_a := input_dft_a; dft_b := input_dft_b; dft_ab := input_dft_ab; scaling := input_scaling)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft_double.h:200](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L200) · [pffft_double.h:212](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L212)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_abc7542406b96db3).

- [`math\transform\pffftd_zconvolve_zp`](../../docs/core_catalog/bindings/math.lm2#L37741)

  Frequency-domain multiply of an unordered PFFFT_REAL forward spectrum dft_x with a zero-phase filter spectrum dft_hzp produced by pffftd_zconvert_zp(): dft_ab = dft_x * dft_hzp. No accumulation. With a filter converted using scaling == 1, the pipeline pffftd_transform(x, FORWARD) -> zconvolve_zp() -> pffftd_transform(.., BACKWARD) yields the circular convolution at unit gain. All pointers may alias.

  **Call shape:**

  ```lm2
  math\transform\pffft\pffftd_zconvolve_zp(setup := input_setup; dft_x := input_dft_x; dft_hzp := input_dft_hzp; dft_ab := input_dft_ab)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft_double.h:255](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L255) · [pffft_double.h:267](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_a1632329012c18dc).

- [`math\transform\pffftd_zreorder`](../../docs/core_catalog/bindings/math.lm2#L37810)

  call pffft_zreorder(.., PFFFT_FORWARD) after pffft_transform(..., PFFFT_FORWARD) if you want to have the frequency components in the correct "canonical" order, as interleaved complex numbers.

  **Call shape:**

  ```lm2
  math\transform\pffft\pffftd_zreorder(setup := input_setup; input := input_input; output := input_output; direction := input_direction)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pffft_double.h:172](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L172) · [pffft_double.h:184](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L184)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_6d8f51fef65e0cd6).

<a id="example-capi_4488a19c73e22051"></a>
### Example: `math\transform\kiss_fft_next_fast_size`

Round a transform length up to a number factorable by 2, 3 and 5.

```lm2
Examples:
    usage:
        int: n 17
        return: int
        run:
            return: math\transform\kiss_fft_next_fast_size(n := n)
```

With these initialized values, the call in CODE is:

```lm2
C99Help_base_kissfft\Examples\usage\run()
```

The check expects the native result: `18`.

[LMX example](../../docs/core_catalog/bindings/base_kissfft.help.lm2#L41) · [LMX test](../../docs/core_catalog/bindings/base_kissfft.help.lm2#L53)

Test execution status: `NOT_RUN`.

The source checks cover these cases:

| Arguments | Result |
| --- | --- |
| `n := 17` | `18` |
| `n := 30` | `30` |

<a id="example-capi_59749e9a3e6b7a49"></a>
### Call template: `math\transform\pffft_next_power_of_two`

Round a requested working length of 17 upward to the next power of two.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        int: N
        return: int
        run:
            return: math\transform\pffft_next_power_of_two(N := N)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `N` | `17` — A positive input length well within the signed int range. |

Conditions of this example:

- This helper only rounds to a power of two. Before constructing a transform, still check the selected real/complex transform's supported minimum length and factorization.

The check expects the native result: `32`.

[LMX example](../../docs/core_catalog/bindings/numeric_extra_pffft.help.lm2#L47) · [LMX test](../../docs/core_catalog/bindings/numeric_extra_pffft.help.lm2#L60)

Test execution status: `NOT_RUN`.

<a id="purpose-wavelets"></a>
## Wavelet transforms

| Arguments | Meaning and use |
| --- | --- |
| `wt`, `object` | Prepared wavelet-transform object and decomposition settings. |
| `inp`, `oup`, `wavecoeff` | Input signal, reconstructed output signal and decomposition coefficients. |
| `siglength`, `N`, `J` | Signal sample count and decomposition level count. |
| `ext`, `extension`, `dwtop` | Boundary extension and DWT computation variant. |
| `dt`, `s0`, `dj` | Input-signal spacing, initial scale and CWT scale increment. |

- [`math\transform\cwt`](../../docs/core_catalog/bindings/math.lm2#L38406)

  **Call shape:**

  ```lm2
  math\transform\wavelib\cwt(wt := input_wt; inp := input_inp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:265](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_d675fb6f8a0a8996).

- [`math\transform\cwt_free`](../../docs/core_catalog/bindings/math.lm2#L38250)

  **Call shape:**

  ```lm2
  math\transform\wavelib\cwt_free(object := input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:307](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L307)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_bc0457d07f3f13ac).

- [`math\transform\cwt_init`](../../docs/core_catalog/bindings/math.lm2#L38480)

  **Call shape:**

  ```lm2
  math\transform\wavelib\cwt_init(wave := input_wave; param := input_param; siglength := input_siglength; dt := input_dt; J := input_J)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:169](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_de5b76bbc2a5a5df).

- [`math\transform\cwt_summary`](../../docs/core_catalog/bindings/math.lm2#L38258)

  **Call shape:**

  ```lm2
  math\transform\wavelib\cwt_summary(wt := input_wt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:295](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L295)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_a89e9ec527fed634).

- [`math\transform\dwt`](../../docs/core_catalog/bindings/math.lm2#L38735)

  **Call shape:**

  ```lm2
  math\transform\wavelib\dwt(wt := input_wt; inp := input_inp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:215](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_895eada2929b4390).

- [`math\transform\dwt2`](../../docs/core_catalog/bindings/math.lm2#L38639)

  **Call shape:**

  ```lm2
  math\transform\wavelib\dwt2(wt := input_wt; inp := input_inp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:271](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L271)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_91055192f2ec3460).

- [`math\transform\getCWTScaleLength`](../../docs/core_catalog/bindings/math.lm2#L38360)

  **LMX example:**

  ```lm2
  math\transform\wavelib\getCWTScaleLength(8)
  ```

  Source-grounded example from the component help. Expected result: 4. Execution: NOT_RUN.

  Source: [wavelib.h:269](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L269)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_083f8084ae837c48).

- [`math\transform\getDWTRecCoeff`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_0c1d0e18a62c03e8)

  **Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:49](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_0c1d0e18a62c03e8).

- [`math\transform\icwt`](../../docs/core_catalog/bindings/math.lm2#L38462)

  **Call shape:**

  ```lm2
  math\transform\wavelib\icwt(wt := input_wt; cwtop := input_cwtop)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:267](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_d6cd8b2ded2a6820).

- [`math\transform\idwt`](../../docs/core_catalog/bindings/math.lm2#L38758)

  **Call shape:**

  ```lm2
  math\transform\wavelib\idwt(wt := input_wt; dwtop := input_dwtop)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:217](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_5279029d14eeb6b2).

- [`math\transform\idwt2`](../../docs/core_catalog/bindings/math.lm2#L38684)

  **Call shape:**

  ```lm2
  math\transform\wavelib\idwt2(wt := input_wt; wavecoeff := input_wavecoeff; oup := input_oup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:273](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L273)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_f4b9fc531a026ab8).

- [`math\transform\imodwt`](../../docs/core_catalog/bindings/math.lm2#L38764)

  **Call shape:**

  ```lm2
  math\transform\wavelib\imodwt(wt := input_wt; dwtop := input_dwtop)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:235](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_a8e56604ba74221f).

- [`math\transform\imodwt2`](../../docs/core_catalog/bindings/math.lm2#L38691)

  **Call shape:**

  ```lm2
  math\transform\wavelib\imodwt2(wt := input_wt; wavecoeff := input_wavecoeff; oup := input_oup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:281](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_eb8b5adcab67359f).

- [`math\transform\modwt`](../../docs/core_catalog/bindings/math.lm2#L38741)

  **Call shape:**

  ```lm2
  math\transform\wavelib\modwt(wt := input_wt; inp := input_inp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:233](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4cbfdb077a9212a6).

- [`math\transform\modwt2`](../../docs/core_catalog/bindings/math.lm2#L38645)

  **Call shape:**

  ```lm2
  math\transform\wavelib\modwt2(wt := input_wt; inp := input_inp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:279](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L279)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_93500a763908665b).

- [`math\transform\modwtshrink`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_b0e045fa22c4dbad)

  **Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:35](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_b0e045fa22c4dbad).

- [`math\transform\setCWTPadding`](../../docs/core_catalog/bindings/math.lm2#L38451)

  **Call shape:**

  ```lm2
  math\transform\wavelib\setCWTPadding(wt := input_wt; pad := input_pad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:263](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L263)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_6480121d76a261bc).

- [`math\transform\setCWTScaleVector`](../../docs/core_catalog/bindings/math.lm2#L38423)

  **Call shape:**

  ```lm2
  math\transform\wavelib\setCWTScaleVector(wt := input_wt; scale := input_scale; J := input_J; s0 := input_s0; dj := input_dj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:261](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_2b8053aa691877ca).

- [`math\transform\setCWTScales`](../../docs/core_catalog/bindings/math.lm2#L38440)

  **Call shape:**

  ```lm2
  math\transform\wavelib\setCWTScales(wt := input_wt; s0 := input_s0; dj := input_dj; type := input_type; power := input_power)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:259](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L259)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4fc875d5f0ca72b6).

- [`math\transform\setDWT2Extension`](../../docs/core_catalog/bindings/math.lm2#L38627)

  **Call shape:**

  ```lm2
  math\transform\wavelib\setDWT2Extension(wt := input_wt; extension := input_extension)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:245](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L245)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_a96fe56d3993c3d2).

- [`math\transform\setDWTExtension`](../../docs/core_catalog/bindings/math.lm2#L38724)

  **Call shape:**

  ```lm2
  math\transform\wavelib\setDWTExtension(wt := input_wt; extension := input_extension)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:239](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L239)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_b82e62778c552dbe).

<a id="example-capi_083f8084ae837c48"></a>
### Example: `math\transform\getCWTScaleLength`

Compute the default CWT scale count for eight input samples.

```lm2
Examples:
    usage:
        int: N 8
        return: int
        run:
            return: math\transform\getCWTScaleLength(N := N)
```

With these initialized values, the call in CODE is:

```lm2
C99Help_base_wavelib\Examples\usage\run()
```

The check expects the native result: `4`.

[LMX example](../../docs/core_catalog/bindings/base_wavelib.help.lm2#L41) · [LMX test](../../docs/core_catalog/bindings/base_wavelib.help.lm2#L53)

Test execution status: `NOT_RUN`.

<a id="purpose-plans"></a>
## Plans, sizes and workspace

Plans and work buffers are created for a selected size and format. Check the permitted length and choose the next suitable size before allocating storage.

| Arguments | Meaning and use |
| --- | --- |
| `wt`, `obj`, `object` | Plan object whose settings are read/changed or storage released. |
| `wname`, `wave`, `method`, `extension`, `J`, `siglength`, `N` | Wavelet, method, boundary extension, decomposition levels and signal length. |
| `inp`, `signal`, `X`, `Y`, `wavecoeffs`, `coeffs`, `rows` | Input signal/matrix and coefficients; `rows` specifies the row count for 2D processing. |
| `denoised`, `thresh`, `level` | Denoised output signal, threshold method and selected level. |

- [`math\transform\conv_init`](../../docs/core_catalog/bindings/math.lm2#L38371)

  **Call shape:**

  ```lm2
  math\transform\wavelib\conv_init(N := input_N; L := input_L)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:74](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_211e472aa0d2e50a).

- [`math\transform\denoise`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_d610d69a996555e0)

  **Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:37](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_d610d69a996555e0).

- [`math\transform\denoise_free`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_9642732f986c3705)

  **Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:47](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_9642732f986c3705).

- [`math\transform\denoise_init`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_db1209f59b05c66c)

  **Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:15](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L15)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_db1209f59b05c66c).

- [`math\transform\dispWT2Coeffs`](../../docs/core_catalog/bindings/math.lm2#L38861)

  **Call shape:**

  ```lm2
  math\transform\wavelib\dispWT2Coeffs(A := input_A; row := input_row; col := input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:285](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_f6555ebbfb3adab5).

- [`math\transform\dwpt`](../../docs/core_catalog/bindings/math.lm2#L38576)

  **Call shape:**

  ```lm2
  math\transform\wavelib\dwpt(wt := input_wt; inp := input_inp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:223](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_43f032a6b968a7fa).

- [`math\transform\getDWPTCoeffs`](../../docs/core_catalog/bindings/math.lm2#L38605)

  **Call shape:**

  ```lm2
  math\transform\wavelib\getDWPTCoeffs(wt := input_wt; X := input_X; Y := input_Y; coeffs := input_coeffs; N := input_N)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:257](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L257)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_e570752fc1ab069e).

- [`math\transform\getDWPTNodelength`](../../docs/core_catalog/bindings/math.lm2#L38588)

  **Call shape:**

  ```lm2
  math\transform\wavelib\getDWPTNodelength(wt := input_wt; X := input_X)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:255](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L255)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4a1f3d25be4691a1).

- [`math\transform\getDWTmra`](../../docs/core_catalog/bindings/math.lm2#L38785)

  **Call shape:**

  ```lm2
  math\transform\wavelib\getDWTmra(wt := input_wt; wavecoeffs := input_wavecoeffs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:219](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L219)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_868cb5a788edd286).

- [`math\transform\getMODWTmra`](../../docs/core_catalog/bindings/math.lm2#L38791)

  **Call shape:**

  ```lm2
  math\transform\wavelib\getMODWTmra(wt := input_wt; wavecoeffs := input_wavecoeffs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:237](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L237)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4e368fa64c89e437).

- [`math\transform\getSWTmra`](../../docs/core_catalog/bindings/math.lm2#L38797)

  **Call shape:**

  ```lm2
  math\transform\wavelib\getSWTmra(wt := input_wt; wavecoeffs := input_wavecoeffs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:231](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L231)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_b2f5e120252935c9).

- [`math\transform\getWT2Coeffs`](../../docs/core_catalog/bindings/math.lm2#L38671)

  **Call shape:**

  ```lm2
  math\transform\wavelib\getWT2Coeffs(wt := input_wt; wcoeffs := input_wcoeffs; level := input_level; type := input_type; rows := input_rows; cols := input_cols)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:283](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_7decb97f79f1ddb0).

- [`math\transform\getWTREECoeffs`](../../docs/core_catalog/bindings/math.lm2#L38848)

  **Call shape:**

  ```lm2
  math\transform\wavelib\getWTREECoeffs(wt := input_wt; X := input_X; Y := input_Y; coeffs := input_coeffs; N := input_N)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:253](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L253)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_60ebd134b37cc450).

- [`math\transform\getWTREENodelength`](../../docs/core_catalog/bindings/math.lm2#L38831)

  **Call shape:**

  ```lm2
  math\transform\wavelib\getWTREENodelength(wt := input_wt; X := input_X)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:251](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L251)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_beeaeb65e382cfa3).

- [`math\transform\idwpt`](../../docs/core_catalog/bindings/math.lm2#L38616)

  **Call shape:**

  ```lm2
  math\transform\wavelib\idwpt(wt := input_wt; dwtop := input_dwtop)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:225](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L225)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_9db07e5a0b125fec).

- [`math\transform\iswt`](../../docs/core_catalog/bindings/math.lm2#L38774)

  **Call shape:**

  ```lm2
  math\transform\wavelib\iswt(wt := input_wt; swtop := input_swtop)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:229](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L229)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_d5e7efd9b40849da).

- [`math\transform\iswt2`](../../docs/core_catalog/bindings/math.lm2#L38703)

  **Call shape:**

  ```lm2
  math\transform\wavelib\iswt2(wt := input_wt; wavecoeffs := input_wavecoeffs; oup := input_oup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:277](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_5f9fa70e79c28176).

- [`math\transform\kfc_cleanup`](../../docs/core_catalog/bindings/math.lm2#L37567)

  free all cached objects

  **Call shape:**

  ```lm2
  math\transform\kissfft\kfc_cleanup()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [kfc.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L47) · [kfc.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_99508543c44899a0).

- [`math\transform\mad`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_953e0b2b1aed8f89)

  **Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:52](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_953e0b2b1aed8f89).

- [`math\transform\setDWPTEntropy`](../../docs/core_catalog/bindings/math.lm2#L38565)

  **Call shape:**

  ```lm2
  math\transform\wavelib\setDWPTEntropy(wt := input_wt; entropy := input_entropy; eparam := input_eparam)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:247](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_a065b04b72bbe16a).

- [`math\transform\setDWPTExtension`](../../docs/core_catalog/bindings/math.lm2#L38552)

  **Call shape:**

  ```lm2
  math\transform\wavelib\setDWPTExtension(wt := input_wt; extension := input_extension)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:243](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4c62ac78d2aa3162).

- [`math\transform\setDenoiseMethod`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_48c76368f5cc260a)

  **Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:39](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_48c76368f5cc260a).

- [`math\transform\setDenoiseParameters`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_91b5dfa30ee38f07)

  **Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:45](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_91b5dfa30ee38f07).

- [`math\transform\setDenoiseWTExtension`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4c3dca67b4a11b16)

  **Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:43](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4c3dca67b4a11b16).

- [`math\transform\setDenoiseWTMethod`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4590f3bda001078f)

  **Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:41](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4590f3bda001078f).

- [`math\transform\setWTConv`](../../docs/core_catalog/bindings/math.lm2#L38714)

  **Call shape:**

  ```lm2
  math\transform\wavelib\setWTConv(wt := input_wt; cmethod := input_cmethod)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:249](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L249)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_e417438a54aed4ef).

- [`math\transform\setWTREEExtension`](../../docs/core_catalog/bindings/math.lm2#L38808)

  **Call shape:**

  ```lm2
  math\transform\wavelib\setWTREEExtension(wt := input_wt; extension := input_extension)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:241](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_d7beeea8e21e2cf4).

- [`math\transform\sureshrink`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_b628ba5f93808aad)

  **Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:33](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_b628ba5f93808aad).

- [`math\transform\swt`](../../docs/core_catalog/bindings/math.lm2#L38747)

  **Call shape:**

  ```lm2
  math\transform\wavelib\swt(wt := input_wt; inp := input_inp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:227](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L227)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_b772e5a05fcfeb27).

- [`math\transform\swt2`](../../docs/core_catalog/bindings/math.lm2#L38651)

  **Call shape:**

  ```lm2
  math\transform\wavelib\swt2(wt := input_wt; inp := input_inp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:275](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L275)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_9c91e9acabef4a4c).

- [`math\transform\visushrink`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_70adcb569b4fe9bf)

  **Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:31](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_70adcb569b4fe9bf).

- [`math\transform\wave_free`](../../docs/core_catalog/bindings/math.lm2#L38285)

  **Call shape:**

  ```lm2
  math\transform\wavelib\wave_free(object := input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:299](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L299)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_a03d2a1a7379fb65).

- [`math\transform\wave_init`](../../docs/core_catalog/bindings/math.lm2#L38268)

  **Call shape:**

  ```lm2
  math\transform\wavelib\wave_init(wname := input_wname)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:29](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_32b928228bb44578).

- [`math\transform\wave_summary`](../../docs/core_catalog/bindings/math.lm2#L38277)

  **Call shape:**

  ```lm2
  math\transform\wavelib\wave_summary(obj := input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:287](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L287)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_8769c93ac9a85ba3).

- [`math\transform\wpt_free`](../../docs/core_catalog/bindings/math.lm2#L38294)

  **Call shape:**

  ```lm2
  math\transform\wavelib\wpt_free(object := input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:305](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_163639cb77e47a2a).

- [`math\transform\wpt_init`](../../docs/core_catalog/bindings/math.lm2#L38528)

  **Call shape:**

  ```lm2
  math\transform\wavelib\wpt_init(wave := input_wave; siglength := input_siglength; J := input_J)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:139](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_6b5751ec676b5fc7).

- [`math\transform\wpt_summary`](../../docs/core_catalog/bindings/math.lm2#L38302)

  **Call shape:**

  ```lm2
  math\transform\wavelib\wpt_summary(wt := input_wt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:293](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L293)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_acd1d5ad4a3e735e).

- [`math\transform\wt2_free`](../../docs/core_catalog/bindings/math.lm2#L38311)

  **Call shape:**

  ```lm2
  math\transform\wavelib\wt2_free(wt := input_wt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:309](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L309)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_496716d982e9e6dc).

- [`math\transform\wt2_init`](../../docs/core_catalog/bindings/math.lm2#L38514)

  **Call shape:**

  ```lm2
  math\transform\wavelib\wt2_init(wave := input_wave; method := input_method; rows := input_rows; cols := input_cols; J := input_J)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:196](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L196)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_e417b9633363c89d).

- [`math\transform\wt2_summary`](../../docs/core_catalog/bindings/math.lm2#L38316)

  **Call shape:**

  ```lm2
  math\transform\wavelib\wt2_summary(wt := input_wt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:297](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L297)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_21eee4040705c64e).

- [`math\transform\wt_free`](../../docs/core_catalog/bindings/math.lm2#L38325)

  **Call shape:**

  ```lm2
  math\transform\wavelib\wt_free(object := input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:301](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L301)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_b2b384b494bafc16).

- [`math\transform\wt_init`](../../docs/core_catalog/bindings/math.lm2#L38496)

  **Call shape:**

  ```lm2
  math\transform\wavelib\wt_init(wave := input_wave; method := input_method; siglength := input_siglength; J := input_J)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:86](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_5376050f6d67c1a1).

- [`math\transform\wt_summary`](../../docs/core_catalog/bindings/math.lm2#L38333)

  **Call shape:**

  ```lm2
  math\transform\wavelib\wt_summary(wt := input_wt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:289](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L289)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_32fcd698d8ec8ca5).

- [`math\transform\wtree`](../../docs/core_catalog/bindings/math.lm2#L38819)

  **Call shape:**

  ```lm2
  math\transform\wavelib\wtree(wt := input_wt; inp := input_inp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:221](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L221)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_1728cff4783058d9).

- [`math\transform\wtree_free`](../../docs/core_catalog/bindings/math.lm2#L38342)

  **Call shape:**

  ```lm2
  math\transform\wavelib\wtree_free(object := input_object)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:303](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L303)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4c69c8588e95ea15).

- [`math\transform\wtree_init`](../../docs/core_catalog/bindings/math.lm2#L38541)

  **Call shape:**

  ```lm2
  math\transform\wavelib\wtree_init(wave := input_wave; siglength := input_siglength; J := input_J)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:112](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_3cdd0875904a0ed8).

- [`math\transform\wtree_summary`](../../docs/core_catalog/bindings/math.lm2#L38350)

  **Call shape:**

  ```lm2
  math\transform\wavelib\wtree_summary(wt := input_wt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [wavelib.h:291](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_d1a6083cb1671f35).

[All operator groups](../operators.en.md)
