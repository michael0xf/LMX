# Signal transforms

Signal transforms — the KISS FFT, PFFFT and wavelib libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\transform`.

Choose length, direction and real or complex format before transforming data. Repeated transforms of the same size use a prepared plan. Wavelet transforms additionally select a wavelet and decomposition levels.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| KISS FFT | [Help](../../docs/core_catalog/bindings/base_kissfft.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_kissfft.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L39877) | Small mixed-radix Fourier transforms. |
| wavelib | [Help](../../docs/core_catalog/bindings/base_wavelib.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_wavelib.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L40925) | Discrete, packet and continuous wavelet transforms. |
| PFFFT | [Help](../../docs/core_catalog/bindings/numeric_extra_pffft.help.lm2) · [Example](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L40196) | Single- and double-precision FFT support with aligned buffers and transform-specific size restrictions. |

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

- [`math\transform\fft_init`](../../docs/core_catalog/bindings/math.lm2#L41035)

  hsfft.c

  **Call shape [`fft_init`](../../docs/core_catalog/bindings/math.lm2#L41035):**

  ```lm2
  math\transform\wavelib\fft_init(input_N input_sgn)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Created on: Apr 14, 2013
  Author: Rafat Hussain

  </details>

  **C implementation:** [hsfft.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fhsfft.c&lang=en#line-11)

  Source: [hsfft.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fhsfft.c&lang=en#line-1) · [wavelib.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-52) · [LMX adapter: math.lm2:41027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41027)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_f17cead4809255ae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:52 (wavelib: fft_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-52) · [LMX adapter: math.lm2:41027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41027)

- [`math\transform\fft_real_init`](../../docs/core_catalog/bindings/math.lm2#L41047)

  real.c

  **Call shape [`fft_real_init`](../../docs/core_catalog/bindings/math.lm2#L41047):**

  ```lm2
  math\transform\wavelib\fft_real_init(input_N input_sgn)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Created on: Apr 20, 2013
  Author: Rafat Hussain

  </details>

  **C implementation:** [real.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Freal.c&lang=en#line-10)

  Source: [real.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Freal.c&lang=en#line-1) · [wavelib.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-65) · [LMX adapter: math.lm2:41039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41039)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_f9816f5992956126).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:65 (wavelib: fft_real_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-65) · [LMX adapter: math.lm2:41039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41039)

- [`math\transform\kfc_fft`](../../docs/core_catalog/bindings/math.lm2#L40031)

  forward complex FFT

  **Call shape [`kfc_fft`](../../docs/core_catalog/bindings/math.lm2#L40031):**

  ```lm2
  math\transform\kissfft\kfc_fft(input_nfft input_fin input_fout)
  ```

  **C implementation:** [kfc.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.c&lang=en#line-75)

  Source: [kfc.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.h&lang=en#line-42) · [LMX adapter: math.lm2:40022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40022) · [kfc.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.h&lang=en#line-43) · [LMX adapter: math.lm2:40022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40022)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_efbe456a765fdfa1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kfc_ifft`](../../docs/core_catalog/bindings/math.lm2#L40039)

  reverse complex FFT

  **Call shape [`kfc_ifft`](../../docs/core_catalog/bindings/math.lm2#L40039):**

  ```lm2
  math\transform\kissfft\kfc_ifft(input_nfft input_fin input_fout)
  ```

  **C implementation:** [kfc.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.c&lang=en#line-80)

  Source: [kfc.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.h&lang=en#line-44) · [LMX adapter: math.lm2:40022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40022) · [kfc.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.h&lang=en#line-45) · [LMX adapter: math.lm2:40022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40022)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_4d486dcd91cde067).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fft`](../../docs/core_catalog/bindings/math.lm2#L40054)

  kiss_fft(cfg,in_out_buf)

  **Call shape [`kiss_fft`](../../docs/core_catalog/bindings/math.lm2#L40054):**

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

  **C implementation:** [kiss_fft.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=en#line-397)

  Source: [kiss_fft.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=en#line-119) · [LMX adapter: math.lm2:40044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40044) · [kiss_fft.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=en#line-129) · [LMX adapter: math.lm2:40044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40044)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_fe71bec71a4ba0fb).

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

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fkissfft-linear-convolution.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fkissfft-linear-convolution.lm3&lang=en&ref=main#line-1)

- [`math\transform\kiss_fft_alloc`](../../docs/core_catalog/bindings/math.lm2#L40001)

  kiss_fft_alloc

  **Call shape [`kiss_fft_alloc`](../../docs/core_catalog/bindings/math.lm2#L40001):**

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

  **C implementation:** [kiss_fft.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=en#line-337)

  Source: [kiss_fft.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=en#line-330) · [kiss_fft.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=en#line-94) · [LMX adapter: math.lm2:39988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39988)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_8318dc5908d4364d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fft_cleanup`](../../docs/core_catalog/bindings/math.lm2#L40163)

  Cleans up some memory that gets managed internally. Not necessary to call, but it might clean up your compiler output to call this before you exit.

  **Call shape [`kiss_fft_cleanup`](../../docs/core_catalog/bindings/math.lm2#L40163):**

  ```lm2
  math\transform\kissfft\kiss_fft_cleanup()
  ```

  **C implementation:** [kiss_fft.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=en#line-403)

  Source: [kiss_fft.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=en#line-140) · [LMX adapter: math.lm2:40151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40151) · [kiss_fft.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=en#line-144) · [LMX adapter: math.lm2:40151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40151)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_6b5e51bf4cb6ae9f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fft_next_fast_size`](../../docs/core_catalog/bindings/math.lm2#L39886)

  Returns the smallest integer k, such that k>=n and k has only "fast" factors (2,3,5)

  **LMX example:**

  ```lm2
  math\transform\kissfft\kiss_fft_next_fast_size(17)
  ```

  Expected result — `18`.

  **Call shape [`kiss_fft_next_fast_size`](../../docs/core_catalog/bindings/math.lm2#L39886):**

  ```lm2
  math\transform\kissfft\kiss_fft_next_fast_size(input_n)
  ```

  **C implementation:** [kiss_fft.c:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=en#line-408)

  Source: [kiss_fft.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=en#line-147) · [LMX adapter: math.lm2:39880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39880) · [kiss_fft.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=en#line-150) · [LMX adapter: math.lm2:39880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39880)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_4488a19c73e22051).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fft_stride`](../../docs/core_catalog/bindings/math.lm2#L40071)

  A more generic version of the above function. It reads its input from every Nth sample.

  **Call shape [`kiss_fft_stride`](../../docs/core_catalog/bindings/math.lm2#L40071):**

  ```lm2
  math\transform\kissfft\kiss_fft_stride(input_cfg input_fin input_fout input_fin_stride)
  ```

  **C implementation:** [kiss_fft.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=en#line-371)

  Source: [kiss_fft.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=en#line-131) · [LMX adapter: math.lm2:40059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40059) · [kiss_fft.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.h&lang=en#line-134) · [LMX adapter: math.lm2:40059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40059)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_55a4d7c587d73fca).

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

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fkissfft-interleaved-channels.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fkissfft-interleaved-channels.lm3&lang=en&ref=main#line-1)

- [`math\transform\kiss_fftnd`](../../docs/core_catalog/bindings/math.lm2#L40086)

  This works by tackling one dimension at a time.

  **Call shape [`kiss_fftnd`](../../docs/core_catalog/bindings/math.lm2#L40086):**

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

  **C implementation:** [kiss_fftnd.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftnd.c&lang=en#line-156)

  Source: [kiss_fftnd.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftnd.c&lang=en#line-94) · [kiss_fftnd.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftnd.h&lang=en#line-21) · [LMX adapter: math.lm2:40076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40076)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_c4861bb39d1b570d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fftnd_alloc`](../../docs/core_catalog/bindings/math.lm2#L39965)

  **Call shape [`kiss_fftnd_alloc`](../../docs/core_catalog/bindings/math.lm2#L39965):**

  ```lm2
  math\transform\kissfft\kiss_fftnd_alloc(input_dims input_ndims input_inverse_fft input_mem input_lenmem)
  ```

  **C implementation:** [kiss_fftnd.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftnd.c&lang=en#line-20)

  Source: [kiss_fftnd.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftnd.h&lang=en#line-20) · [LMX adapter: math.lm2:39951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39951)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_e00b29335be3d451).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fftndr`](../../docs/core_catalog/bindings/math.lm2#L40117)

  dims[0] must be even

  **Call shape [`kiss_fftndr`](../../docs/core_catalog/bindings/math.lm2#L40117):**

  ```lm2
  math\transform\kissfft\kiss_fftndr(input_cfg input_timedata input_freqdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If you don't care to allocate space, use mem = lenmem = NULL

  </details>

  **C implementation:** [kiss_fftndr.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.c&lang=en#line-74)

  Source: [kiss_fftndr.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.h&lang=en#line-24) · [LMX adapter: math.lm2:40107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40107) · [kiss_fftndr.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.h&lang=en#line-31) · [LMX adapter: math.lm2:40107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40107)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_4ca8e1bfccf3006f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fftndr_alloc`](../../docs/core_catalog/bindings/math.lm2#L39983)

  **Call shape [`kiss_fftndr_alloc`](../../docs/core_catalog/bindings/math.lm2#L39983):**

  ```lm2
  math\transform\kissfft\kiss_fftndr_alloc(input_dims input_ndims input_inverse_fft input_mem input_lenmem)
  ```

  **C implementation:** [kiss_fftndr.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.c&lang=en#line-30)

  Source: [kiss_fftndr.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.h&lang=en#line-23) · [LMX adapter: math.lm2:39969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-39969)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_853c2de1df470a8e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fftndri`](../../docs/core_catalog/bindings/math.lm2#L40102)

  input timedata has dims[0] X dims[1] X ... X dims[ndims-1] scalar points output freqdata has dims[0] X dims[1] X ... X dims[ndims-1]/2+1 complex points

  **Call shape [`kiss_fftndri`](../../docs/core_catalog/bindings/math.lm2#L40102):**

  ```lm2
  math\transform\kissfft\kiss_fftndri(input_cfg input_freqdata input_timedata)
  ```

  **C implementation:** [kiss_fftndr.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.c&lang=en#line-100)

  Source: [kiss_fftndr.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.h&lang=en#line-35) · [LMX adapter: math.lm2:40091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40091) · [kiss_fftndr.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.h&lang=en#line-40) · [LMX adapter: math.lm2:40091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40091)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_4214401cc8fa50ce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fftr`](../../docs/core_catalog/bindings/math.lm2#L40147)

  nfft must be even

  **Call shape [`kiss_fftr`](../../docs/core_catalog/bindings/math.lm2#L40147):**

  ```lm2
  math\transform\kissfft\kiss_fftr(input_cfg input_timedata input_freqdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If you don't care to allocate space, use mem = lenmem = NULL

  </details>

  **C implementation:** [kiss_fftr.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.c&lang=en#line-63)

  Source: [kiss_fftr.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.h&lang=en#line-30) · [LMX adapter: math.lm2:40137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40137) · [kiss_fftr.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.h&lang=en#line-37) · [LMX adapter: math.lm2:40137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40137)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_a3e765d3dfc10e81).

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

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fkissfft-real-tone.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fkissfft-real-tone.lm3&lang=en&ref=main#line-1)

- [`math\transform\kiss_fftr_alloc`](../../docs/core_catalog/bindings/math.lm2#L40017)

  **Call shape [`kiss_fftr_alloc`](../../docs/core_catalog/bindings/math.lm2#L40017):**

  ```lm2
  math\transform\kissfft\kiss_fftr_alloc(input_nfft input_inverse_fft input_mem input_lenmem)
  ```

  **C implementation:** [kiss_fftr.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.c&lang=en#line-21)

  Source: [kiss_fftr.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.h&lang=en#line-29) · [LMX adapter: math.lm2:40005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40005)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_1bd7eeaf6e1b9b01).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fftri`](../../docs/core_catalog/bindings/math.lm2#L40132)

  input timedata has nfft scalar points output freqdata has nfft/2+1 complex points

  **Call shape [`kiss_fftri`](../../docs/core_catalog/bindings/math.lm2#L40132):**

  ```lm2
  math\transform\kissfft\kiss_fftri(input_cfg input_freqdata input_timedata)
  ```

  **C implementation:** [kiss_fftr.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.c&lang=en#line-119)

  Source: [kiss_fftr.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.h&lang=en#line-38) · [LMX adapter: math.lm2:40122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40122) · [kiss_fftr.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.h&lang=en#line-43) · [LMX adapter: math.lm2:40122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40122)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_f184bbf783bbdf1e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\pffastconv_apply`](../../docs/core_catalog/bindings/math.lm2#L40366)

  Perform the fast convolution.

  **Call shape [`pffastconv_apply`](../../docs/core_catalog/bindings/math.lm2#L40366):**

  ```lm2
  math\transform\pffft\pffastconv_apply(input_s input_input input_inputLen input_output input_applyFlush)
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

  **C implementation:** [pffastconv.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=en#line-142)

  Source: [pffastconv.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=en#line-149) · [LMX adapter: math.lm2:40351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40351) · [pffastconv.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=en#line-174) · [LMX adapter: math.lm2:40351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40351)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_8e7e537cd920f1cf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffastconv.h:174 (pffft: pffastconv_apply)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=en#line-174) · [LMX adapter: math.lm2:40351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40351)

- [`math\transform\pffastconv_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L40797)

  **Call shape [`pffastconv_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L40797):**

  ```lm2
  math\transform\pffft\pffastconv_destroy_setup(input_arg1)
  ```

  **C implementation:** [pffastconv.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=en#line-128)

  Source: [pffastconv.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=en#line-147) · [LMX adapter: math.lm2:40792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40792) · [pffastconv.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=en#line-128)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_afff1c9f7173eae8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffastconv.h:147 (pffft: pffastconv_destroy_setup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=en#line-147) · [LMX adapter: math.lm2:40792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40792)

- [`math\transform\pffastconv_free`](../../docs/core_catalog/bindings/math.lm2#L40777)

  **Call shape [`pffastconv_free`](../../docs/core_catalog/bindings/math.lm2#L40777):**

  ```lm2
  math\transform\pffft\pffastconv_free(input_arg1)
  ```

  **C implementation:** [pffastconv.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=en#line-32)

  Source: [pffastconv.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=en#line-177) · [LMX adapter: math.lm2:40773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40773) · [pffastconv.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_23848ec2258efce2).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffastconv.h:177 (pffft: pffastconv_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=en#line-177) · [LMX adapter: math.lm2:40773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40773)

- [`math\transform\pffastconv_malloc`](../../docs/core_catalog/bindings/math.lm2#L40826)

  detect compiler flavour

  **Call shape [`pffastconv_malloc`](../../docs/core_catalog/bindings/math.lm2#L40826):**

  ```lm2
  math\transform\pffft\pffastconv_malloc(input_nb_bytes)
  ```

  **C implementation:** [pffastconv.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=en#line-27)

  Source: [pffastconv.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=en#line-18) · [pffastconv.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=en#line-176) · [LMX adapter: math.lm2:40820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40820)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_096bbfdadcade5ba).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffastconv.h:176 (pffft: pffastconv_malloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=en#line-176) · [LMX adapter: math.lm2:40820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40820)

- [`math\transform\pffastconv_new_setup`](../../docs/core_catalog/bindings/math.lm2#L40274)

  prepare for performing fast convolution(s) of 'filterLen' with input 'blockLen'. The output 'blockLen' might be bigger to allow the fast convolution.

  **Call shape [`pffastconv_new_setup`](../../docs/core_catalog/bindings/math.lm2#L40274):**

  ```lm2
  math\transform\pffft\pffastconv_new_setup(input_filterCoeffs input_filterLen input_blockLen input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  'flags' are bitmask over the 'pffastconv_flags_t' enum.

  PFFASTCONV_Setup structure can't be shared accross multiple filters
  or concurrent threads.

  </details>

  **C implementation:** [pffastconv.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=en#line-57)

  Source: [pffastconv.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=en#line-136) · [LMX adapter: math.lm2:40258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40258) · [pffastconv.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=en#line-145) · [LMX adapter: math.lm2:40258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40258)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_0a335932014b1ae5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffastconv.h:145 (pffft: pffastconv_new_setup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=en#line-145) · [LMX adapter: math.lm2:40258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40258)

- [`math\transform\pffastconv_simd_size`](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_9c5dbab43042a659)

  return 4 or 1 wether support SSE/Altivec instructions was enabled when building pffft.c

  **Call form `pffastconv_simd_size`:** C99 f() does not establish the argument contract

  **C implementation:** [pffastconv.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=en#line-37)

  Source: [pffastconv.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=en#line-179) · [LMX description: numeric_extra_pffft.lmx:49](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=en#line-49) · [pffastconv.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=en#line-180) · [LMX description: numeric_extra_pffft.lmx:49](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_9c5dbab43042a659).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffastconv.h:180 (pffft: pffastconv_simd_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffastconv.h&lang=en#line-180) · [LMX description: numeric_extra_pffft.lmx:49](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=en#line-49)

- [`math\transform\pffft_aligned_free`](../../docs/core_catalog/bindings/math.lm2#L40782)

  **Call shape [`pffft_aligned_free`](../../docs/core_catalog/bindings/math.lm2#L40782):**

  ```lm2
  math\transform\pffft\pffft_aligned_free(input_arg1)
  ```

  **C implementation:** [pffft_common.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-48)

  Source: [pffft.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-320) · [LMX adapter: math.lm2:40773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40773) · [pffft_common.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-48)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_625135b660c577ff).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:320 (pffft: pffft_aligned_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-320) · [LMX adapter: math.lm2:40773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40773)

- [`math\transform\pffft_aligned_malloc`](../../docs/core_catalog/bindings/math.lm2#L40833)

  the float buffers must have the correct alignment (16-byte boundary on intel and powerpc). This function may be used to obtain such correctly aligned buffers.

  **Call shape [`pffft_aligned_malloc`](../../docs/core_catalog/bindings/math.lm2#L40833):**

  ```lm2
  math\transform\pffft\pffft_aligned_malloc(input_nb_bytes)
  ```

  **C implementation:** [pffft_common.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-47)

  Source: [pffft.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-314) · [LMX adapter: math.lm2:40820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40820) · [pffft.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-319) · [LMX adapter: math.lm2:40820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40820)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_3c43fd9c8cec40c2).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:319 (pffft: pffft_aligned_malloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-319) · [LMX adapter: math.lm2:40820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40820)

- [`math\transform\pffft_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L40815)

  **Call shape [`pffft_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L40815):**

  ```lm2
  math\transform\pffft\pffft_destroy_setup(input_arg1)
  ```

  **Implementation in header:** [pffft_priv_impl.h:2200 (FUNC_DESTROY)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2200) · [LMX adapter: math.lm2:40811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40811)

  Source: [pffft.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-135) · [LMX adapter: math.lm2:40811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40811)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_bb07286e208ce8a1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:135 (pffft: pffft_destroy_setup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-135) · [LMX adapter: math.lm2:40811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40811)

- [`math\transform\pffft_is_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40235)

  simple helper to determine if power of 2 - returns bool

  **Call shape [`pffft_is_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40235):**

  ```lm2
  math\transform\pffft\pffft_is_power_of_two(input_N)
  ```

  <a id="worked-capi_188a6ab40bb54de2"></a>
  **LMX example · `pffft_is_power_of_two`**

  Check whether a block length of 768 is a power of two.

  ```lm2
  BlockLength:
      return: int
      run:
          int: samples := 768
          return: math\transform\pffft\pffft_is_power_of_two(samples)
  ```

  The result is 0. The length falls between 512 and 1,024.

  **C implementation:** [pffft_common.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-50)

  Source: [pffft.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-299) · [LMX adapter: math.lm2:40229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40229) · [pffft.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-300) · [LMX adapter: math.lm2:40229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40229)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_188a6ab40bb54de2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:300 (pffft: pffft_is_power_of_two)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-300) · [LMX adapter: math.lm2:40229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40229)

- [`math\transform\pffft_is_valid_size`](../../docs/core_catalog/bindings/math.lm2#L40288)

  simple helper to determine size N is valid - factorizable to pffft_min_fft_size() with factors 2, 3, 5 returns bool

  **Call shape [`pffft_is_valid_size`](../../docs/core_catalog/bindings/math.lm2#L40288):**

  ```lm2
  math\transform\pffft\pffft_is_valid_size(input_N input_cplx)
  ```

  **Implementation in header:** [pffft_priv_impl.h:91 (FUNC_IS_VALID_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-91) · [LMX adapter: math.lm2:40279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40279)

  Source: [pffft.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-302) · [LMX adapter: math.lm2:40279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40279) · [pffft.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-306) · [LMX adapter: math.lm2:40279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40279)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_a3e174b4f11c18dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:306 (pffft: pffft_is_valid_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-306) · [LMX adapter: math.lm2:40279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40279)

- [`math\transform\pffft_min_fft_size`](../../docs/core_catalog/bindings/math.lm2#L40762)

  simple helper to get minimum possible fft size

  **Call shape [`pffft_min_fft_size`](../../docs/core_catalog/bindings/math.lm2#L40762):**

  ```lm2
  math\transform\pffft\pffft_min_fft_size(input_transform)
  ```

  <a id="worked-capi_9e60a93b1dd3493c"></a>
  **LMX example · `pffft_min_fft_size`**

  Compare the result of `pffft_min_fft_size` with a threshold of 16, including the boundary.

  ```lm2
  int: measured := math\transform\pffft\pffft_min_fft_size(transform)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **Implementation in header:** [pffft_priv_impl.h:78 (FUNC_MIN_FFT_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-78) · [LMX adapter: math.lm2:40756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40756)

  Source: [pffft.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-291) · [LMX adapter: math.lm2:40756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40756) · [pffft.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-292) · [LMX adapter: math.lm2:40756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40756)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_9e60a93b1dd3493c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:292 (pffft: pffft_min_fft_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-292) · [LMX adapter: math.lm2:40756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40756)

- [`math\transform\pffft_nearest_transform_size`](../../docs/core_catalog/bindings/math.lm2#L40337)

  determine nearest valid transform size (by brute-force testing) - factorizable to pffft_min_fft_size() with factors 2, 3, 5.

  **Call shape [`pffft_nearest_transform_size`](../../docs/core_catalog/bindings/math.lm2#L40337):**

  ```lm2
  math\transform\pffft\pffft_nearest_transform_size(input_N input_cplx input_higher)
  ```

  **Implementation in header:** [pffft_priv_impl.h:100 (FUNC_NEAREST_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-100) · [LMX adapter: math.lm2:40326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40326)

  Source: [pffft.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-308) · [LMX adapter: math.lm2:40326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40326) · [pffft.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-312) · [LMX adapter: math.lm2:40326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40326)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_f1cd2a169f04671b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:312 (pffft: pffft_nearest_transform_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-312) · [LMX adapter: math.lm2:40326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40326)

- [`math\transform\pffft_new_setup`](../../docs/core_catalog/bindings/math.lm2#L40321)

  prepare for performing transforms of size N -- the returned PFFFT_Setup structure is read-only so it can safely be shared by multiple concurrent threads.

  **Call shape [`pffft_new_setup`](../../docs/core_catalog/bindings/math.lm2#L40321):**

  ```lm2
  math\transform\pffft\pffft_new_setup(input_N input_transform)
  ```

  **Implementation in header:** [pffft_priv_impl.h:2147 (FUNC_NEW_SETUP)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2147) · [LMX adapter: math.lm2:40312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40312)

  Source: [pffft.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-129) · [LMX adapter: math.lm2:40312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40312) · [pffft.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-134) · [LMX adapter: math.lm2:40312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40312)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_c3302ee56493b5a8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:134 (pffft: pffft_new_setup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-134) · [LMX adapter: math.lm2:40312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40312)

- [`math\transform\pffft_next_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40241)

  simple helper to determine next power of 2 - without inexact/rounding floating point operations

  **Call shape [`pffft_next_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40241):**

  ```lm2
  math\transform\pffft\pffft_next_power_of_two(input_N)
  ```

  **C implementation:** [pffft_common.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-49)

  Source: [pffft.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-294) · [LMX adapter: math.lm2:40229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40229) · [pffft.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-297) · [LMX adapter: math.lm2:40229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40229)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_59749e9a3e6b7a49).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:297 (pffft: pffft_next_power_of_two)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-297) · [LMX adapter: math.lm2:40229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40229)

- [`math\transform\pffft_simd_arch`](../../docs/core_catalog/bindings/math.lm2#L40722)

  return string identifier of used architecture (SSE/NEON/Altivec/..)

  **Call shape [`pffft_simd_arch`](../../docs/core_catalog/bindings/math.lm2#L40722):**

  ```lm2
  math\transform\pffft\pffft_simd_arch()
  ```

  **Implementation in header:** [pffft_priv_impl.h:116 (FUNC_SIMD_ARCH)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-116) · [LMX adapter: math.lm2:40716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40716)

  Source: [pffft.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-285) · [LMX adapter: math.lm2:40716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40716) · [pffft.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-286) · [LMX adapter: math.lm2:40716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40716)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_ac88ada43f30995a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:286 (pffft: pffft_simd_arch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-286) · [LMX adapter: math.lm2:40716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40716)

- [`math\transform\pffft_simd_size`](../../docs/core_catalog/bindings/math.lm2#L40731)

  return 4 or 1 wether support SSE/NEON/Altivec instructions was enabled when building pffft.c

  **Call shape [`pffft_simd_size`](../../docs/core_catalog/bindings/math.lm2#L40731):**

  ```lm2
  math\transform\pffft\pffft_simd_size()
  ```

  **Implementation in header:** [pffft_priv_impl.h:76 (FUNC_SIMD_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-76) · [LMX adapter: math.lm2:40725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40725)

  Source: [pffft.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-282) · [LMX adapter: math.lm2:40725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40725) · [pffft.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-283) · [LMX adapter: math.lm2:40725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40725)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_e894367463387d6e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:283 (pffft: pffft_simd_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-283) · [LMX adapter: math.lm2:40725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40725)

- [`math\transform\pffft_transform`](../../docs/core_catalog/bindings/math.lm2#L40699)

  Perform a Fourier transform , The z-domain data is stored in the most efficient order for transforming it back, or using it for convolution. If you need to have its content sorted in the "usual" way, that is as an array of interleaved complex numbers, either use pffft_transform_ordered , or call pffft_zreorder after the forward fft, and before the backward fft.

  **Call shape [`pffft_transform`](../../docs/core_catalog/bindings/math.lm2#L40699):**

  ```lm2
  math\transform\pffft\pffft_transform(input_setup input_input input_output input_work input_direction)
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

  **Implementation in header:** [pffft_priv_impl.h:3026 (FUNC_TRANSFORM_UNORDRD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-3026) · [LMX adapter: math.lm2:40681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40681)

  Source: [pffft.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-136) · [LMX adapter: math.lm2:40681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40681) · [pffft.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-169) · [LMX adapter: math.lm2:40681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40681)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_33ae0ce19380a7d3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:169 (pffft: pffft_transform)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-169) · [LMX adapter: math.lm2:40681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40681)

- [`math\transform\pffft_transform_ordered`](../../docs/core_catalog/bindings/math.lm2#L40712)

  Similar to pffft_transform, but makes sure that the output is ordered as expected (interleaved complex numbers). This is similar to calling pffft_transform and then pffft_zreorder.

  **Call shape [`pffft_transform_ordered`](../../docs/core_catalog/bindings/math.lm2#L40712):**

  ```lm2
  math\transform\pffft\pffft_transform_ordered(input_setup input_input input_output input_work input_direction)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  input and output may alias.

  </details>

  **Implementation in header:** [pffft_priv_impl.h:3030 (FUNC_TRANSFORM_ORDERED)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-3030) · [LMX adapter: math.lm2:40681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40681)

  Source: [pffft.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-171) · [LMX adapter: math.lm2:40681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40681) · [pffft.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-178) · [LMX adapter: math.lm2:40681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40681)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_b49ad375cea68ddd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:178 (pffft: pffft_transform_ordered)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-178) · [LMX adapter: math.lm2:40681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40681)

  <a id="scenario-more_science_real_fft_roundtrip"></a>
  **A constant signal and inverse FFT**

  Transform 32 real samples, all equal to 1. In PFFFT’s ordered spectrum, the first element stores DC and the second stores the Nyquist component.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/numeric_extra_pffft.lm2"

  RealFftRoundtrip:
      return: int
      run:
          @math\transform\pffft\PFFFT_Setup: plan := math\transform\pffft_new_setup(32 PffftNative\realTransform())
          @float: input := math\transform\pffft_aligned_malloc(32 * sizeof(float))
          @float: spectrum := math\transform\pffft_aligned_malloc(32 * sizeof(float))
          @float: output := math\transform\pffft_aligned_malloc(32 * sizeof(float))
          Standard\assert(plan != 0 && input != 0 && spectrum != 0 && output != 0)
          int: i := 0
          while: i < 32
              input[i] := 1
              i := i + 1
          math\transform\pffft_transform_ordered(plan input spectrum 0 PffftNative\forward())
          Standard\assert(math\fabsf(spectrum[0] - 32) < 1e-5)
          i := 1
          while: i < 32
              Standard\assert(math\fabsf(spectrum[i]) < 1e-5)
              i := i + 1
          math\transform\pffft_transform_ordered(plan spectrum output 0 PffftNative\backward())
          i := 0
          while: i < 32
              Standard\assert(math\fabsf(output[i] / 32 - 1) < 1e-5)
              i := i + 1
          math\transform\pffft_aligned_free(output)
          math\transform\pffft_aligned_free(spectrum)
          math\transform\pffft_aligned_free(input)
          math\transform\pffft_destroy_setup(plan)
          Standard\puts("DC = 32; inverse / 32 restores 32 unit samples")
          return: 0
  ```

  DC equals 32 and every other coefficient is zero. Divide the inverse transform by 32 to recover the original ones within 10⁻⁵.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_real_fft_roundtrip.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_real_fft_roundtrip.lm3&lang=en&ref=main#line-1)

- [`math\transform\pffft_zconvert_zp`](../../docs/core_catalog/bindings/math.lm2#L40657)

  Convert an unordered PFFFT_REAL forward-transform result (as produced by pffft_transform(.., PFFFT_FORWARD)) into "zero-phase" form: imaginary vector lanes are zeroed, real lanes are multiplied by 'scaling' and normalized by 1/N. Useful for linear-phase FIR filters whose impulse response is centered at t = 0 with the left-hand taps wrapped around to the end of the transform block: their spectrum has no imaginary components. 'in' may alias 'out'.

  **Call shape [`pffft_zconvert_zp`](../../docs/core_catalog/bindings/math.lm2#L40657):**

  ```lm2
  math\transform\pffft\pffft_zconvert_zp(input_setup input_in input_out input_scaling)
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

  **Implementation in header:** [pffft_priv_impl.h:2774 (FUNC_ZCONVERT_ZP)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2774) · [LMX adapter: math.lm2:40640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40640)

  Source: [pffft.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-236) · [LMX adapter: math.lm2:40640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40640) · [pffft.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-261) · [LMX adapter: math.lm2:40640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40640)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_7a606ef8e29c59c0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:261 (pffft: pffft_zconvert_zp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-261) · [LMX adapter: math.lm2:40640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40640)

- [`math\transform\pffft_zconvolve`](../../docs/core_catalog/bindings/math.lm2#L40559)

  Perform a multiplication of the frequency components of dft_a and dft_b and put result in dft_ab, without accumulation and without scaling. The arrays should have been obtained with pffft_transform(.., PFFFT_FORWARD) and should *not* have been reordered with pffft_zreorder (otherwise just perform the operation yourself as the dft coefs are stored as interleaved complex numbers).

  **Call shape [`pffft_zconvolve`](../../docs/core_catalog/bindings/math.lm2#L40559):**

  ```lm2
  math\transform\pffft\pffft_zconvolve(input_setup input_dft_a input_dft_b input_dft_ab)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  the operation performed is: dft_ab = dft_a * dft_b

  The dft_a, dft_b and dft_ab pointers may alias.

  </details>

  **Implementation in header:** [pffft_priv_impl.h:2723 (FUNC_ZCONVOLVE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2723) · [LMX adapter: math.lm2:40544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40544)

  Source: [pffft.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-222) · [LMX adapter: math.lm2:40544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40544) · [pffft.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-234) · [LMX adapter: math.lm2:40544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40544)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_db5b7a515f1cb600).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:234 (pffft: pffft_zconvolve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-234) · [LMX adapter: math.lm2:40544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40544)

- [`math\transform\pffft_zconvolve_accumulate`](../../docs/core_catalog/bindings/math.lm2#L40602)

  Perform a multiplication of the frequency components of dft_a and dft_b and accumulate them into dft_ab. The arrays should have been obtained with pffft_transform(.., PFFFT_FORWARD) and should not* have been reordered with pffft_zreorder (otherwise just perform the operation yourself as the dft coefs are stored as interleaved complex numbers).

  **Call shape [`pffft_zconvolve_accumulate`](../../docs/core_catalog/bindings/math.lm2#L40602):**

  ```lm2
  math\transform\pffft\pffft_zconvolve_accumulate(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  the operation performed is: dft_ab += (dft_a * fdt_b)*scaling

  The dft_a, dft_b and dft_ab pointers may alias.

  </details>

  **Implementation in header:** [pffft_priv_impl.h:2619 (FUNC_ZCONVOLVE_ACCUMULATE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2619) · [LMX adapter: math.lm2:40585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40585)

  Source: [pffft.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-194) · [LMX adapter: math.lm2:40585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40585) · [pffft.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-206) · [LMX adapter: math.lm2:40585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40585)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_b4aee48f806e89dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:206 (pffft: pffft_zconvolve_accumulate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-206) · [LMX adapter: math.lm2:40585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40585)

- [`math\transform\pffft_zconvolve_no_accu`](../../docs/core_catalog/bindings/math.lm2#L40635)

  deprecated synonym for pffft_zconvolve_scale()

  **Call shape [`pffft_zconvolve_no_accu`](../../docs/core_catalog/bindings/math.lm2#L40635):**

  ```lm2
  math\transform\pffft\pffft_zconvolve_no_accu(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated synonym for pffft_zconvolve_scale() -- kept for ABI compatibility

  </details>

  **C implementation:** [pffft.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft.c&lang=en#line-140)

  Source: [pffft.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft.c&lang=en#line-139) · [pffft.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-277) · [LMX adapter: math.lm2:40620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40620)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_0e75a16e23f8f315).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:280 (pffft: pffft_zconvolve_no_accu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-280) · [LMX adapter: math.lm2:40620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40620)

- [`math\transform\pffft_zconvolve_scale`](../../docs/core_catalog/bindings/math.lm2#L40616)

  Perform a multiplication of the frequency components of dft_a and dft_b and put result in dft_ab. The arrays should have been obtained with pffft_transform(.., PFFFT_FORWARD) and should not* have been reordered with pffft_zreorder (otherwise just perform the operation yourself as the dft coefs are stored as interleaved complex numbers).

  **Call shape [`pffft_zconvolve_scale`](../../docs/core_catalog/bindings/math.lm2#L40616):**

  ```lm2
  math\transform\pffft\pffft_zconvolve_scale(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  the operation performed is: dft_ab = (dft_a * fdt_b)*scaling

  The dft_a, dft_b and dft_ab pointers may alias.

  </details>

  **Implementation in header:** [pffft_priv_impl.h:2671 (FUNC_ZCONVOLVE_SCALE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2671) · [LMX adapter: math.lm2:40585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40585)

  Source: [pffft.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-208) · [LMX adapter: math.lm2:40585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40585) · [pffft.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-220) · [LMX adapter: math.lm2:40585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40585)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_9a3fe418ccbf59b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:220 (pffft: pffft_zconvolve_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-220) · [LMX adapter: math.lm2:40585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40585)

- [`math\transform\pffft_zconvolve_zp`](../../docs/core_catalog/bindings/math.lm2#L40580)

  Frequency-domain multiply of an unordered PFFFT_REAL forward spectrum dft_x with a zero-phase filter spectrum dft_hzp produced by pffft_zconvert_zp(): dft_ab = dft_x * dft_hzp. No accumulation. With a filter converted using scaling == 1, the pipeline transform(x, FORWARD) -> zconvolve_zp() -> transform(.., BACKWARD) yields the circular convolution at unit gain. All pointers may alias.

  **Call shape [`pffft_zconvolve_zp`](../../docs/core_catalog/bindings/math.lm2#L40580):**

  ```lm2
  math\transform\pffft\pffft_zconvolve_zp(input_setup input_dft_x input_dft_hzp input_dft_ab)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns 0 on success, nonzero if setup was not created for
  PFFFT_REAL.

  </details>

  **Implementation in header:** [pffft_priv_impl.h:2812 (FUNC_ZCONVOLVE_ZP)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2812) · [LMX adapter: math.lm2:40563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40563)

  Source: [pffft.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-263) · [LMX adapter: math.lm2:40563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40563) · [pffft.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-275) · [LMX adapter: math.lm2:40563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40563)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_dad96c7b27d27536).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:275 (pffft: pffft_zconvolve_zp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-275) · [LMX adapter: math.lm2:40563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40563)

- [`math\transform\pffft_zreorder`](../../docs/core_catalog/bindings/math.lm2#L40676)

  call pffft_zreorder(.., PFFFT_FORWARD) after pffft_transform(..., PFFFT_FORWARD) if you want to have the frequency components in the correct "canonical" order, as interleaved complex numbers.

  **Call shape [`pffft_zreorder`](../../docs/core_catalog/bindings/math.lm2#L40676):**

  ```lm2
  math\transform\pffft\pffft_zreorder(input_setup input_input input_output input_direction)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  (for real transforms, both 0-frequency and half frequency
  components, which are real, are assembled in the first entry as
  F(0)+i*F(n/2+1). Note that the original fftpack did place
  F(n/2+1) at the end of the arrays).

  input and output should not alias.

  </details>

  **Implementation in header:** [pffft_priv_impl.h:2243 (FUNC_ZREORDER)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2243) · [LMX adapter: math.lm2:40662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40662)

  Source: [pffft.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-180) · [LMX adapter: math.lm2:40662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40662) · [pffft.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-192) · [LMX adapter: math.lm2:40662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40662)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_83cd2482efaad04e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft.h:192 (pffft: pffft_zreorder)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft.h&lang=en#line-192) · [LMX adapter: math.lm2:40662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40662)

- [`math\transform\pffftd_aligned_free`](../../docs/core_catalog/bindings/math.lm2#L40787)

  **Call shape [`pffftd_aligned_free`](../../docs/core_catalog/bindings/math.lm2#L40787):**

  ```lm2
  math\transform\pffft\pffftd_aligned_free(input_arg1)
  ```

  **C implementation:** [pffft_common.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-53)

  Source: [pffft_double.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-314) · [LMX adapter: math.lm2:40773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40773) · [pffft_common.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-53)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_00bd0b300b25ffa7).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:314 (pffft: pffftd_aligned_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-314) · [LMX adapter: math.lm2:40773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40773)

- [`math\transform\pffftd_aligned_malloc`](../../docs/core_catalog/bindings/math.lm2#L40840)

  the double buffers must have the correct alignment (32-byte boundary on intel and powerpc). This function may be used to obtain such correctly aligned buffers.

  **Call shape [`pffftd_aligned_malloc`](../../docs/core_catalog/bindings/math.lm2#L40840):**

  ```lm2
  math\transform\pffft\pffftd_aligned_malloc(input_nb_bytes)
  ```

  **C implementation:** [pffft_common.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-52)

  Source: [pffft_double.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-307) · [LMX adapter: math.lm2:40820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40820) · [pffft_double.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-312) · [LMX adapter: math.lm2:40820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40820)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_ba4a1fea26e1dd13).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:312 (pffft: pffftd_aligned_malloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-312) · [LMX adapter: math.lm2:40820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40820)

- [`math\transform\pffftd_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L40806)

  **Call shape [`pffftd_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L40806):**

  ```lm2
  math\transform\pffft\pffftd_destroy_setup(input_arg1)
  ```

  **Implementation in header:** [pffft_priv_impl.h:2200 (FUNC_DESTROY)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2200) · [LMX adapter: math.lm2:40802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40802)

  Source: [pffft_double.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-140) · [LMX adapter: math.lm2:40802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40802)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_111168c5ab8ee2d3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:140 (pffft: pffftd_destroy_setup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-140) · [LMX adapter: math.lm2:40802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40802)

- [`math\transform\pffftd_is_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40247)

  simple helper to determine if power of 2 - returns bool

  **Call shape [`pffftd_is_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40247):**

  ```lm2
  math\transform\pffft\pffftd_is_power_of_two(input_N)
  ```

  **C implementation:** [pffft_common.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-55)

  Source: [pffft_double.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-303) · [LMX adapter: math.lm2:40229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40229) · [pffft_double.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-304) · [LMX adapter: math.lm2:40229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40229)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_a99734d03a6e4910).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:304 (pffft: pffftd_is_power_of_two)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-304) · [LMX adapter: math.lm2:40229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40229)

- [`math\transform\pffftd_is_valid_size`](../../docs/core_catalog/bindings/math.lm2#L40295)

  simple helper to determine size N is valid - factorizable to pffft_min_fft_size() with factors 2, 3, 5

  **Call shape [`pffftd_is_valid_size`](../../docs/core_catalog/bindings/math.lm2#L40295):**

  ```lm2
  math\transform\pffft\pffftd_is_valid_size(input_N input_cplx)
  ```

  **Implementation in header:** [pffft_priv_impl.h:91 (FUNC_IS_VALID_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-91) · [LMX adapter: math.lm2:40279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40279)

  Source: [pffft_double.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-283) · [LMX adapter: math.lm2:40279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40279) · [pffft_double.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-286) · [LMX adapter: math.lm2:40279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40279)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_4829caf128e34c20).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:286 (pffft: pffftd_is_valid_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-286) · [LMX adapter: math.lm2:40279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40279)

- [`math\transform\pffftd_min_fft_size`](../../docs/core_catalog/bindings/math.lm2#L40768)

  simple helper to get minimum possible fft size

  **Call shape [`pffftd_min_fft_size`](../../docs/core_catalog/bindings/math.lm2#L40768):**

  ```lm2
  math\transform\pffft\pffftd_min_fft_size(input_transform)
  ```

  **Implementation in header:** [pffft_priv_impl.h:78 (FUNC_MIN_FFT_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-78) · [LMX adapter: math.lm2:40756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40756)

  Source: [pffft_double.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-280) · [LMX adapter: math.lm2:40756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40756) · [pffft_double.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-281) · [LMX adapter: math.lm2:40756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40756)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_cf0de83186bac8aa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:281 (pffft: pffftd_min_fft_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-281) · [LMX adapter: math.lm2:40756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40756)

- [`math\transform\pffftd_nearest_transform_size`](../../docs/core_catalog/bindings/math.lm2#L40346)

  determine nearest valid transform size (by brute-force testing) - factorizable to pffft_min_fft_size() with factors 2, 3, 5.

  **Call shape [`pffftd_nearest_transform_size`](../../docs/core_catalog/bindings/math.lm2#L40346):**

  ```lm2
  math\transform\pffft\pffftd_nearest_transform_size(input_N input_cplx input_higher)
  ```

  **Implementation in header:** [pffft_priv_impl.h:100 (FUNC_NEAREST_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-100) · [LMX adapter: math.lm2:40326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40326)

  Source: [pffft_double.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-288) · [LMX adapter: math.lm2:40326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40326) · [pffft_double.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-292) · [LMX adapter: math.lm2:40326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40326)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_584b5da861efd983).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:292 (pffft: pffftd_nearest_transform_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-292) · [LMX adapter: math.lm2:40326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40326)

- [`math\transform\pffftd_new_setup`](../../docs/core_catalog/bindings/math.lm2#L40308)

  prepare for performing transforms of size N -- the returned PFFFTD_Setup structure is read-only so it can safely be shared by multiple concurrent threads.

  **Call shape [`pffftd_new_setup`](../../docs/core_catalog/bindings/math.lm2#L40308):**

  ```lm2
  math\transform\pffft\pffftd_new_setup(input_N input_transform)
  ```

  **Implementation in header:** [pffft_priv_impl.h:2147 (FUNC_NEW_SETUP)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2147) · [LMX adapter: math.lm2:40299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40299)

  Source: [pffft_double.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-134) · [LMX adapter: math.lm2:40299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40299) · [pffft_double.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-139) · [LMX adapter: math.lm2:40299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40299)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_ea58aafe997c0eef).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:139 (pffft: pffftd_new_setup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-139) · [LMX adapter: math.lm2:40299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40299)

- [`math\transform\pffftd_next_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40253)

  simple helper to determine next power of 2 - without inexact/rounding floating point operations

  **Call shape [`pffftd_next_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40253):**

  ```lm2
  math\transform\pffft\pffftd_next_power_of_two(input_N)
  ```

  <a id="worked-capi_7485ae620a95019d"></a>
  **LMX example · `pffftd_next_power_of_two`**

  Find the next power of two for a block of 1,000 samples.

  ```lm2
  TransformLength:
      return: int
      run:
          int: samples := 1000
          return: math\transform\pffft\pffftd_next_power_of_two(samples)
  ```

  The result is 1,024. Padding the block takes 24 zeros.

  **C implementation:** [pffft_common.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-54)

  Source: [pffft_double.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-297) · [LMX adapter: math.lm2:40229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40229) · [pffft_double.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-300) · [LMX adapter: math.lm2:40229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40229)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_7485ae620a95019d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:300 (pffft: pffftd_next_power_of_two)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-300) · [LMX adapter: math.lm2:40229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40229)

- [`math\transform\pffftd_simd_arch`](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_781b5fb639d7cc5f)

  return string identifier of used architecture (AVX/..)

  **Call form `pffftd_simd_arch`:** C99 f() does not establish the argument contract

  **Implementation in header:** [pffft_priv_impl.h:116 (FUNC_SIMD_ARCH)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-116) · [LMX description: numeric_extra_pffft.lmx:79](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=en#line-79)

  Source: [pffft_double.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-277) · [LMX description: numeric_extra_pffft.lmx:79](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=en#line-79) · [pffft_double.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-278) · [LMX description: numeric_extra_pffft.lmx:79](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=en#line-79)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_781b5fb639d7cc5f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:278 (pffft: pffftd_simd_arch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-278) · [LMX description: numeric_extra_pffft.lmx:79](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=en#line-79)

- [`math\transform\pffftd_simd_size`](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_08308df63450de47)

  return 4 or 1 wether support AVX instructions was enabled when building pffft-double.c

  **Call form `pffftd_simd_size`:** C99 f() does not establish the argument contract

  **Implementation in header:** [pffft_priv_impl.h:76 (FUNC_SIMD_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-76) · [LMX description: numeric_extra_pffft.lmx:80](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=en#line-80)

  Source: [pffft_double.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-274) · [LMX description: numeric_extra_pffft.lmx:80](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=en#line-80) · [pffft_double.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-275) · [LMX description: numeric_extra_pffft.lmx:80](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=en#line-80)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_08308df63450de47).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:275 (pffft: pffftd_simd_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-275) · [LMX description: numeric_extra_pffft.lmx:80](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_pffft.lmx&lang=en#line-80)

- [`math\transform\pffftd_transform`](../../docs/core_catalog/bindings/math.lm2#L40526)

  Perform a Fourier transform , The z-domain data is stored in the most efficient order for transforming it back, or using it for convolution. If you need to have its content sorted in the "usual" way, that is as an array of interleaved complex numbers, either use pffft_transform_ordered , or call pffft_zreorder after the forward fft, and before the backward fft.

  **Call shape [`pffftd_transform`](../../docs/core_catalog/bindings/math.lm2#L40526):**

  ```lm2
  math\transform\pffft\pffftd_transform(input_setup input_input input_output input_work input_direction)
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

  **Implementation in header:** [pffft_priv_impl.h:3026 (FUNC_TRANSFORM_UNORDRD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-3026) · [LMX adapter: math.lm2:40508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40508)

  Source: [pffft_double.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-141) · [LMX adapter: math.lm2:40508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40508) · [pffft_double.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-161) · [LMX adapter: math.lm2:40508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40508)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_5362253430a56a22).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:161 (pffft: pffftd_transform)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-161) · [LMX adapter: math.lm2:40508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40508)

- [`math\transform\pffftd_transform_ordered`](../../docs/core_catalog/bindings/math.lm2#L40539)

  Similar to pffft_transform, but makes sure that the output is ordered as expected (interleaved complex numbers). This is similar to calling pffft_transform and then pffft_zreorder.

  **Call shape [`pffftd_transform_ordered`](../../docs/core_catalog/bindings/math.lm2#L40539):**

  ```lm2
  math\transform\pffft\pffftd_transform_ordered(input_setup input_input input_output input_work input_direction)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  input and output may alias.

  </details>

  **Implementation in header:** [pffft_priv_impl.h:3030 (FUNC_TRANSFORM_ORDERED)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-3030) · [LMX adapter: math.lm2:40508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40508)

  Source: [pffft_double.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-163) · [LMX adapter: math.lm2:40508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40508) · [pffft_double.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-170) · [LMX adapter: math.lm2:40508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40508)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_a8d6ae5f8030bab3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:170 (pffft: pffftd_transform_ordered)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-170) · [LMX adapter: math.lm2:40508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40508)

- [`math\transform\pffftd_zconvert_zp`](../../docs/core_catalog/bindings/math.lm2#L40484)

  Convert an unordered PFFFT_REAL forward-transform result (as produced by pffftd_transform(.., PFFFT_FORWARD)) into "zero-phase" form: imaginary vector lanes are zeroed, real lanes are multiplied by 'scaling' and normalized by 1/N. Useful for linear-phase FIR filters whose impulse response is centered at t = 0 with the left-hand taps wrapped around to the end of the transform block: their spectrum has no imaginary components. 'in' may alias 'out'.

  **Call shape [`pffftd_zconvert_zp`](../../docs/core_catalog/bindings/math.lm2#L40484):**

  ```lm2
  math\transform\pffft\pffftd_zconvert_zp(input_setup input_in input_out input_scaling)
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

  **Implementation in header:** [pffft_priv_impl.h:2774 (FUNC_ZCONVERT_ZP)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2774) · [LMX adapter: math.lm2:40467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40467)

  Source: [pffft_double.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-228) · [LMX adapter: math.lm2:40467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40467) · [pffft_double.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-253) · [LMX adapter: math.lm2:40467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40467)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_cfd896b40ad5fd76).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:253 (pffft: pffftd_zconvert_zp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-253) · [LMX adapter: math.lm2:40467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40467)

- [`math\transform\pffftd_zconvolve`](../../docs/core_catalog/bindings/math.lm2#L40386)

  Perform a multiplication of the frequency components of dft_a and dft_b and put result in dft_ab, without accumulation and without scaling. The arrays should have been obtained with pffft_transform(.., PFFFT_FORWARD) and should *not* have been reordered with pffft_zreorder (otherwise just perform the operation yourself as the dft coefs are stored as interleaved complex numbers).

  **Call shape [`pffftd_zconvolve`](../../docs/core_catalog/bindings/math.lm2#L40386):**

  ```lm2
  math\transform\pffft\pffftd_zconvolve(input_setup input_dft_a input_dft_b input_dft_ab)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  the operation performed is: dft_ab = dft_a * dft_b

  The dft_a, dft_b and dft_ab pointers may alias.

  </details>

  **Implementation in header:** [pffft_priv_impl.h:2723 (FUNC_ZCONVOLVE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2723) · [LMX adapter: math.lm2:40371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40371)

  Source: [pffft_double.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-214) · [LMX adapter: math.lm2:40371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40371) · [pffft_double.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-226) · [LMX adapter: math.lm2:40371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40371)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_5da5784b4b91239c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:226 (pffft: pffftd_zconvolve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-226) · [LMX adapter: math.lm2:40371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40371)

- [`math\transform\pffftd_zconvolve_accumulate`](../../docs/core_catalog/bindings/math.lm2#L40429)

  Perform a multiplication of the frequency components of dft_a and dft_b and accumulate them into dft_ab. The arrays should have been obtained with pffft_transform(.., PFFFT_FORWARD) and should not* have been reordered with pffft_zreorder (otherwise just perform the operation yourself as the dft coefs are stored as interleaved complex numbers).

  **Call shape [`pffftd_zconvolve_accumulate`](../../docs/core_catalog/bindings/math.lm2#L40429):**

  ```lm2
  math\transform\pffft\pffftd_zconvolve_accumulate(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  the operation performed is: dft_ab += (dft_a * fdt_b)*scaling

  The dft_a, dft_b and dft_ab pointers may alias.

  </details>

  **Implementation in header:** [pffft_priv_impl.h:2619 (FUNC_ZCONVOLVE_ACCUMULATE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2619) · [LMX adapter: math.lm2:40412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40412)

  Source: [pffft_double.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-186) · [LMX adapter: math.lm2:40412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40412) · [pffft_double.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-198) · [LMX adapter: math.lm2:40412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40412)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_d6952572548f3dd4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:198 (pffft: pffftd_zconvolve_accumulate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-198) · [LMX adapter: math.lm2:40412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40412)

- [`math\transform\pffftd_zconvolve_no_accu`](../../docs/core_catalog/bindings/math.lm2#L40462)

  deprecated synonym for pffftd_zconvolve_scale()

  **Call shape [`pffftd_zconvolve_no_accu`](../../docs/core_catalog/bindings/math.lm2#L40462):**

  ```lm2
  math\transform\pffft\pffftd_zconvolve_no_accu(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated synonym for pffftd_zconvolve_scale() -- kept for ABI compatibility

  </details>

  **C implementation:** [pffft_double.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_double.c&lang=en#line-151)

  Source: [pffft_double.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_double.c&lang=en#line-150) · [pffft_double.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-269) · [LMX adapter: math.lm2:40447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40447)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_cf0edb3ec8e6e267).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:272 (pffft: pffftd_zconvolve_no_accu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-272) · [LMX adapter: math.lm2:40447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40447)

- [`math\transform\pffftd_zconvolve_scale`](../../docs/core_catalog/bindings/math.lm2#L40443)

  Perform a multiplication of the frequency components of dft_a and dft_b and put result in dft_ab. The arrays should have been obtained with pffft_transform(.., PFFFT_FORWARD) and should not* have been reordered with pffft_zreorder (otherwise just perform the operation yourself as the dft coefs are stored as interleaved complex numbers).

  **Call shape [`pffftd_zconvolve_scale`](../../docs/core_catalog/bindings/math.lm2#L40443):**

  ```lm2
  math\transform\pffft\pffftd_zconvolve_scale(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  the operation performed is: dft_ab = (dft_a * fdt_b)*scaling

  The dft_a, dft_b and dft_ab pointers may alias.

  </details>

  **Implementation in header:** [pffft_priv_impl.h:2671 (FUNC_ZCONVOLVE_SCALE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2671) · [LMX adapter: math.lm2:40412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40412)

  Source: [pffft_double.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-200) · [LMX adapter: math.lm2:40412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40412) · [pffft_double.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-212) · [LMX adapter: math.lm2:40412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40412)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_abc7542406b96db3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:212 (pffft: pffftd_zconvolve_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-212) · [LMX adapter: math.lm2:40412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40412)

- [`math\transform\pffftd_zconvolve_zp`](../../docs/core_catalog/bindings/math.lm2#L40407)

  Frequency-domain multiply of an unordered PFFFT_REAL forward spectrum dft_x with a zero-phase filter spectrum dft_hzp produced by pffftd_zconvert_zp(): dft_ab = dft_x * dft_hzp. No accumulation. With a filter converted using scaling == 1, the pipeline pffftd_transform(x, FORWARD) -> zconvolve_zp() -> pffftd_transform(.., BACKWARD) yields the circular convolution at unit gain. All pointers may alias.

  **Call shape [`pffftd_zconvolve_zp`](../../docs/core_catalog/bindings/math.lm2#L40407):**

  ```lm2
  math\transform\pffft\pffftd_zconvolve_zp(input_setup input_dft_x input_dft_hzp input_dft_ab)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns 0 on success, nonzero if setup was not created for
  PFFFT_REAL.

  </details>

  **Implementation in header:** [pffft_priv_impl.h:2812 (FUNC_ZCONVOLVE_ZP)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2812) · [LMX adapter: math.lm2:40390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40390)

  Source: [pffft_double.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-255) · [LMX adapter: math.lm2:40390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40390) · [pffft_double.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-267) · [LMX adapter: math.lm2:40390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40390)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_a1632329012c18dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:267 (pffft: pffftd_zconvolve_zp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-267) · [LMX adapter: math.lm2:40390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40390)

- [`math\transform\pffftd_zreorder`](../../docs/core_catalog/bindings/math.lm2#L40503)

  call pffft_zreorder(.., PFFFT_FORWARD) after pffft_transform(..., PFFFT_FORWARD) if you want to have the frequency components in the correct "canonical" order, as interleaved complex numbers.

  **Call shape [`pffftd_zreorder`](../../docs/core_catalog/bindings/math.lm2#L40503):**

  ```lm2
  math\transform\pffft\pffftd_zreorder(input_setup input_input input_output input_direction)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  (for real transforms, both 0-frequency and half frequency
  components, which are real, are assembled in the first entry as
  F(0)+i*F(n/2+1). Note that the original fftpack did place
  F(n/2+1) at the end of the arrays).

  input and output should not alias.

  </details>

  **Implementation in header:** [pffft_priv_impl.h:2243 (FUNC_ZREORDER)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2243) · [LMX adapter: math.lm2:40489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40489)

  Source: [pffft_double.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-172) · [LMX adapter: math.lm2:40489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40489) · [pffft_double.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-184) · [LMX adapter: math.lm2:40489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40489)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_6d8f51fef65e0cd6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [C source: pffft_double.h:184 (pffft: pffftd_zreorder)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Finclude%2Fpffft%2Fpffft_double.h&lang=en#line-184) · [LMX adapter: math.lm2:40489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40489)

<a id="example-capi_4488a19c73e22051"></a>
### LMX example · `kiss_fft_next_fast_size`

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

[`kiss_fft_next_fast_size`](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_4488a19c73e22051) · [Reference inputs](../../docs/core_catalog/bindings/base_kissfft.help.lm2#L42) · [Call check](../../docs/core_catalog/bindings/base_kissfft.help.lm2#L54)

**Practical examples**

- [Spectra of two interleaved channels](../../docs/core_catalog/bindings/help/base_kissfft.md#scenario-kissfft-interleaved-channels)
- [A difference filter through the spectrum](../../docs/core_catalog/bindings/help/base_kissfft.md#scenario-kissfft-linear-convolution)
- [The frequency of a short real signal](../../docs/core_catalog/bindings/help/base_kissfft.md#scenario-kissfft-real-tone)

<a id="example-capi_59749e9a3e6b7a49"></a>
### LMX example · `pffft_next_power_of_two`

Pad 17 samples with zeros up to the next power of two.

```lm2
PaddingToPowerOfTwo:
    return: int
    run:
        int: samples := 17
        int: length := math\transform\pffft\pffft_next_power_of_two(samples)
        return: length - samples
```

The next length is 32, so append 15 zeros.

[`pffft_next_power_of_two`](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_59749e9a3e6b7a49) · [Reference inputs](../../docs/core_catalog/bindings/numeric_extra_pffft.help.lm2#L48) · [Call check](../../docs/core_catalog/bindings/numeric_extra_pffft.help.lm2#L61)

**Practical examples**

- [A constant signal and inverse FFT](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#scenario-more_science_real_fft_roundtrip)

<a id="purpose-wavelets"></a>
## Wavelet transforms

| Arguments | Meaning and use |
| --- | --- |
| `wt`, `object` | Prepared wavelet-transform object and decomposition settings. |
| `inp`, `oup`, `wavecoeff` | Input signal, reconstructed output signal and decomposition coefficients. |
| `siglength`, `N`, `J` | Signal sample count and decomposition level count. |
| `ext`, `extension`, `dwtop` | Boundary extension and DWT computation variant. |
| `dt`, `s0`, `dj` | Input-signal spacing, initial scale and CWT scale increment. |

- [`math\transform\cwt`](../../docs/core_catalog/bindings/math.lm2#L41078)

  **Call shape [`cwt`](../../docs/core_catalog/bindings/math.lm2#L41078):**

  ```lm2
  math\transform\wavelib\cwt(input_wt input_inp)
  ```

  **C implementation:** [wavelib.c:1569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1569)

  Source: [wavelib.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-265) · [LMX adapter: math.lm2:41071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41071)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_d675fb6f8a0a8996).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:265 (wavelib: cwt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-265) · [LMX adapter: math.lm2:41071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41071)

- [`math\transform\cwt_free`](../../docs/core_catalog/bindings/math.lm2#L40963)

  **Call shape [`cwt_free`](../../docs/core_catalog/bindings/math.lm2#L40963):**

  ```lm2
  math\transform\wavelib\cwt_free(input_object)
  ```

  <a id="worked-capi_bc0457d07f3f13ac"></a>
  **LMX example · `cwt_free`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      math\transform\wavelib\cwt_free(object)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `cwt_free`.

  **C implementation:** [wavelib.c:4280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4280)

  Source: [wavelib.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-307) · [LMX adapter: math.lm2:40958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40958)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_bc0457d07f3f13ac).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:307 (wavelib: cwt_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-307) · [LMX adapter: math.lm2:40958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40958)

- [`math\transform\cwt_init`](../../docs/core_catalog/bindings/math.lm2#L41066)

  **Call shape [`cwt_init`](../../docs/core_catalog/bindings/math.lm2#L41066):**

  ```lm2
  math\transform\wavelib\cwt_init(input_wave input_param input_siglength input_dt input_J)
  ```

  **C implementation:** [wavelib.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-274)

  Source: [wavelib.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-169) · [LMX adapter: math.lm2:41052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41052)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_de5b76bbc2a5a5df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:169 (wavelib: cwt_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-169) · [LMX adapter: math.lm2:41052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41052)

- [`math\transform\cwt_summary`](../../docs/core_catalog/bindings/math.lm2#L40972)

  **Call shape [`cwt_summary`](../../docs/core_catalog/bindings/math.lm2#L40972):**

  ```lm2
  math\transform\wavelib\cwt_summary(input_wt)
  ```

  **C implementation:** [wavelib.c:4199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4199)

  Source: [wavelib.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-295) · [LMX adapter: math.lm2:40967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40967)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_a89e9ec527fed634).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:295 (wavelib: cwt_summary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-295) · [LMX adapter: math.lm2:40967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40967)

- [`math\transform\dwt`](../../docs/core_catalog/bindings/math.lm2#L41428)

  **Call shape [`dwt`](../../docs/core_catalog/bindings/math.lm2#L41428):**

  ```lm2
  math\transform\wavelib\dwt(input_wt input_inp)
  ```

  **C implementation:** [wavelib.c:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-728)

  Source: [wavelib.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-215) · [LMX adapter: math.lm2:41421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41421)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_895eada2929b4390).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:215 (wavelib: dwt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-215) · [LMX adapter: math.lm2:41421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41421)

  <a id="scenario-more_science_haar_reconstruction"></a>
  **Haar decomposition and reconstruction**

  Decompose eight samples [1,…,8] for one level with the Haar wavelet. Its coefficients separate local averages from changes between neighboring samples.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  HaarReconstruction:
      return: int
      run:
          [8]double: input := [1, 2, 3, 4, 5, 6, 7, 8]
          [8]double: output
          math\transform\wavelib\wave_object: wave := math\transform\wave_init("haar")
          Standard\assert(wave != 0)
          math\transform\wavelib\wt_object: transform := math\transform\wt_init(wave "dwt" 8 1)
          Standard\assert(transform != 0)
          math\transform\dwt(transform @input[0])
          math\transform\idwt(transform @output[0])
          int: i := 0
          while: i < 8
              Standard\assert(math\fabs(output[i] - input[i]) < 1e-12)
              i := i + 1
          math\transform\wt_free(transform)
          math\transform\wave_free(wave)
          Standard\puts("Haar reconstruction = [1, 2, 3, 4, 5, 6, 7, 8]")
          return: 0
  ```

  The inverse transform restores all eight values with absolute error below 10⁻¹². Free the transform object, then the wavelet, after checking.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_haar_reconstruction.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_haar_reconstruction.lm3&lang=en&ref=main#line-1)

- [`math\transform\dwt2`](../../docs/core_catalog/bindings/math.lm2#L41323)

  **Call shape [`dwt2`](../../docs/core_catalog/bindings/math.lm2#L41323):**

  ```lm2
  math\transform\wavelib\dwt2(input_wt input_inp)
  ```

  **C implementation:** [wavelib.c:3362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3362)

  Source: [wavelib.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-271) · [LMX adapter: math.lm2:41315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41315)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_91055192f2ec3460).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:271 (wavelib: dwt2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-271) · [LMX adapter: math.lm2:41315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41315)

- [`math\transform\getCWTScaleLength`](../../docs/core_catalog/bindings/math.lm2#L41012)

  **LMX example:**

  ```lm2
  math\transform\wavelib\getCWTScaleLength(8)
  ```

  Expected result — `4`.

  **Call shape [`getCWTScaleLength`](../../docs/core_catalog/bindings/math.lm2#L41012):**

  ```lm2
  math\transform\wavelib\getCWTScaleLength(input_N)
  ```

  **C implementation:** [wavelib.c:1506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1506)

  Source: [wavelib.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-269) · [LMX adapter: math.lm2:41007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41007)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_083f8084ae837c48).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:269 (wavelib: getCWTScaleLength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-269) · [LMX adapter: math.lm2:41007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41007)

- [`math\transform\getDWTRecCoeff`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_0c1d0e18a62c03e8)

  **Call form `getDWTRecCoeff`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=en#line-49) · [LMX description: base_wavelib.lmx:63](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=en#line-63)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_0c1d0e18a62c03e8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\icwt`](../../docs/core_catalog/bindings/math.lm2#L41138)

  **Call shape [`icwt`](../../docs/core_catalog/bindings/math.lm2#L41138):**

  ```lm2
  math\transform\wavelib\icwt(input_wt input_cwtop)
  ```

  **C implementation:** [wavelib.c:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1601)

  Source: [wavelib.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-267) · [LMX adapter: math.lm2:41131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41131)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_d6cd8b2ded2a6820).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:267 (wavelib: icwt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-267) · [LMX adapter: math.lm2:41131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41131)

- [`math\transform\idwt`](../../docs/core_catalog/bindings/math.lm2#L41454)

  **Call shape [`idwt`](../../docs/core_catalog/bindings/math.lm2#L41454):**

  ```lm2
  math\transform\wavelib\idwt(input_wt input_dwtop)
  ```

  **C implementation:** [wavelib.c:1677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1677)

  Source: [wavelib.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-217) · [LMX adapter: math.lm2:41447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41447)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_5279029d14eeb6b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:217 (wavelib: idwt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-217) · [LMX adapter: math.lm2:41447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41447)

- [`math\transform\idwt2`](../../docs/core_catalog/bindings/math.lm2#L41372)

  **Call shape [`idwt2`](../../docs/core_catalog/bindings/math.lm2#L41372):**

  ```lm2
  math\transform\wavelib\idwt2(input_wt input_wavecoeff input_oup)
  ```

  **C implementation:** [wavelib.c:3509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3509)

  Source: [wavelib.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-273) · [LMX adapter: math.lm2:41363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41363)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_f4b9fc531a026ab8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:273 (wavelib: idwt2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-273) · [LMX adapter: math.lm2:41363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41363)

- [`math\transform\imodwt`](../../docs/core_catalog/bindings/math.lm2#L41461)

  **Call shape [`imodwt`](../../docs/core_catalog/bindings/math.lm2#L41461):**

  ```lm2
  math\transform\wavelib\imodwt(input_wt input_dwtop)
  ```

  **C implementation:** [wavelib.c:3250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3250)

  Source: [wavelib.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-235) · [LMX adapter: math.lm2:41447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41447)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_a8e56604ba74221f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:235 (wavelib: imodwt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-235) · [LMX adapter: math.lm2:41447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41447)

- [`math\transform\imodwt2`](../../docs/core_catalog/bindings/math.lm2#L41380)

  **Call shape [`imodwt2`](../../docs/core_catalog/bindings/math.lm2#L41380):**

  ```lm2
  math\transform\wavelib\imodwt2(input_wt input_wavecoeff input_oup)
  ```

  **C implementation:** [wavelib.c:3940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3940)

  Source: [wavelib.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-281) · [LMX adapter: math.lm2:41363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41363)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_eb8b5adcab67359f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:281 (wavelib: imodwt2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-281) · [LMX adapter: math.lm2:41363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41363)

- [`math\transform\modwt`](../../docs/core_catalog/bindings/math.lm2#L41435)

  **Call shape [`modwt`](../../docs/core_catalog/bindings/math.lm2#L41435):**

  ```lm2
  math\transform\wavelib\modwt(input_wt input_inp)
  ```

  **C implementation:** [wavelib.c:2852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-2852)

  Source: [wavelib.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-233) · [LMX adapter: math.lm2:41421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41421)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4cbfdb077a9212a6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:233 (wavelib: modwt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-233) · [LMX adapter: math.lm2:41421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41421)

- [`math\transform\modwt2`](../../docs/core_catalog/bindings/math.lm2#L41330)

  **Call shape [`modwt2`](../../docs/core_catalog/bindings/math.lm2#L41330):**

  ```lm2
  math\transform\wavelib\modwt2(input_wt input_inp)
  ```

  **C implementation:** [wavelib.c:3852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3852)

  Source: [wavelib.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-279) · [LMX adapter: math.lm2:41315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41315)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_93500a763908665b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:279 (wavelib: modwt2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-279) · [LMX adapter: math.lm2:41315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41315)

- [`math\transform\modwtshrink`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_b0e045fa22c4dbad)

  **Call form `modwtshrink`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=en#line-35) · [LMX description: base_wavelib.lmx:81](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=en#line-81)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_b0e045fa22c4dbad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\setCWTPadding`](../../docs/core_catalog/bindings/math.lm2#L41126)

  **Call shape [`setCWTPadding`](../../docs/core_catalog/bindings/math.lm2#L41126):**

  ```lm2
  math\transform\wavelib\setCWTPadding(input_wt input_pad)
  ```

  **C implementation:** [wavelib.c:1560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1560)

  Source: [wavelib.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-263) · [LMX adapter: math.lm2:41119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41119)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_6480121d76a261bc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:263 (wavelib: setCWTPadding)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-263) · [LMX adapter: math.lm2:41119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41119)

- [`math\transform\setCWTScaleVector`](../../docs/core_catalog/bindings/math.lm2#L41096)

  **Call shape [`setCWTScaleVector`](../../docs/core_catalog/bindings/math.lm2#L41096):**

  ```lm2
  math\transform\wavelib\setCWTScaleVector(input_wt input_scale input_J input_s0 input_dj)
  ```

  **C implementation:** [wavelib.c:1544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1544)

  Source: [wavelib.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-261) · [LMX adapter: math.lm2:41083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41083)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_2b8053aa691877ca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:261 (wavelib: setCWTScaleVector)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-261) · [LMX adapter: math.lm2:41083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41083)

- [`math\transform\setCWTScales`](../../docs/core_catalog/bindings/math.lm2#L41114)

  **Call shape [`setCWTScales`](../../docs/core_catalog/bindings/math.lm2#L41114):**

  ```lm2
  math\transform\wavelib\setCWTScales(input_wt input_s0 input_dj input_type input_power)
  ```

  **C implementation:** [wavelib.c:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1518)

  Source: [wavelib.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-259) · [LMX adapter: math.lm2:41101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41101)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4fc875d5f0ca72b6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:259 (wavelib: setCWTScales)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-259) · [LMX adapter: math.lm2:41101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41101)

- [`math\transform\setDWT2Extension`](../../docs/core_catalog/bindings/math.lm2#L41310)

  **Call shape [`setDWT2Extension`](../../docs/core_catalog/bindings/math.lm2#L41310):**

  ```lm2
  math\transform\wavelib\setDWT2Extension(input_wt input_extension)
  ```

  **C implementation:** [wavelib.c:3303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3303)

  Source: [wavelib.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-245) · [LMX adapter: math.lm2:41303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41303)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_a96fe56d3993c3d2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:245 (wavelib: setDWT2Extension)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-245) · [LMX adapter: math.lm2:41303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41303)

- [`math\transform\setDWTExtension`](../../docs/core_catalog/bindings/math.lm2#L41416)

  **Call shape [`setDWTExtension`](../../docs/core_catalog/bindings/math.lm2#L41416):**

  ```lm2
  math\transform\wavelib\setDWTExtension(input_wt input_extension)
  ```

  **C implementation:** [wavelib.c:3264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3264)

  Source: [wavelib.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-239) · [LMX adapter: math.lm2:41409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41409)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_b82e62778c552dbe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:239 (wavelib: setDWTExtension)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-239) · [LMX adapter: math.lm2:41409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41409)

<a id="example-capi_083f8084ae837c48"></a>
### LMX example · `getCWTScaleLength`

Estimate the grid size for a continuous wavelet transform of eight samples. Each scale describes the signal at one level of detail.

```lm2
ScalePositions:
    return: int
    run:
        int: samples := 8
        int: scales := math\transform\wavelib\getCWTScaleLength(samples)
        return: scales * samples
```

The library suggests 4 scales. Eight positions at each scale make 32 grid positions.

[`getCWTScaleLength`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_083f8084ae837c48) · [Reference inputs](../../docs/core_catalog/bindings/base_wavelib.help.lm2#L42) · [Call check](../../docs/core_catalog/bindings/base_wavelib.help.lm2#L54)

**Practical examples**

- [Haar decomposition and reconstruction](../../docs/core_catalog/bindings/help/base_wavelib.md#scenario-more_science_haar_reconstruction)

<a id="purpose-plans"></a>
## Plans, sizes and workspace

Plans and work buffers are created for a selected size and format. Check the permitted length and choose the next suitable size before allocating storage.

| Arguments | Meaning and use |
| --- | --- |
| `wt`, `obj`, `object` | Plan object whose settings are read/changed or storage released. |
| `wname`, `wave`, `method`, `extension`, `J`, `siglength`, `N` | Wavelet, method, boundary extension, decomposition levels and signal length. |
| `inp`, `signal`, `X`, `Y`, `wavecoeffs`, `coeffs`, `rows` | Input signal/matrix and coefficients; `rows` specifies the row count for 2D processing. |
| `denoised`, `thresh`, `level` | Denoised output signal, threshold method and selected level. |

- [`math\transform\conv_init`](../../docs/core_catalog/bindings/math.lm2#L41023)

  **Call shape [`conv_init`](../../docs/core_catalog/bindings/math.lm2#L41023):**

  ```lm2
  math\transform\wavelib\conv_init(input_N input_L)
  ```

  **C implementation:** [conv.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fconv.c&lang=en#line-55)

  Source: [wavelib.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-74) · [LMX adapter: math.lm2:41016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41016)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_211e472aa0d2e50a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:74 (wavelib: conv_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-74) · [LMX adapter: math.lm2:41016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41016)

- [`math\transform\denoise`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_d610d69a996555e0)

  **Call form `denoise`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=en#line-37) · [LMX description: base_wavelib.lmx:51](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=en#line-51)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_d610d69a996555e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\denoise_free`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_9642732f986c3705)

  **Call form `denoise_free`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=en#line-47) · [LMX description: base_wavelib.lmx:52](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=en#line-52)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_9642732f986c3705).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\denoise_init`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_db1209f59b05c66c)

  **Call form `denoise_init`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=en#line-15) · [LMX description: base_wavelib.lmx:53](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=en#line-53)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_db1209f59b05c66c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\dispWT2Coeffs`](../../docs/core_catalog/bindings/math.lm2#L41151)

  **Call shape [`dispWT2Coeffs`](../../docs/core_catalog/bindings/math.lm2#L41151):**

  ```lm2
  math\transform\wavelib\dispWT2Coeffs(input_A input_row input_col)
  ```

  **C implementation:** [wavelib.c:4047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4047)

  Source: [wavelib.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-285) · [LMX adapter: math.lm2:41143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41143)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_f6555ebbfb3adab5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:285 (wavelib: dispWT2Coeffs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-285) · [LMX adapter: math.lm2:41143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41143)

- [`math\transform\dwpt`](../../docs/core_catalog/bindings/math.lm2#L41255)

  **Call shape [`dwpt`](../../docs/core_catalog/bindings/math.lm2#L41255):**

  ```lm2
  math\transform\wavelib\dwpt(input_wt input_inp)
  ```

  **C implementation:** [wavelib.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1150)

  Source: [wavelib.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-223) · [LMX adapter: math.lm2:41248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41248)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_43f032a6b968a7fa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:223 (wavelib: dwpt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-223) · [LMX adapter: math.lm2:41248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41248)

- [`math\transform\getDWPTCoeffs`](../../docs/core_catalog/bindings/math.lm2#L41286)

  **Call shape [`getDWPTCoeffs`](../../docs/core_catalog/bindings/math.lm2#L41286):**

  ```lm2
  math\transform\wavelib\getDWPTCoeffs(input_wt input_X input_Y input_coeffs input_N)
  ```

  **C implementation:** [wavelib.c:1455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1455)

  Source: [wavelib.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-257) · [LMX adapter: math.lm2:41273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41273)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_e570752fc1ab069e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:257 (wavelib: getDWPTCoeffs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-257) · [LMX adapter: math.lm2:41273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41273)

- [`math\transform\getDWPTNodelength`](../../docs/core_catalog/bindings/math.lm2#L41268)

  **Call shape [`getDWPTNodelength`](../../docs/core_catalog/bindings/math.lm2#L41268):**

  ```lm2
  math\transform\wavelib\getDWPTNodelength(input_wt input_X)
  ```

  <a id="worked-capi_4a1f3d25be4691a1"></a>
  **LMX example · `getDWPTNodelength`**

  Compare the result of `getDWPTNodelength` with a threshold of 16, including the boundary.

  ```lm2
  int: measured := math\transform\wavelib\getDWPTNodelength(wt X)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [wavelib.c:1400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1400)

  Source: [wavelib.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-255) · [LMX adapter: math.lm2:41260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41260)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4a1f3d25be4691a1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:255 (wavelib: getDWPTNodelength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-255) · [LMX adapter: math.lm2:41260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41260)

- [`math\transform\getDWTmra`](../../docs/core_catalog/bindings/math.lm2#L41485)

  **Call shape [`getDWTmra`](../../docs/core_catalog/bindings/math.lm2#L41485):**

  ```lm2
  math\transform\wavelib\getDWTmra(input_wt input_wavecoeffs)
  ```

  **C implementation:** [wavelib.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-986)

  Source: [wavelib.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-219) · [LMX adapter: math.lm2:41476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41476) · [wavelib.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-986)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_868cb5a788edd286).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:219 (wavelib: getDWTmra)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-219) · [LMX adapter: math.lm2:41476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41476)

- [`math\transform\getMODWTmra`](../../docs/core_catalog/bindings/math.lm2#L41493)

  **Call shape [`getMODWTmra`](../../docs/core_catalog/bindings/math.lm2#L41493):**

  ```lm2
  math\transform\wavelib\getMODWTmra(input_wt input_wavecoeffs)
  ```

  **C implementation:** [wavelib.c:2943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-2943)

  Source: [wavelib.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-237) · [LMX adapter: math.lm2:41476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41476) · [wavelib.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-986)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4e368fa64c89e437).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:237 (wavelib: getMODWTmra)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-237) · [LMX adapter: math.lm2:41476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41476)

- [`math\transform\getSWTmra`](../../docs/core_catalog/bindings/math.lm2#L41501)

  **Call shape [`getSWTmra`](../../docs/core_catalog/bindings/math.lm2#L41501):**

  ```lm2
  math\transform\wavelib\getSWTmra(input_wt input_wavecoeffs)
  ```

  **C implementation:** [wavelib.c:2468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-2468)

  Source: [wavelib.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-231) · [LMX adapter: math.lm2:41476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41476) · [wavelib.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-986)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_b2f5e120252935c9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:231 (wavelib: getSWTmra)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-231) · [LMX adapter: math.lm2:41476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41476)

- [`math\transform\getWT2Coeffs`](../../docs/core_catalog/bindings/math.lm2#L41358)

  **Call shape [`getWT2Coeffs`](../../docs/core_catalog/bindings/math.lm2#L41358):**

  ```lm2
  math\transform\wavelib\getWT2Coeffs(input_wt input_wcoeffs input_level input_type input_rows input_cols)
  ```

  **C implementation:** [wavelib.c:4001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4001)

  Source: [wavelib.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-283) · [LMX adapter: math.lm2:41342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41342)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_7decb97f79f1ddb0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:283 (wavelib: getWT2Coeffs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-283) · [LMX adapter: math.lm2:41342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41342)

- [`math\transform\getWTREECoeffs`](../../docs/core_catalog/bindings/math.lm2#L41556)

  **Call shape [`getWTREECoeffs`](../../docs/core_catalog/bindings/math.lm2#L41556):**

  ```lm2
  math\transform\wavelib\getWTREECoeffs(input_wt input_X input_Y input_coeffs input_N)
  ```

  **C implementation:** [wavelib.c:1416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1416)

  Source: [wavelib.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-253) · [LMX adapter: math.lm2:41543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41543)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_60ebd134b37cc450).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:253 (wavelib: getWTREECoeffs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-253) · [LMX adapter: math.lm2:41543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41543)

- [`math\transform\getWTREENodelength`](../../docs/core_catalog/bindings/math.lm2#L41538)

  **Call shape [`getWTREENodelength`](../../docs/core_catalog/bindings/math.lm2#L41538):**

  ```lm2
  math\transform\wavelib\getWTREENodelength(input_wt input_X)
  ```

  **C implementation:** [wavelib.c:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1384)

  Source: [wavelib.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-251) · [LMX adapter: math.lm2:41530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41530)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_beeaeb65e382cfa3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:251 (wavelib: getWTREENodelength)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-251) · [LMX adapter: math.lm2:41530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41530)

- [`math\transform\idwpt`](../../docs/core_catalog/bindings/math.lm2#L41298)

  **Call shape [`idwpt`](../../docs/core_catalog/bindings/math.lm2#L41298):**

  ```lm2
  math\transform\wavelib\idwpt(input_wt input_dwtop)
  ```

  **C implementation:** [wavelib.c:1894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1894)

  Source: [wavelib.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-225) · [LMX adapter: math.lm2:41291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41291)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_9db07e5a0b125fec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:225 (wavelib: idwpt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-225) · [LMX adapter: math.lm2:41291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41291)

- [`math\transform\iswt`](../../docs/core_catalog/bindings/math.lm2#L41472)

  **Call shape [`iswt`](../../docs/core_catalog/bindings/math.lm2#L41472):**

  ```lm2
  math\transform\wavelib\iswt(input_wt input_swtop)
  ```

  **C implementation:** [wavelib.c:2490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-2490)

  Source: [wavelib.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-229) · [LMX adapter: math.lm2:41465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41465)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_d5e7efd9b40849da).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:229 (wavelib: iswt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-229) · [LMX adapter: math.lm2:41465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41465)

- [`math\transform\iswt2`](../../docs/core_catalog/bindings/math.lm2#L41393)

  **Call shape [`iswt2`](../../docs/core_catalog/bindings/math.lm2#L41393):**

  ```lm2
  math\transform\wavelib\iswt2(input_wt input_wavecoeffs input_oup)
  ```

  **C implementation:** [wavelib.c:3764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3764)

  Source: [wavelib.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-277) · [LMX adapter: math.lm2:41384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41384)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_5f9fa70e79c28176).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:277 (wavelib: iswt2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-277) · [LMX adapter: math.lm2:41384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41384)

- [`math\transform\kfc_cleanup`](../../docs/core_catalog/bindings/math.lm2#L40156)

  free all cached objects

  **Call shape [`kfc_cleanup`](../../docs/core_catalog/bindings/math.lm2#L40156):**

  ```lm2
  math\transform\kissfft\kfc_cleanup()
  ```

  **C implementation:** [kfc.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.c&lang=en#line-63)

  Source: [kfc.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.h&lang=en#line-47) · [LMX adapter: math.lm2:40151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40151) · [kfc.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.h&lang=en#line-48) · [LMX adapter: math.lm2:40151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40151)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_99508543c44899a0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\mad`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_953e0b2b1aed8f89)

  **Call form `mad`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=en#line-52) · [LMX description: base_wavelib.lmx:78](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=en#line-78)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_953e0b2b1aed8f89).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\setDWPTEntropy`](../../docs/core_catalog/bindings/math.lm2#L41243)

  **Call shape [`setDWPTEntropy`](../../docs/core_catalog/bindings/math.lm2#L41243):**

  ```lm2
  math\transform\wavelib\setDWPTEntropy(input_wt input_entropy input_eparam)
  ```

  **C implementation:** [wavelib.c:3328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3328)

  Source: [wavelib.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-247) · [LMX adapter: math.lm2:41233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41233)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_a065b04b72bbe16a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:247 (wavelib: setDWPTEntropy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-247) · [LMX adapter: math.lm2:41233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41233)

- [`math\transform\setDWPTExtension`](../../docs/core_catalog/bindings/math.lm2#L41228)

  **Call shape [`setDWPTExtension`](../../docs/core_catalog/bindings/math.lm2#L41228):**

  ```lm2
  math\transform\wavelib\setDWPTExtension(input_wt input_extension)
  ```

  **C implementation:** [wavelib.c:3290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3290)

  Source: [wavelib.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-243) · [LMX adapter: math.lm2:41221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41221)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4c62ac78d2aa3162).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:243 (wavelib: setDWPTExtension)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-243) · [LMX adapter: math.lm2:41221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41221)

- [`math\transform\setDenoiseMethod`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_48c76368f5cc260a)

  **Call form `setDenoiseMethod`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=en#line-39) · [LMX description: base_wavelib.lmx:89](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=en#line-89)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_48c76368f5cc260a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\setDenoiseParameters`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_91b5dfa30ee38f07)

  **Call form `setDenoiseParameters`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=en#line-45) · [LMX description: base_wavelib.lmx:90](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=en#line-90)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_91b5dfa30ee38f07).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\setDenoiseWTExtension`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4c3dca67b4a11b16)

  **Call form `setDenoiseWTExtension`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=en#line-43) · [LMX description: base_wavelib.lmx:91](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4c3dca67b4a11b16).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\setDenoiseWTMethod`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4590f3bda001078f)

  **Call form `setDenoiseWTMethod`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=en#line-41) · [LMX description: base_wavelib.lmx:92](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=en#line-92)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4590f3bda001078f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\setWTConv`](../../docs/core_catalog/bindings/math.lm2#L41405)

  **Call shape [`setWTConv`](../../docs/core_catalog/bindings/math.lm2#L41405):**

  ```lm2
  math\transform\wavelib\setWTConv(input_wt input_cmethod)
  ```

  **C implementation:** [wavelib.c:3349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3349)

  Source: [wavelib.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-249) · [LMX adapter: math.lm2:41398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41398)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_e417438a54aed4ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:249 (wavelib: setWTConv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-249) · [LMX adapter: math.lm2:41398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41398)

- [`math\transform\setWTREEExtension`](../../docs/core_catalog/bindings/math.lm2#L41513)

  **Call shape [`setWTREEExtension`](../../docs/core_catalog/bindings/math.lm2#L41513):**

  ```lm2
  math\transform\wavelib\setWTREEExtension(input_wt input_extension)
  ```

  **C implementation:** [wavelib.c:3277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3277)

  Source: [wavelib.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-241) · [LMX adapter: math.lm2:41506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41506)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_d7beeea8e21e2cf4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:241 (wavelib: setWTREEExtension)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-241) · [LMX adapter: math.lm2:41506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41506)

- [`math\transform\sureshrink`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_b628ba5f93808aad)

  **Call form `sureshrink`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=en#line-33) · [LMX description: base_wavelib.lmx:95](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=en#line-95)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_b628ba5f93808aad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\swt`](../../docs/core_catalog/bindings/math.lm2#L41442)

  **Call shape [`swt`](../../docs/core_catalog/bindings/math.lm2#L41442):**

  ```lm2
  math\transform\wavelib\swt(input_wt input_inp)
  ```

  **C implementation:** [wavelib.c:2311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-2311)

  Source: [wavelib.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-227) · [LMX adapter: math.lm2:41421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41421)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_b772e5a05fcfeb27).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:227 (wavelib: swt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-227) · [LMX adapter: math.lm2:41421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41421)

- [`math\transform\swt2`](../../docs/core_catalog/bindings/math.lm2#L41337)

  **Call shape [`swt2`](../../docs/core_catalog/bindings/math.lm2#L41337):**

  ```lm2
  math\transform\wavelib\swt2(input_wt input_inp)
  ```

  **C implementation:** [wavelib.c:3684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3684)

  Source: [wavelib.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-275) · [LMX adapter: math.lm2:41315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41315)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_9c91e9acabef4a4c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:275 (wavelib: swt2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-275) · [LMX adapter: math.lm2:41315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41315)

- [`math\transform\visushrink`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_70adcb569b4fe9bf)

  **Call form `visushrink`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwauxlib.h&lang=en#line-31) · [LMX description: base_wavelib.lmx:98](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_wavelib.lmx&lang=en#line-98)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_70adcb569b4fe9bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\wave_free`](../../docs/core_catalog/bindings/math.lm2#L41585)

  **Call shape [`wave_free`](../../docs/core_catalog/bindings/math.lm2#L41585):**

  ```lm2
  math\transform\wavelib\wave_free(input_object)
  ```

  **C implementation:** [wavelib.c:4264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4264)

  Source: [wavelib.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-299) · [LMX adapter: math.lm2:41580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41580)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_a03d2a1a7379fb65).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:299 (wavelib: wave_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-299) · [LMX adapter: math.lm2:41580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41580)

- [`math\transform\wave_init`](../../docs/core_catalog/bindings/math.lm2#L40933)

  **Call shape [`wave_init`](../../docs/core_catalog/bindings/math.lm2#L40933):**

  ```lm2
  math\transform\wavelib\wave_init(input_wname)
  ```

  **C implementation:** [wavelib.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-14)

  Source: [wavelib.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-29) · [LMX adapter: math.lm2:40928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40928)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_32b928228bb44578).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:29 (wavelib: wave_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-29) · [LMX adapter: math.lm2:40928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-40928)

- [`math\transform\wave_summary`](../../docs/core_catalog/bindings/math.lm2#L41576)

  **Call shape [`wave_summary`](../../docs/core_catalog/bindings/math.lm2#L41576):**

  ```lm2
  math\transform\wavelib\wave_summary(input_obj)
  ```

  **C implementation:** [wavelib.c:4060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4060)

  Source: [wavelib.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-287) · [LMX adapter: math.lm2:41571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41571)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_8769c93ac9a85ba3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:287 (wavelib: wave_summary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-287) · [LMX adapter: math.lm2:41571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41571)

- [`math\transform\wpt_free`](../../docs/core_catalog/bindings/math.lm2#L41605)

  **Call shape [`wpt_free`](../../docs/core_catalog/bindings/math.lm2#L41605):**

  ```lm2
  math\transform\wavelib\wpt_free(input_object)
  ```

  **C implementation:** [wavelib.c:4276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4276)

  Source: [wavelib.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-305) · [LMX adapter: math.lm2:41600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41600)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_163639cb77e47a2a).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:305 (wavelib: wpt_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-305) · [LMX adapter: math.lm2:41600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41600)

- [`math\transform\wpt_init`](../../docs/core_catalog/bindings/math.lm2#L41202)

  **Call shape [`wpt_init`](../../docs/core_catalog/bindings/math.lm2#L41202):**

  ```lm2
  math\transform\wavelib\wpt_init(input_wave input_siglength input_J)
  ```

  **C implementation:** [wavelib.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-198)

  Source: [wavelib.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-139) · [LMX adapter: math.lm2:41192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41192)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_6b5751ec676b5fc7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:139 (wavelib: wpt_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-139) · [LMX adapter: math.lm2:41192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41192)

- [`math\transform\wpt_summary`](../../docs/core_catalog/bindings/math.lm2#L41614)

  **Call shape [`wpt_summary`](../../docs/core_catalog/bindings/math.lm2#L41614):**

  ```lm2
  math\transform\wavelib\wpt_summary(input_wt)
  ```

  **C implementation:** [wavelib.c:4158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4158)

  Source: [wavelib.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-293) · [LMX adapter: math.lm2:41609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41609)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_acd1d5ad4a3e735e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:293 (wavelib: wpt_summary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-293) · [LMX adapter: math.lm2:41609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41609)

- [`math\transform\wt2_free`](../../docs/core_catalog/bindings/math.lm2#L41634)

  **Call shape [`wt2_free`](../../docs/core_catalog/bindings/math.lm2#L41634):**

  ```lm2
  math\transform\wavelib\wt2_free(input_wt)
  ```

  **C implementation:** [wavelib.c:4284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4284)

  Source: [wavelib.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-309) · [LMX adapter: math.lm2:41629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41629)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_496716d982e9e6dc).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:309 (wavelib: wt2_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-309) · [LMX adapter: math.lm2:41629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41629)

- [`math\transform\wt2_init`](../../docs/core_catalog/bindings/math.lm2#L41187)

  **Call shape [`wt2_init`](../../docs/core_catalog/bindings/math.lm2#L41187):**

  ```lm2
  math\transform\wavelib\wt2_init(input_wave input_method input_rows input_cols input_J)
  ```

  **C implementation:** [wavelib.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-369)

  Source: [wavelib.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-196) · [LMX adapter: math.lm2:41173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41173)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_e417b9633363c89d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:196 (wavelib: wt2_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-196) · [LMX adapter: math.lm2:41173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41173)

- [`math\transform\wt2_summary`](../../docs/core_catalog/bindings/math.lm2#L41640)

  **Call shape [`wt2_summary`](../../docs/core_catalog/bindings/math.lm2#L41640):**

  ```lm2
  math\transform\wavelib\wt2_summary(input_wt)
  ```

  **C implementation:** [wavelib.c:4223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4223)

  Source: [wavelib.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-297) · [LMX adapter: math.lm2:41629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41629)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_21eee4040705c64e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:297 (wavelib: wt2_summary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-297) · [LMX adapter: math.lm2:41629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41629)

- [`math\transform\wt_free`](../../docs/core_catalog/bindings/math.lm2#L41660)

  **Call shape [`wt_free`](../../docs/core_catalog/bindings/math.lm2#L41660):**

  ```lm2
  math\transform\wavelib\wt_free(input_object)
  ```

  **C implementation:** [wavelib.c:4268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4268)

  Source: [wavelib.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-301) · [LMX adapter: math.lm2:41655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41655)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_b2b384b494bafc16).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:301 (wavelib: wt_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-301) · [LMX adapter: math.lm2:41655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41655)

- [`math\transform\wt_init`](../../docs/core_catalog/bindings/math.lm2#L41168)

  **Call shape [`wt_init`](../../docs/core_catalog/bindings/math.lm2#L41168):**

  ```lm2
  math\transform\wavelib\wt_init(input_wave input_method input_siglength input_J)
  ```

  **C implementation:** [wavelib.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-40)

  Source: [wavelib.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-86) · [LMX adapter: math.lm2:41156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41156)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_5376050f6d67c1a1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:86 (wavelib: wt_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-86) · [LMX adapter: math.lm2:41156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41156)

- [`math\transform\wt_summary`](../../docs/core_catalog/bindings/math.lm2#L41669)

  **Call shape [`wt_summary`](../../docs/core_catalog/bindings/math.lm2#L41669):**

  ```lm2
  math\transform\wavelib\wt_summary(input_wt)
  ```

  **C implementation:** [wavelib.c:4093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4093)

  Source: [wavelib.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-289) · [LMX adapter: math.lm2:41664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41664)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_32fcd698d8ec8ca5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:289 (wavelib: wt_summary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-289) · [LMX adapter: math.lm2:41664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41664)

- [`math\transform\wtree`](../../docs/core_catalog/bindings/math.lm2#L41525)

  **Call shape [`wtree`](../../docs/core_catalog/bindings/math.lm2#L41525):**

  ```lm2
  math\transform\wavelib\wtree(input_wt input_inp)
  ```

  **C implementation:** [wavelib.c:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1008)

  Source: [wavelib.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-221) · [LMX adapter: math.lm2:41518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41518)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_1728cff4783058d9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:221 (wavelib: wtree)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-221) · [LMX adapter: math.lm2:41518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41518)

- [`math\transform\wtree_free`](../../docs/core_catalog/bindings/math.lm2#L41689)

  **Call shape [`wtree_free`](../../docs/core_catalog/bindings/math.lm2#L41689):**

  ```lm2
  math\transform\wavelib\wtree_free(input_object)
  ```

  **C implementation:** [wavelib.c:4272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4272)

  Source: [wavelib.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-303) · [LMX adapter: math.lm2:41684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41684)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4c69c8588e95ea15).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:303 (wavelib: wtree_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-303) · [LMX adapter: math.lm2:41684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41684)

- [`math\transform\wtree_init`](../../docs/core_catalog/bindings/math.lm2#L41216)

  **Call shape [`wtree_init`](../../docs/core_catalog/bindings/math.lm2#L41216):**

  ```lm2
  math\transform\wavelib\wtree_init(input_wave input_siglength input_J)
  ```

  **C implementation:** [wavelib.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-136)

  Source: [wavelib.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-112) · [LMX adapter: math.lm2:41206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41206)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_3cdd0875904a0ed8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:112 (wavelib: wtree_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-112) · [LMX adapter: math.lm2:41206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41206)

- [`math\transform\wtree_summary`](../../docs/core_catalog/bindings/math.lm2#L41698)

  **Call shape [`wtree_summary`](../../docs/core_catalog/bindings/math.lm2#L41698):**

  ```lm2
  math\transform\wavelib\wtree_summary(input_wt)
  ```

  **C implementation:** [wavelib.c:4126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4126)

  Source: [wavelib.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-291) · [LMX adapter: math.lm2:41693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41693)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_d1a6083cb1671f35).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [C source: wavelib.h:291 (wavelib: wtree_summary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fheader%2Fwavelib.h&lang=en#line-291) · [LMX adapter: math.lm2:41693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-41693)

[All operator groups](../operators.en.md)
