# Signal transforms

Signal transforms — the KISS FFT, PFFFT and wavelib libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\transform`.

Choose length, direction and real or complex format before transforming data. Repeated transforms of the same size use a prepared plan. Wavelet transforms additionally select a wavelet and decomposition levels.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| KISS FFT | [Help](../../docs/core_catalog/bindings/base_kissfft.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_kissfft.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L40251) | Small mixed-radix Fourier transforms. |
| wavelib | [Help](../../docs/core_catalog/bindings/base_wavelib.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_wavelib.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L41295) | Discrete, packet and continuous wavelet transforms. |
| PFFFT | [Help](../../docs/core_catalog/bindings/numeric_extra_pffft.help.lm2) · [Example](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L40579) | Single- and double-precision FFT support with aligned buffers and transform-specific size restrictions. |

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

- [`math\transform\fft_init`](../../docs/core_catalog/bindings/math.lm2#L41403)

  hsfft.c

  **Call shape [`fft_init`](../../docs/core_catalog/bindings/math.lm2#L41403):**

  ```lm2
  math\transform\wavelib\fft_init(input_N input_sgn)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Created on: Apr 14, 2013
  Author: Rafat Hussain

  </details>

  **C implementation:** [hsfft.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fhsfft.c&lang=en#line-11)

  Source: [hsfft.c:1](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/src/hsfft.c#L1) · [wavelib.h:52](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_f17cead4809255ae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: fft_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L52)

- [`math\transform\fft_real_init`](../../docs/core_catalog/bindings/math.lm2#L41415)

  real.c

  **Call shape [`fft_real_init`](../../docs/core_catalog/bindings/math.lm2#L41415):**

  ```lm2
  math\transform\wavelib\fft_real_init(input_N input_sgn)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Created on: Apr 20, 2013
  Author: Rafat Hussain

  </details>

  **C implementation:** [real.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Freal.c&lang=en#line-10)

  Source: [real.c:1](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/src/real.c#L1) · [wavelib.h:65](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_f9816f5992956126).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: fft_real_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L65)

- [`math\transform\kfc_fft`](../../docs/core_catalog/bindings/math.lm2#L40421)

  forward complex FFT

  **Call shape [`kfc_fft`](../../docs/core_catalog/bindings/math.lm2#L40421):**

  ```lm2
  math\transform\kissfft\kfc_fft(input_nfft input_fin input_fout)
  ```

  **C implementation:** [kfc.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.c&lang=en#line-75)

  Source: [kfc.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L42) · [kfc.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_efbe456a765fdfa1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kfc_ifft`](../../docs/core_catalog/bindings/math.lm2#L40429)

  reverse complex FFT

  **Call shape [`kfc_ifft`](../../docs/core_catalog/bindings/math.lm2#L40429):**

  ```lm2
  math\transform\kissfft\kfc_ifft(input_nfft input_fin input_fout)
  ```

  **C implementation:** [kfc.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.c&lang=en#line-80)

  Source: [kfc.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L44) · [kfc.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_4d486dcd91cde067).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fft`](../../docs/core_catalog/bindings/math.lm2#L40443)

  kiss_fft(cfg,in_out_buf)

  **Call shape [`kiss_fft`](../../docs/core_catalog/bindings/math.lm2#L40443):**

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

  Source: [kiss_fft.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L119) · [kiss_fft.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L129)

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
          [4]float: values [1.0, 2.0, 3.0, 0.0]
          [4]float: taps [1.0, -1.0, 0.0, 0.0]
          [4]float: expected [1.0, 1.0, 1.0, -3.0]
          [4]math\transform\kissfft\kiss_fft_cpx: input
          [4]math\transform\kissfft\kiss_fft_cpx: filter
          [4]math\transform\kissfft\kiss_fft_cpx: a
          [4]math\transform\kissfft\kiss_fft_cpx: b
          [4]math\transform\kissfft\kiss_fft_cpx: product
          [4]math\transform\kissfft\kiss_fft_cpx: output
          int: i 0
          while: i < 4
              input[i]\r := values[i]
              input[i]\i := 0.0
              filter[i]\r := taps[i]
              filter[i]\i := 0.0
              i := i + 1
          math\transform\kissfft\kiss_fft_cfg: forward math\transform\kiss_fft_alloc(4 0 0 0)
          math\transform\kissfft\kiss_fft_cfg: inverse math\transform\kiss_fft_alloc(4 1 0 0)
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

- [`math\transform\kiss_fft_alloc`](../../docs/core_catalog/bindings/math.lm2#L40392)

  kiss_fft_alloc

  **Call shape [`kiss_fft_alloc`](../../docs/core_catalog/bindings/math.lm2#L40392):**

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

  Source: [kiss_fft.c:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.c#L330) · [kiss_fft.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_8318dc5908d4364d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fft_cleanup`](../../docs/core_catalog/bindings/math.lm2#L40546)

  Cleans up some memory that gets managed internally. Not necessary to call, but it might clean up your compiler output to call this before you exit.

  **Call shape [`kiss_fft_cleanup`](../../docs/core_catalog/bindings/math.lm2#L40546):**

  ```lm2
  math\transform\kissfft\kiss_fft_cleanup()
  ```

  **C implementation:** [kiss_fft.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=en#line-403)

  Source: [kiss_fft.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L140) · [kiss_fft.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_6b5e51bf4cb6ae9f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fft_next_fast_size`](../../docs/core_catalog/bindings/math.lm2#L40280)

  Returns the smallest integer k, such that k>=n and k has only "fast" factors (2,3,5)

  **LMX example:**

  ```lm2
  math\transform\kissfft\kiss_fft_next_fast_size(17)
  ```

  Expected result — `18`.

  **Call shape [`kiss_fft_next_fast_size`](../../docs/core_catalog/bindings/math.lm2#L40280):**

  ```lm2
  math\transform\kissfft\kiss_fft_next_fast_size(input_n)
  ```

  **C implementation:** [kiss_fft.c:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=en#line-408)

  Source: [kiss_fft.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L147) · [kiss_fft.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_4488a19c73e22051).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fft_stride`](../../docs/core_catalog/bindings/math.lm2#L40459)

  A more generic version of the above function. It reads its input from every Nth sample.

  **Call shape [`kiss_fft_stride`](../../docs/core_catalog/bindings/math.lm2#L40459):**

  ```lm2
  math\transform\kissfft\kiss_fft_stride(input_cfg input_fin input_fout input_fin_stride)
  ```

  **C implementation:** [kiss_fft.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=en#line-371)

  Source: [kiss_fft.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L131) · [kiss_fft.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L134)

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
          [8]float: values [1.0, 2.0, 0.0, 2.0, -1.0, 2.0, 0.0, 2.0]
          [8]math\transform\kissfft\kiss_fft_cpx: interleaved
          [4]math\transform\kissfft\kiss_fft_cpx: left
          [4]math\transform\kissfft\kiss_fft_cpx: right
          int: i 0
          while: i < 8
              interleaved[i]\r := values[i]
              interleaved[i]\i := 0.0
              i := i + 1
          math\transform\kissfft\kiss_fft_cfg: plan math\transform\kiss_fft_alloc(4 0 0 0)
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

- [`math\transform\kiss_fftnd`](../../docs/core_catalog/bindings/math.lm2#L40473)

  This works by tackling one dimension at a time.

  **Call shape [`kiss_fftnd`](../../docs/core_catalog/bindings/math.lm2#L40473):**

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

  Source: [kiss_fftnd.c:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftnd.c#L94) · [kiss_fftnd.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftnd.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_c4861bb39d1b570d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fftnd_alloc`](../../docs/core_catalog/bindings/math.lm2#L40358)

  **Call shape [`kiss_fftnd_alloc`](../../docs/core_catalog/bindings/math.lm2#L40358):**

  ```lm2
  math\transform\kissfft\kiss_fftnd_alloc(input_dims input_ndims input_inverse_fft input_mem input_lenmem)
  ```

  **C implementation:** [kiss_fftnd.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftnd.c&lang=en#line-20)

  Source: [kiss_fftnd.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftnd.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_e00b29335be3d451).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fftndr`](../../docs/core_catalog/bindings/math.lm2#L40502)

  dims[0] must be even

  **Call shape [`kiss_fftndr`](../../docs/core_catalog/bindings/math.lm2#L40502):**

  ```lm2
  math\transform\kissfft\kiss_fftndr(input_cfg input_timedata input_freqdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If you don't care to allocate space, use mem = lenmem = NULL

  </details>

  **C implementation:** [kiss_fftndr.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.c&lang=en#line-74)

  Source: [kiss_fftndr.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftndr.h#L24) · [kiss_fftndr.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftndr.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_4ca8e1bfccf3006f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fftndr_alloc`](../../docs/core_catalog/bindings/math.lm2#L40375)

  **Call shape [`kiss_fftndr_alloc`](../../docs/core_catalog/bindings/math.lm2#L40375):**

  ```lm2
  math\transform\kissfft\kiss_fftndr_alloc(input_dims input_ndims input_inverse_fft input_mem input_lenmem)
  ```

  **C implementation:** [kiss_fftndr.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.c&lang=en#line-30)

  Source: [kiss_fftndr.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftndr.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_853c2de1df470a8e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fftndri`](../../docs/core_catalog/bindings/math.lm2#L40488)

  input timedata has dims[0] X dims[1] X ... X dims[ndims-1] scalar points output freqdata has dims[0] X dims[1] X ... X dims[ndims-1]/2+1 complex points

  **Call shape [`kiss_fftndri`](../../docs/core_catalog/bindings/math.lm2#L40488):**

  ```lm2
  math\transform\kissfft\kiss_fftndri(input_cfg input_freqdata input_timedata)
  ```

  **C implementation:** [kiss_fftndr.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.c&lang=en#line-100)

  Source: [kiss_fftndr.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftndr.h#L35) · [kiss_fftndr.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftndr.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_4214401cc8fa50ce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fftr`](../../docs/core_catalog/bindings/math.lm2#L40530)

  nfft must be even

  **Call shape [`kiss_fftr`](../../docs/core_catalog/bindings/math.lm2#L40530):**

  ```lm2
  math\transform\kissfft\kiss_fftr(input_cfg input_timedata input_freqdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If you don't care to allocate space, use mem = lenmem = NULL

  </details>

  **C implementation:** [kiss_fftr.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.c&lang=en#line-63)

  Source: [kiss_fftr.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftr.h#L30) · [kiss_fftr.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftr.h#L37)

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
          [8]math\transform\kissfft\kiss_fft_scalar: input [1.0, 0.0, -1.0, 0.0, 1.0, 0.0, -1.0, 0.0]
          [8]math\transform\kissfft\kiss_fft_scalar: restored
          [5]math\transform\kissfft\kiss_fft_cpx: spectrum
          math\transform\kissfft\kiss_fftr_cfg: forward math\transform\kiss_fftr_alloc(8 0 0 0)
          math\transform\kissfft\kiss_fftr_cfg: inverse math\transform\kiss_fftr_alloc(8 1 0 0)
          Standard\assert(forward != 0)
          Standard\assert(inverse != 0)
          math\transform\kiss_fftr(forward @input[0] @spectrum[0])
          int: k 0
          while: k < 5
              float: expected 0.0
              if: k = 2
                  expected := 4.0
              Standard\assert(math\fabs(spectrum[k]\r - expected) < 1e-5)
              Standard\assert(math\fabs(spectrum[k]\i) < 1e-5)
              k := k + 1
          math\transform\kiss_fftri(inverse @spectrum[0] @restored[0])
          int: i 0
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

- [`math\transform\kiss_fftr_alloc`](../../docs/core_catalog/bindings/math.lm2#L40407)

  **Call shape [`kiss_fftr_alloc`](../../docs/core_catalog/bindings/math.lm2#L40407):**

  ```lm2
  math\transform\kissfft\kiss_fftr_alloc(input_nfft input_inverse_fft input_mem input_lenmem)
  ```

  **C implementation:** [kiss_fftr.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.c&lang=en#line-21)

  Source: [kiss_fftr.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftr.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_1bd7eeaf6e1b9b01).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\kiss_fftri`](../../docs/core_catalog/bindings/math.lm2#L40516)

  input timedata has nfft scalar points output freqdata has nfft/2+1 complex points

  **Call shape [`kiss_fftri`](../../docs/core_catalog/bindings/math.lm2#L40516):**

  ```lm2
  math\transform\kissfft\kiss_fftri(input_cfg input_freqdata input_timedata)
  ```

  **C implementation:** [kiss_fftr.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.c&lang=en#line-119)

  Source: [kiss_fftr.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftr.h#L38) · [kiss_fftr.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftr.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_f184bbf783bbdf1e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\pffastconv_apply`](../../docs/core_catalog/bindings/math.lm2#L40765)

  Perform the fast convolution.

  **Call shape [`pffastconv_apply`](../../docs/core_catalog/bindings/math.lm2#L40765):**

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

  Source: [pffastconv.h:149](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L149) · [pffastconv.h:174](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_8e7e537cd920f1cf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffastconv_apply](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L174)

- [`math\transform\pffastconv_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L41167)

  **Call shape [`pffastconv_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L41167):**

  ```lm2
  math\transform\pffft\pffastconv_destroy_setup(input_arg1)
  ```

  **C implementation:** [pffastconv.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=en#line-128)

  Source: [pffastconv.h:147](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L147) · [pffastconv.c:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pffft/src/pffastconv.c#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_afff1c9f7173eae8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffastconv_destroy_setup](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L147)

- [`math\transform\pffastconv_free`](../../docs/core_catalog/bindings/math.lm2#L41148)

  **Call shape [`pffastconv_free`](../../docs/core_catalog/bindings/math.lm2#L41148):**

  ```lm2
  math\transform\pffft\pffastconv_free(input_arg1)
  ```

  **C implementation:** [pffastconv.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=en#line-32)

  Source: [pffastconv.h:177](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L177) · [pffastconv.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pffft/src/pffastconv.c#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_23848ec2258efce2).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffastconv_free](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L177)

- [`math\transform\pffastconv_malloc`](../../docs/core_catalog/bindings/math.lm2#L41196)

  detect compiler flavour

  **Call shape [`pffastconv_malloc`](../../docs/core_catalog/bindings/math.lm2#L41196):**

  ```lm2
  math\transform\pffft\pffastconv_malloc(input_nb_bytes)
  ```

  **C implementation:** [pffastconv.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=en#line-27)

  Source: [pffastconv.c:18](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/src/pffastconv.c#L18) · [pffastconv.h:176](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_096bbfdadcade5ba).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffastconv_malloc](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L176)

- [`math\transform\pffastconv_new_setup`](../../docs/core_catalog/bindings/math.lm2#L40674)

  prepare for performing fast convolution(s) of 'filterLen' with input 'blockLen'. The output 'blockLen' might be bigger to allow the fast convolution.

  **Call shape [`pffastconv_new_setup`](../../docs/core_catalog/bindings/math.lm2#L40674):**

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

  Source: [pffastconv.h:136](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L136) · [pffastconv.h:145](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_0a335932014b1ae5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffastconv_new_setup](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L145)

- [`math\transform\pffastconv_simd_size`](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_9c5dbab43042a659)

  return 4 or 1 wether support SSE/Altivec instructions was enabled when building pffft.c

  **Call form `pffastconv_simd_size`:** C99 f() does not establish the argument contract

  **C implementation:** [pffastconv.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffastconv.c&lang=en#line-37)

  Source: [pffastconv.h:179](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L179) · [pffastconv.h:180](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L180)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_9c5dbab43042a659).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffastconv_simd_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffastconv.h#L180)

- [`math\transform\pffft_aligned_free`](../../docs/core_catalog/bindings/math.lm2#L41153)

  **Call shape [`pffft_aligned_free`](../../docs/core_catalog/bindings/math.lm2#L41153):**

  ```lm2
  math\transform\pffft\pffft_aligned_free(input_arg1)
  ```

  **C implementation:** [pffft_common.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-48)

  Source: [pffft.h:320](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L320) · [pffft_common.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pffft/src/pffft_common.c#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_625135b660c577ff).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_aligned_free](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L320)

- [`math\transform\pffft_aligned_malloc`](../../docs/core_catalog/bindings/math.lm2#L41203)

  the float buffers must have the correct alignment (16-byte boundary on intel and powerpc). This function may be used to obtain such correctly aligned buffers.

  **Call shape [`pffft_aligned_malloc`](../../docs/core_catalog/bindings/math.lm2#L41203):**

  ```lm2
  math\transform\pffft\pffft_aligned_malloc(input_nb_bytes)
  ```

  **C implementation:** [pffft_common.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-47)

  Source: [pffft.h:314](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L314) · [pffft.h:319](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L319)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_3c43fd9c8cec40c2).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_aligned_malloc](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L319)

- [`math\transform\pffft_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L41185)

  **Call shape [`pffft_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L41185):**

  ```lm2
  math\transform\pffft\pffft_destroy_setup(input_arg1)
  ```

  **Implementation in header:** [pffft_priv_impl.h:2200 (FUNC_DESTROY)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2200)

  Source: [pffft.h:135](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_bb07286e208ce8a1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_destroy_setup](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L135)

- [`math\transform\pffft_is_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40638)

  simple helper to determine if power of 2 - returns bool

  **Call shape [`pffft_is_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40638):**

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
          int: samples 768
          return: math\transform\pffft\pffft_is_power_of_two(samples)
  ```

  The result is 0. The length falls between 512 and 1,024.

  **C implementation:** [pffft_common.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-50)

  Source: [pffft.h:299](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L299) · [pffft.h:300](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L300)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_188a6ab40bb54de2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_is_power_of_two](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L300)

- [`math\transform\pffft_is_valid_size`](../../docs/core_catalog/bindings/math.lm2#L40688)

  simple helper to determine size N is valid - factorizable to pffft_min_fft_size() with factors 2, 3, 5 returns bool

  **Call shape [`pffft_is_valid_size`](../../docs/core_catalog/bindings/math.lm2#L40688):**

  ```lm2
  math\transform\pffft\pffft_is_valid_size(input_N input_cplx)
  ```

  **Implementation in header:** [pffft_priv_impl.h:91 (FUNC_IS_VALID_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-91)

  Source: [pffft.h:302](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L302) · [pffft.h:306](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L306)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_a3e174b4f11c18dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_is_valid_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L306)

- [`math\transform\pffft_min_fft_size`](../../docs/core_catalog/bindings/math.lm2#L41133)

  simple helper to get minimum possible fft size

  **Call shape [`pffft_min_fft_size`](../../docs/core_catalog/bindings/math.lm2#L41133):**

  ```lm2
  math\transform\pffft\pffft_min_fft_size(input_transform)
  ```

  <a id="worked-capi_9e60a93b1dd3493c"></a>
  **LMX example · `pffft_min_fft_size`**

  Compare the result of `pffft_min_fft_size` with a threshold of 16, including the boundary.

  ```lm2
  int: measured math\transform\pffft\pffft_min_fft_size(transform)
  int: atLeast16 measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **Implementation in header:** [pffft_priv_impl.h:78 (FUNC_MIN_FFT_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-78)

  Source: [pffft.h:291](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L291) · [pffft.h:292](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L292)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_9e60a93b1dd3493c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_min_fft_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L292)

- [`math\transform\pffft_nearest_transform_size`](../../docs/core_catalog/bindings/math.lm2#L40737)

  determine nearest valid transform size (by brute-force testing) - factorizable to pffft_min_fft_size() with factors 2, 3, 5.

  **Call shape [`pffft_nearest_transform_size`](../../docs/core_catalog/bindings/math.lm2#L40737):**

  ```lm2
  math\transform\pffft\pffft_nearest_transform_size(input_N input_cplx input_higher)
  ```

  **Implementation in header:** [pffft_priv_impl.h:100 (FUNC_NEAREST_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-100)

  Source: [pffft.h:308](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L308) · [pffft.h:312](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L312)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_f1cd2a169f04671b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_nearest_transform_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L312)

- [`math\transform\pffft_new_setup`](../../docs/core_catalog/bindings/math.lm2#L40721)

  prepare for performing transforms of size N -- the returned PFFFT_Setup structure is read-only so it can safely be shared by multiple concurrent threads.

  **Call shape [`pffft_new_setup`](../../docs/core_catalog/bindings/math.lm2#L40721):**

  ```lm2
  math\transform\pffft\pffft_new_setup(input_N input_transform)
  ```

  **Implementation in header:** [pffft_priv_impl.h:2147 (FUNC_NEW_SETUP)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2147)

  Source: [pffft.h:129](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L129) · [pffft.h:134](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_c3302ee56493b5a8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_new_setup](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L134)

- [`math\transform\pffft_next_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40644)

  simple helper to determine next power of 2 - without inexact/rounding floating point operations

  **Call shape [`pffft_next_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40644):**

  ```lm2
  math\transform\pffft\pffft_next_power_of_two(input_N)
  ```

  **C implementation:** [pffft_common.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-49)

  Source: [pffft.h:294](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L294) · [pffft.h:297](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L297)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_59749e9a3e6b7a49).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_next_power_of_two](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L297)

- [`math\transform\pffft_simd_arch`](../../docs/core_catalog/bindings/math.lm2#L41093)

  return string identifier of used architecture (SSE/NEON/Altivec/..)

  **Call shape [`pffft_simd_arch`](../../docs/core_catalog/bindings/math.lm2#L41093):**

  ```lm2
  math\transform\pffft\pffft_simd_arch()
  ```

  **Implementation in header:** [pffft_priv_impl.h:116 (FUNC_SIMD_ARCH)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-116)

  Source: [pffft.h:285](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L285) · [pffft.h:286](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L286)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_ac88ada43f30995a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_simd_arch](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L286)

- [`math\transform\pffft_simd_size`](../../docs/core_catalog/bindings/math.lm2#L41102)

  return 4 or 1 wether support SSE/NEON/Altivec instructions was enabled when building pffft.c

  **Call shape [`pffft_simd_size`](../../docs/core_catalog/bindings/math.lm2#L41102):**

  ```lm2
  math\transform\pffft\pffft_simd_size()
  ```

  **Implementation in header:** [pffft_priv_impl.h:76 (FUNC_SIMD_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-76)

  Source: [pffft.h:282](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L282) · [pffft.h:283](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_e894367463387d6e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_simd_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L283)

- [`math\transform\pffft_transform`](../../docs/core_catalog/bindings/math.lm2#L41072)

  Perform a Fourier transform , The z-domain data is stored in the most efficient order for transforming it back, or using it for convolution. If you need to have its content sorted in the "usual" way, that is as an array of interleaved complex numbers, either use pffft_transform_ordered , or call pffft_zreorder after the forward fft, and before the backward fft.

  **Call shape [`pffft_transform`](../../docs/core_catalog/bindings/math.lm2#L41072):**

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

  **Implementation in header:** [pffft_priv_impl.h:3026 (FUNC_TRANSFORM_UNORDRD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-3026)

  Source: [pffft.h:136](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L136) · [pffft.h:169](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_33ae0ce19380a7d3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_transform](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L169)

- [`math\transform\pffft_transform_ordered`](../../docs/core_catalog/bindings/math.lm2#L41083)

  Similar to pffft_transform, but makes sure that the output is ordered as expected (interleaved complex numbers). This is similar to calling pffft_transform and then pffft_zreorder.

  **Call shape [`pffft_transform_ordered`](../../docs/core_catalog/bindings/math.lm2#L41083):**

  ```lm2
  math\transform\pffft\pffft_transform_ordered(input_setup input_input input_output input_work input_direction)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  input and output may alias.

  </details>

  **Implementation in header:** [pffft_priv_impl.h:3030 (FUNC_TRANSFORM_ORDERED)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-3030)

  Source: [pffft.h:171](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L171) · [pffft.h:178](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L178)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_b49ad375cea68ddd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_transform_ordered](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L178)

  <a id="scenario-more_science_real_fft_roundtrip"></a>
  **A constant signal and inverse FFT**

  Transform 32 real samples, all equal to 1. In PFFFT’s ordered spectrum, the first element stores DC and the second stores the Nyquist component.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/numeric_extra_pffft.lm2"

  RealFftRoundtrip:
      return: int
      run:
          @math\transform\pffft\PFFFT_Setup: plan math\transform\pffft_new_setup(32 PffftNative\realTransform())
          @float: input math\transform\pffft_aligned_malloc(32 * sizeof(float))
          @float: spectrum math\transform\pffft_aligned_malloc(32 * sizeof(float))
          @float: output math\transform\pffft_aligned_malloc(32 * sizeof(float))
          Standard\assert(plan != 0 && input != 0 && spectrum != 0 && output != 0)
          int: i 0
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

- [`math\transform\pffft_zconvert_zp`](../../docs/core_catalog/bindings/math.lm2#L41034)

  Convert an unordered PFFFT_REAL forward-transform result (as produced by pffft_transform(.., PFFFT_FORWARD)) into "zero-phase" form: imaginary vector lanes are zeroed, real lanes are multiplied by 'scaling' and normalized by 1/N. Useful for linear-phase FIR filters whose impulse response is centered at t = 0 with the left-hand taps wrapped around to the end of the transform block: their spectrum has no imaginary components. 'in' may alias 'out'.

  **Call shape [`pffft_zconvert_zp`](../../docs/core_catalog/bindings/math.lm2#L41034):**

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

  **Implementation in header:** [pffft_priv_impl.h:2774 (FUNC_ZCONVERT_ZP)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2774)

  Source: [pffft.h:236](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L236) · [pffft.h:261](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_7a606ef8e29c59c0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_zconvert_zp](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L261)

- [`math\transform\pffft_zconvolve`](../../docs/core_catalog/bindings/math.lm2#L40943)

  Perform a multiplication of the frequency components of dft_a and dft_b and put result in dft_ab, without accumulation and without scaling. The arrays should have been obtained with pffft_transform(.., PFFFT_FORWARD) and should *not* have been reordered with pffft_zreorder (otherwise just perform the operation yourself as the dft coefs are stored as interleaved complex numbers).

  **Call shape [`pffft_zconvolve`](../../docs/core_catalog/bindings/math.lm2#L40943):**

  ```lm2
  math\transform\pffft\pffft_zconvolve(input_setup input_dft_a input_dft_b input_dft_ab)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  the operation performed is: dft_ab = dft_a * dft_b

  The dft_a, dft_b and dft_ab pointers may alias.

  </details>

  **Implementation in header:** [pffft_priv_impl.h:2723 (FUNC_ZCONVOLVE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2723)

  Source: [pffft.h:222](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L222) · [pffft.h:234](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_db5b7a515f1cb600).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_zconvolve](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L234)

- [`math\transform\pffft_zconvolve_accumulate`](../../docs/core_catalog/bindings/math.lm2#L40983)

  Perform a multiplication of the frequency components of dft_a and dft_b and accumulate them into dft_ab. The arrays should have been obtained with pffft_transform(.., PFFFT_FORWARD) and should not* have been reordered with pffft_zreorder (otherwise just perform the operation yourself as the dft coefs are stored as interleaved complex numbers).

  **Call shape [`pffft_zconvolve_accumulate`](../../docs/core_catalog/bindings/math.lm2#L40983):**

  ```lm2
  math\transform\pffft\pffft_zconvolve_accumulate(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  the operation performed is: dft_ab += (dft_a * fdt_b)*scaling

  The dft_a, dft_b and dft_ab pointers may alias.

  </details>

  **Implementation in header:** [pffft_priv_impl.h:2619 (FUNC_ZCONVOLVE_ACCUMULATE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2619)

  Source: [pffft.h:194](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L194) · [pffft.h:206](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L206)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_b4aee48f806e89dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_zconvolve_accumulate](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L206)

- [`math\transform\pffft_zconvolve_no_accu`](../../docs/core_catalog/bindings/math.lm2#L41014)

  deprecated synonym for pffft_zconvolve_scale()

  **Call shape [`pffft_zconvolve_no_accu`](../../docs/core_catalog/bindings/math.lm2#L41014):**

  ```lm2
  math\transform\pffft\pffft_zconvolve_no_accu(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated synonym for pffft_zconvolve_scale() -- kept for ABI compatibility

  </details>

  **C implementation:** [pffft.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft.c&lang=en#line-140)

  Source: [pffft.c:139](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/src/pffft.c#L139) · [pffft.h:277](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_0e75a16e23f8f315).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_zconvolve_no_accu](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L280)

- [`math\transform\pffft_zconvolve_scale`](../../docs/core_catalog/bindings/math.lm2#L40996)

  Perform a multiplication of the frequency components of dft_a and dft_b and put result in dft_ab. The arrays should have been obtained with pffft_transform(.., PFFFT_FORWARD) and should not* have been reordered with pffft_zreorder (otherwise just perform the operation yourself as the dft coefs are stored as interleaved complex numbers).

  **Call shape [`pffft_zconvolve_scale`](../../docs/core_catalog/bindings/math.lm2#L40996):**

  ```lm2
  math\transform\pffft\pffft_zconvolve_scale(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  the operation performed is: dft_ab = (dft_a * fdt_b)*scaling

  The dft_a, dft_b and dft_ab pointers may alias.

  </details>

  **Implementation in header:** [pffft_priv_impl.h:2671 (FUNC_ZCONVOLVE_SCALE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2671)

  Source: [pffft.h:208](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L208) · [pffft.h:220](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L220)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_9a3fe418ccbf59b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_zconvolve_scale](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L220)

- [`math\transform\pffft_zconvolve_zp`](../../docs/core_catalog/bindings/math.lm2#L40962)

  Frequency-domain multiply of an unordered PFFFT_REAL forward spectrum dft_x with a zero-phase filter spectrum dft_hzp produced by pffft_zconvert_zp(): dft_ab = dft_x * dft_hzp. No accumulation. With a filter converted using scaling == 1, the pipeline transform(x, FORWARD) -> zconvolve_zp() -> transform(.., BACKWARD) yields the circular convolution at unit gain. All pointers may alias.

  **Call shape [`pffft_zconvolve_zp`](../../docs/core_catalog/bindings/math.lm2#L40962):**

  ```lm2
  math\transform\pffft\pffft_zconvolve_zp(input_setup input_dft_x input_dft_hzp input_dft_ab)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns 0 on success, nonzero if setup was not created for
  PFFFT_REAL.

  </details>

  **Implementation in header:** [pffft_priv_impl.h:2812 (FUNC_ZCONVOLVE_ZP)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2812)

  Source: [pffft.h:263](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L263) · [pffft.h:275](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L275)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_dad96c7b27d27536).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_zconvolve_zp](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L275)

- [`math\transform\pffft_zreorder`](../../docs/core_catalog/bindings/math.lm2#L41051)

  call pffft_zreorder(.., PFFFT_FORWARD) after pffft_transform(..., PFFFT_FORWARD) if you want to have the frequency components in the correct "canonical" order, as interleaved complex numbers.

  **Call shape [`pffft_zreorder`](../../docs/core_catalog/bindings/math.lm2#L41051):**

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

  **Implementation in header:** [pffft_priv_impl.h:2243 (FUNC_ZREORDER)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2243)

  Source: [pffft.h:180](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L180) · [pffft.h:192](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_83cd2482efaad04e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffft_zreorder](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft.h#L192)

- [`math\transform\pffftd_aligned_free`](../../docs/core_catalog/bindings/math.lm2#L41158)

  **Call shape [`pffftd_aligned_free`](../../docs/core_catalog/bindings/math.lm2#L41158):**

  ```lm2
  math\transform\pffft\pffftd_aligned_free(input_arg1)
  ```

  **C implementation:** [pffft_common.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-53)

  Source: [pffft_double.h:314](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L314) · [pffft_common.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pffft/src/pffft_common.c#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_00bd0b300b25ffa7).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_aligned_free](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L314)

- [`math\transform\pffftd_aligned_malloc`](../../docs/core_catalog/bindings/math.lm2#L41210)

  the double buffers must have the correct alignment (32-byte boundary on intel and powerpc). This function may be used to obtain such correctly aligned buffers.

  **Call shape [`pffftd_aligned_malloc`](../../docs/core_catalog/bindings/math.lm2#L41210):**

  ```lm2
  math\transform\pffft\pffftd_aligned_malloc(input_nb_bytes)
  ```

  **C implementation:** [pffft_common.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-52)

  Source: [pffft_double.h:307](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L307) · [pffft_double.h:312](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L312)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_ba4a1fea26e1dd13).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_aligned_malloc](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L312)

- [`math\transform\pffftd_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L41176)

  **Call shape [`pffftd_destroy_setup`](../../docs/core_catalog/bindings/math.lm2#L41176):**

  ```lm2
  math\transform\pffft\pffftd_destroy_setup(input_arg1)
  ```

  **Implementation in header:** [pffft_priv_impl.h:2200 (FUNC_DESTROY)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2200)

  Source: [pffft_double.h:140](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_111168c5ab8ee2d3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_destroy_setup](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L140)

- [`math\transform\pffftd_is_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40650)

  simple helper to determine if power of 2 - returns bool

  **Call shape [`pffftd_is_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40650):**

  ```lm2
  math\transform\pffft\pffftd_is_power_of_two(input_N)
  ```

  **C implementation:** [pffft_common.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-55)

  Source: [pffft_double.h:303](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L303) · [pffft_double.h:304](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L304)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_a99734d03a6e4910).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_is_power_of_two](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L304)

- [`math\transform\pffftd_is_valid_size`](../../docs/core_catalog/bindings/math.lm2#L40695)

  simple helper to determine size N is valid - factorizable to pffft_min_fft_size() with factors 2, 3, 5

  **Call shape [`pffftd_is_valid_size`](../../docs/core_catalog/bindings/math.lm2#L40695):**

  ```lm2
  math\transform\pffft\pffftd_is_valid_size(input_N input_cplx)
  ```

  **Implementation in header:** [pffft_priv_impl.h:91 (FUNC_IS_VALID_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-91)

  Source: [pffft_double.h:283](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L283) · [pffft_double.h:286](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L286)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_4829caf128e34c20).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_is_valid_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L286)

- [`math\transform\pffftd_min_fft_size`](../../docs/core_catalog/bindings/math.lm2#L41139)

  simple helper to get minimum possible fft size

  **Call shape [`pffftd_min_fft_size`](../../docs/core_catalog/bindings/math.lm2#L41139):**

  ```lm2
  math\transform\pffft\pffftd_min_fft_size(input_transform)
  ```

  **Implementation in header:** [pffft_priv_impl.h:78 (FUNC_MIN_FFT_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-78)

  Source: [pffft_double.h:280](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L280) · [pffft_double.h:281](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_cf0de83186bac8aa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_min_fft_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L281)

- [`math\transform\pffftd_nearest_transform_size`](../../docs/core_catalog/bindings/math.lm2#L40746)

  determine nearest valid transform size (by brute-force testing) - factorizable to pffft_min_fft_size() with factors 2, 3, 5.

  **Call shape [`pffftd_nearest_transform_size`](../../docs/core_catalog/bindings/math.lm2#L40746):**

  ```lm2
  math\transform\pffft\pffftd_nearest_transform_size(input_N input_cplx input_higher)
  ```

  **Implementation in header:** [pffft_priv_impl.h:100 (FUNC_NEAREST_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-100)

  Source: [pffft_double.h:288](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L288) · [pffft_double.h:292](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L292)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_584b5da861efd983).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_nearest_transform_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L292)

- [`math\transform\pffftd_new_setup`](../../docs/core_catalog/bindings/math.lm2#L40708)

  prepare for performing transforms of size N -- the returned PFFFTD_Setup structure is read-only so it can safely be shared by multiple concurrent threads.

  **Call shape [`pffftd_new_setup`](../../docs/core_catalog/bindings/math.lm2#L40708):**

  ```lm2
  math\transform\pffft\pffftd_new_setup(input_N input_transform)
  ```

  **Implementation in header:** [pffft_priv_impl.h:2147 (FUNC_NEW_SETUP)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2147)

  Source: [pffft_double.h:134](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L134) · [pffft_double.h:139](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_ea58aafe997c0eef).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_new_setup](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L139)

- [`math\transform\pffftd_next_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40656)

  simple helper to determine next power of 2 - without inexact/rounding floating point operations

  **Call shape [`pffftd_next_power_of_two`](../../docs/core_catalog/bindings/math.lm2#L40656):**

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
          int: samples 1000
          return: math\transform\pffft\pffftd_next_power_of_two(samples)
  ```

  The result is 1,024. Padding the block takes 24 zeros.

  **C implementation:** [pffft_common.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_common.c&lang=en#line-54)

  Source: [pffft_double.h:297](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L297) · [pffft_double.h:300](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L300)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_7485ae620a95019d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_next_power_of_two](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L300)

- [`math\transform\pffftd_simd_arch`](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_781b5fb639d7cc5f)

  return string identifier of used architecture (AVX/..)

  **Call form `pffftd_simd_arch`:** C99 f() does not establish the argument contract

  **Implementation in header:** [pffft_priv_impl.h:116 (FUNC_SIMD_ARCH)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-116)

  Source: [pffft_double.h:277](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L277) · [pffft_double.h:278](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_781b5fb639d7cc5f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_simd_arch](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L278)

- [`math\transform\pffftd_simd_size`](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_08308df63450de47)

  return 4 or 1 wether support AVX instructions was enabled when building pffft-double.c

  **Call form `pffftd_simd_size`:** C99 f() does not establish the argument contract

  **Implementation in header:** [pffft_priv_impl.h:76 (FUNC_SIMD_SIZE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-76)

  Source: [pffft_double.h:274](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L274) · [pffft_double.h:275](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L275)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_08308df63450de47).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_simd_size](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L275)

- [`math\transform\pffftd_transform`](../../docs/core_catalog/bindings/math.lm2#L40913)

  Perform a Fourier transform , The z-domain data is stored in the most efficient order for transforming it back, or using it for convolution. If you need to have its content sorted in the "usual" way, that is as an array of interleaved complex numbers, either use pffft_transform_ordered , or call pffft_zreorder after the forward fft, and before the backward fft.

  **Call shape [`pffftd_transform`](../../docs/core_catalog/bindings/math.lm2#L40913):**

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

  **Implementation in header:** [pffft_priv_impl.h:3026 (FUNC_TRANSFORM_UNORDRD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-3026)

  Source: [pffft_double.h:141](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L141) · [pffft_double.h:161](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_5362253430a56a22).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_transform](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L161)

- [`math\transform\pffftd_transform_ordered`](../../docs/core_catalog/bindings/math.lm2#L40924)

  Similar to pffft_transform, but makes sure that the output is ordered as expected (interleaved complex numbers). This is similar to calling pffft_transform and then pffft_zreorder.

  **Call shape [`pffftd_transform_ordered`](../../docs/core_catalog/bindings/math.lm2#L40924):**

  ```lm2
  math\transform\pffft\pffftd_transform_ordered(input_setup input_input input_output input_work input_direction)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  input and output may alias.

  </details>

  **Implementation in header:** [pffft_priv_impl.h:3030 (FUNC_TRANSFORM_ORDERED)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-3030)

  Source: [pffft_double.h:163](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L163) · [pffft_double.h:170](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_a8d6ae5f8030bab3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_transform_ordered](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L170)

- [`math\transform\pffftd_zconvert_zp`](../../docs/core_catalog/bindings/math.lm2#L40875)

  Convert an unordered PFFFT_REAL forward-transform result (as produced by pffftd_transform(.., PFFFT_FORWARD)) into "zero-phase" form: imaginary vector lanes are zeroed, real lanes are multiplied by 'scaling' and normalized by 1/N. Useful for linear-phase FIR filters whose impulse response is centered at t = 0 with the left-hand taps wrapped around to the end of the transform block: their spectrum has no imaginary components. 'in' may alias 'out'.

  **Call shape [`pffftd_zconvert_zp`](../../docs/core_catalog/bindings/math.lm2#L40875):**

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

  **Implementation in header:** [pffft_priv_impl.h:2774 (FUNC_ZCONVERT_ZP)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2774)

  Source: [pffft_double.h:228](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L228) · [pffft_double.h:253](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L253)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_cfd896b40ad5fd76).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_zconvert_zp](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L253)

- [`math\transform\pffftd_zconvolve`](../../docs/core_catalog/bindings/math.lm2#L40784)

  Perform a multiplication of the frequency components of dft_a and dft_b and put result in dft_ab, without accumulation and without scaling. The arrays should have been obtained with pffft_transform(.., PFFFT_FORWARD) and should *not* have been reordered with pffft_zreorder (otherwise just perform the operation yourself as the dft coefs are stored as interleaved complex numbers).

  **Call shape [`pffftd_zconvolve`](../../docs/core_catalog/bindings/math.lm2#L40784):**

  ```lm2
  math\transform\pffft\pffftd_zconvolve(input_setup input_dft_a input_dft_b input_dft_ab)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  the operation performed is: dft_ab = dft_a * dft_b

  The dft_a, dft_b and dft_ab pointers may alias.

  </details>

  **Implementation in header:** [pffft_priv_impl.h:2723 (FUNC_ZCONVOLVE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2723)

  Source: [pffft_double.h:214](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L214) · [pffft_double.h:226](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L226)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_5da5784b4b91239c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_zconvolve](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L226)

- [`math\transform\pffftd_zconvolve_accumulate`](../../docs/core_catalog/bindings/math.lm2#L40824)

  Perform a multiplication of the frequency components of dft_a and dft_b and accumulate them into dft_ab. The arrays should have been obtained with pffft_transform(.., PFFFT_FORWARD) and should not* have been reordered with pffft_zreorder (otherwise just perform the operation yourself as the dft coefs are stored as interleaved complex numbers).

  **Call shape [`pffftd_zconvolve_accumulate`](../../docs/core_catalog/bindings/math.lm2#L40824):**

  ```lm2
  math\transform\pffft\pffftd_zconvolve_accumulate(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  the operation performed is: dft_ab += (dft_a * fdt_b)*scaling

  The dft_a, dft_b and dft_ab pointers may alias.

  </details>

  **Implementation in header:** [pffft_priv_impl.h:2619 (FUNC_ZCONVOLVE_ACCUMULATE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2619)

  Source: [pffft_double.h:186](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L186) · [pffft_double.h:198](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_d6952572548f3dd4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_zconvolve_accumulate](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L198)

- [`math\transform\pffftd_zconvolve_no_accu`](../../docs/core_catalog/bindings/math.lm2#L40855)

  deprecated synonym for pffftd_zconvolve_scale()

  **Call shape [`pffftd_zconvolve_no_accu`](../../docs/core_catalog/bindings/math.lm2#L40855):**

  ```lm2
  math\transform\pffft\pffftd_zconvolve_no_accu(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated synonym for pffftd_zconvolve_scale() -- kept for ABI compatibility

  </details>

  **C implementation:** [pffft_double.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_double.c&lang=en#line-151)

  Source: [pffft_double.c:150](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/src/pffft_double.c#L150) · [pffft_double.h:269](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L269)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_cf0edb3ec8e6e267).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_zconvolve_no_accu](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L272)

- [`math\transform\pffftd_zconvolve_scale`](../../docs/core_catalog/bindings/math.lm2#L40837)

  Perform a multiplication of the frequency components of dft_a and dft_b and put result in dft_ab. The arrays should have been obtained with pffft_transform(.., PFFFT_FORWARD) and should not* have been reordered with pffft_zreorder (otherwise just perform the operation yourself as the dft coefs are stored as interleaved complex numbers).

  **Call shape [`pffftd_zconvolve_scale`](../../docs/core_catalog/bindings/math.lm2#L40837):**

  ```lm2
  math\transform\pffft\pffftd_zconvolve_scale(input_setup input_dft_a input_dft_b input_dft_ab input_scaling)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  the operation performed is: dft_ab = (dft_a * fdt_b)*scaling

  The dft_a, dft_b and dft_ab pointers may alias.

  </details>

  **Implementation in header:** [pffft_priv_impl.h:2671 (FUNC_ZCONVOLVE_SCALE)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2671)

  Source: [pffft_double.h:200](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L200) · [pffft_double.h:212](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L212)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_abc7542406b96db3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_zconvolve_scale](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L212)

- [`math\transform\pffftd_zconvolve_zp`](../../docs/core_catalog/bindings/math.lm2#L40803)

  Frequency-domain multiply of an unordered PFFFT_REAL forward spectrum dft_x with a zero-phase filter spectrum dft_hzp produced by pffftd_zconvert_zp(): dft_ab = dft_x * dft_hzp. No accumulation. With a filter converted using scaling == 1, the pipeline pffftd_transform(x, FORWARD) -> zconvolve_zp() -> pffftd_transform(.., BACKWARD) yields the circular convolution at unit gain. All pointers may alias.

  **Call shape [`pffftd_zconvolve_zp`](../../docs/core_catalog/bindings/math.lm2#L40803):**

  ```lm2
  math\transform\pffft\pffftd_zconvolve_zp(input_setup input_dft_x input_dft_hzp input_dft_ab)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns 0 on success, nonzero if setup was not created for
  PFFFT_REAL.

  </details>

  **Implementation in header:** [pffft_priv_impl.h:2812 (FUNC_ZCONVOLVE_ZP)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2812)

  Source: [pffft_double.h:255](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L255) · [pffft_double.h:267](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_a1632329012c18dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_zconvolve_zp](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L267)

- [`math\transform\pffftd_zreorder`](../../docs/core_catalog/bindings/math.lm2#L40892)

  call pffft_zreorder(.., PFFFT_FORWARD) after pffft_transform(..., PFFFT_FORWARD) if you want to have the frequency components in the correct "canonical" order, as interleaved complex numbers.

  **Call shape [`pffftd_zreorder`](../../docs/core_catalog/bindings/math.lm2#L40892):**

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

  **Implementation in header:** [pffft_priv_impl.h:2243 (FUNC_ZREORDER)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpffft%2Fsrc%2Fpffft_priv_impl.h&lang=en#line-2243)

  Source: [pffft_double.h:172](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L172) · [pffft_double.h:184](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L184)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pffft.md#method-capi_6d8f51fef65e0cd6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: pffft: pffftd_zreorder](https://github.com/marton78/pffft/blob/bffd965c3b07acff8c222ce17f573a2343fd4aad/include/pffft/pffft_double.h#L184)

<a id="example-capi_4488a19c73e22051"></a>
### LMX example · `kiss_fft_next_fast_size`

The signal contains 17 samples. Ask KissFFT for the next length whose prime factors are drawn from 2, 3 and 5.

```lm2
PaddingForTransform:
    return: int
    run:
        int: samples 17
        int: length math\transform\kissfft\kiss_fft_next_fast_size(samples)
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
        int: samples 17
        int: length math\transform\pffft\pffft_next_power_of_two(samples)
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

- [`math\transform\cwt`](../../docs/core_catalog/bindings/math.lm2#L41444)

  **Call shape [`cwt`](../../docs/core_catalog/bindings/math.lm2#L41444):**

  ```lm2
  math\transform\wavelib\cwt(input_wt input_inp)
  ```

  **C implementation:** [wavelib.c:1569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1569)

  Source: [wavelib.h:265](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_d675fb6f8a0a8996).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: cwt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L265)

- [`math\transform\cwt_free`](../../docs/core_catalog/bindings/math.lm2#L41332)

  **Call shape [`cwt_free`](../../docs/core_catalog/bindings/math.lm2#L41332):**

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

  Source: [wavelib.h:307](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L307)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_bc0457d07f3f13ac).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: cwt_free](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L307)

- [`math\transform\cwt_init`](../../docs/core_catalog/bindings/math.lm2#L41433)

  **Call shape [`cwt_init`](../../docs/core_catalog/bindings/math.lm2#L41433):**

  ```lm2
  math\transform\wavelib\cwt_init(input_wave input_param input_siglength input_dt input_J)
  ```

  **C implementation:** [wavelib.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-274)

  Source: [wavelib.h:169](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_de5b76bbc2a5a5df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: cwt_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L169)

- [`math\transform\cwt_summary`](../../docs/core_catalog/bindings/math.lm2#L41340)

  **Call shape [`cwt_summary`](../../docs/core_catalog/bindings/math.lm2#L41340):**

  ```lm2
  math\transform\wavelib\cwt_summary(input_wt)
  ```

  **C implementation:** [wavelib.c:4199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4199)

  Source: [wavelib.h:295](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L295)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_a89e9ec527fed634).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: cwt_summary](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L295)

- [`math\transform\dwt`](../../docs/core_catalog/bindings/math.lm2#L41768)

  **Call shape [`dwt`](../../docs/core_catalog/bindings/math.lm2#L41768):**

  ```lm2
  math\transform\wavelib\dwt(input_wt input_inp)
  ```

  **C implementation:** [wavelib.c:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-728)

  Source: [wavelib.h:215](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_895eada2929b4390).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: dwt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L215)

  <a id="scenario-more_science_haar_reconstruction"></a>
  **Haar decomposition and reconstruction**

  Decompose eight samples [1,…,8] for one level with the Haar wavelet. Its coefficients separate local averages from changes between neighboring samples.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  HaarReconstruction:
      return: int
      run:
          [8]double: input [1, 2, 3, 4, 5, 6, 7, 8]
          [8]double: output
          math\transform\wavelib\wave_object: wave math\transform\wave_init("haar")
          Standard\assert(wave != 0)
          math\transform\wavelib\wt_object: transform math\transform\wt_init(wave "dwt" 8 1)
          Standard\assert(transform != 0)
          math\transform\dwt(transform @input[0])
          math\transform\idwt(transform @output[0])
          int: i 0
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

- [`math\transform\dwt2`](../../docs/core_catalog/bindings/math.lm2#L41672)

  **Call shape [`dwt2`](../../docs/core_catalog/bindings/math.lm2#L41672):**

  ```lm2
  math\transform\wavelib\dwt2(input_wt input_inp)
  ```

  **C implementation:** [wavelib.c:3362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3362)

  Source: [wavelib.h:271](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L271)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_91055192f2ec3460).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: dwt2](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L271)

- [`math\transform\getCWTScaleLength`](../../docs/core_catalog/bindings/math.lm2#L41380)

  **LMX example:**

  ```lm2
  math\transform\wavelib\getCWTScaleLength(8)
  ```

  Expected result — `4`.

  **Call shape [`getCWTScaleLength`](../../docs/core_catalog/bindings/math.lm2#L41380):**

  ```lm2
  math\transform\wavelib\getCWTScaleLength(input_N)
  ```

  **C implementation:** [wavelib.c:1506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1506)

  Source: [wavelib.h:269](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L269)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_083f8084ae837c48).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: getCWTScaleLength](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L269)

- [`math\transform\getDWTRecCoeff`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_0c1d0e18a62c03e8)

  **Call form `getDWTRecCoeff`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:49](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_0c1d0e18a62c03e8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\icwt`](../../docs/core_catalog/bindings/math.lm2#L41500)

  **Call shape [`icwt`](../../docs/core_catalog/bindings/math.lm2#L41500):**

  ```lm2
  math\transform\wavelib\icwt(input_wt input_cwtop)
  ```

  **C implementation:** [wavelib.c:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1601)

  Source: [wavelib.h:267](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_d6cd8b2ded2a6820).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: icwt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L267)

- [`math\transform\idwt`](../../docs/core_catalog/bindings/math.lm2#L41791)

  **Call shape [`idwt`](../../docs/core_catalog/bindings/math.lm2#L41791):**

  ```lm2
  math\transform\wavelib\idwt(input_wt input_dwtop)
  ```

  **C implementation:** [wavelib.c:1677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1677)

  Source: [wavelib.h:217](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_5279029d14eeb6b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: idwt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L217)

- [`math\transform\idwt2`](../../docs/core_catalog/bindings/math.lm2#L41717)

  **Call shape [`idwt2`](../../docs/core_catalog/bindings/math.lm2#L41717):**

  ```lm2
  math\transform\wavelib\idwt2(input_wt input_wavecoeff input_oup)
  ```

  **C implementation:** [wavelib.c:3509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3509)

  Source: [wavelib.h:273](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L273)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_f4b9fc531a026ab8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: idwt2](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L273)

- [`math\transform\imodwt`](../../docs/core_catalog/bindings/math.lm2#L41797)

  **Call shape [`imodwt`](../../docs/core_catalog/bindings/math.lm2#L41797):**

  ```lm2
  math\transform\wavelib\imodwt(input_wt input_dwtop)
  ```

  **C implementation:** [wavelib.c:3250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3250)

  Source: [wavelib.h:235](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_a8e56604ba74221f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: imodwt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L235)

- [`math\transform\imodwt2`](../../docs/core_catalog/bindings/math.lm2#L41724)

  **Call shape [`imodwt2`](../../docs/core_catalog/bindings/math.lm2#L41724):**

  ```lm2
  math\transform\wavelib\imodwt2(input_wt input_wavecoeff input_oup)
  ```

  **C implementation:** [wavelib.c:3940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3940)

  Source: [wavelib.h:281](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_eb8b5adcab67359f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: imodwt2](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L281)

- [`math\transform\modwt`](../../docs/core_catalog/bindings/math.lm2#L41774)

  **Call shape [`modwt`](../../docs/core_catalog/bindings/math.lm2#L41774):**

  ```lm2
  math\transform\wavelib\modwt(input_wt input_inp)
  ```

  **C implementation:** [wavelib.c:2852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-2852)

  Source: [wavelib.h:233](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4cbfdb077a9212a6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: modwt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L233)

- [`math\transform\modwt2`](../../docs/core_catalog/bindings/math.lm2#L41678)

  **Call shape [`modwt2`](../../docs/core_catalog/bindings/math.lm2#L41678):**

  ```lm2
  math\transform\wavelib\modwt2(input_wt input_inp)
  ```

  **C implementation:** [wavelib.c:3852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3852)

  Source: [wavelib.h:279](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L279)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_93500a763908665b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: modwt2](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L279)

- [`math\transform\modwtshrink`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_b0e045fa22c4dbad)

  **Call form `modwtshrink`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:35](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_b0e045fa22c4dbad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\setCWTPadding`](../../docs/core_catalog/bindings/math.lm2#L41489)

  **Call shape [`setCWTPadding`](../../docs/core_catalog/bindings/math.lm2#L41489):**

  ```lm2
  math\transform\wavelib\setCWTPadding(input_wt input_pad)
  ```

  **C implementation:** [wavelib.c:1560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1560)

  Source: [wavelib.h:263](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L263)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_6480121d76a261bc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: setCWTPadding](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L263)

- [`math\transform\setCWTScaleVector`](../../docs/core_catalog/bindings/math.lm2#L41461)

  **Call shape [`setCWTScaleVector`](../../docs/core_catalog/bindings/math.lm2#L41461):**

  ```lm2
  math\transform\wavelib\setCWTScaleVector(input_wt input_scale input_J input_s0 input_dj)
  ```

  **C implementation:** [wavelib.c:1544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1544)

  Source: [wavelib.h:261](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_2b8053aa691877ca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: setCWTScaleVector](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L261)

- [`math\transform\setCWTScales`](../../docs/core_catalog/bindings/math.lm2#L41478)

  **Call shape [`setCWTScales`](../../docs/core_catalog/bindings/math.lm2#L41478):**

  ```lm2
  math\transform\wavelib\setCWTScales(input_wt input_s0 input_dj input_type input_power)
  ```

  **C implementation:** [wavelib.c:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1518)

  Source: [wavelib.h:259](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L259)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4fc875d5f0ca72b6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: setCWTScales](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L259)

- [`math\transform\setDWT2Extension`](../../docs/core_catalog/bindings/math.lm2#L41660)

  **Call shape [`setDWT2Extension`](../../docs/core_catalog/bindings/math.lm2#L41660):**

  ```lm2
  math\transform\wavelib\setDWT2Extension(input_wt input_extension)
  ```

  **C implementation:** [wavelib.c:3303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3303)

  Source: [wavelib.h:245](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L245)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_a96fe56d3993c3d2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: setDWT2Extension](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L245)

- [`math\transform\setDWTExtension`](../../docs/core_catalog/bindings/math.lm2#L41757)

  **Call shape [`setDWTExtension`](../../docs/core_catalog/bindings/math.lm2#L41757):**

  ```lm2
  math\transform\wavelib\setDWTExtension(input_wt input_extension)
  ```

  **C implementation:** [wavelib.c:3264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3264)

  Source: [wavelib.h:239](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L239)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_b82e62778c552dbe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: setDWTExtension](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L239)

<a id="example-capi_083f8084ae837c48"></a>
### LMX example · `getCWTScaleLength`

Estimate the grid size for a continuous wavelet transform of eight samples. Each scale describes the signal at one level of detail.

```lm2
ScalePositions:
    return: int
    run:
        int: samples 8
        int: scales math\transform\wavelib\getCWTScaleLength(samples)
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

- [`math\transform\conv_init`](../../docs/core_catalog/bindings/math.lm2#L41391)

  **Call shape [`conv_init`](../../docs/core_catalog/bindings/math.lm2#L41391):**

  ```lm2
  math\transform\wavelib\conv_init(input_N input_L)
  ```

  **C implementation:** [conv.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fconv.c&lang=en#line-55)

  Source: [wavelib.h:74](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_211e472aa0d2e50a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: conv_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L74)

- [`math\transform\denoise`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_d610d69a996555e0)

  **Call form `denoise`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:37](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_d610d69a996555e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\denoise_free`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_9642732f986c3705)

  **Call form `denoise_free`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:47](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_9642732f986c3705).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\denoise_init`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_db1209f59b05c66c)

  **Call form `denoise_init`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:15](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L15)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_db1209f59b05c66c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\dispWT2Coeffs`](../../docs/core_catalog/bindings/math.lm2#L41513)

  **Call shape [`dispWT2Coeffs`](../../docs/core_catalog/bindings/math.lm2#L41513):**

  ```lm2
  math\transform\wavelib\dispWT2Coeffs(input_A input_row input_col)
  ```

  **C implementation:** [wavelib.c:4047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4047)

  Source: [wavelib.h:285](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_f6555ebbfb3adab5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: dispWT2Coeffs](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L285)

- [`math\transform\dwpt`](../../docs/core_catalog/bindings/math.lm2#L41609)

  **Call shape [`dwpt`](../../docs/core_catalog/bindings/math.lm2#L41609):**

  ```lm2
  math\transform\wavelib\dwpt(input_wt input_inp)
  ```

  **C implementation:** [wavelib.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1150)

  Source: [wavelib.h:223](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_43f032a6b968a7fa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: dwpt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L223)

- [`math\transform\getDWPTCoeffs`](../../docs/core_catalog/bindings/math.lm2#L41638)

  **Call shape [`getDWPTCoeffs`](../../docs/core_catalog/bindings/math.lm2#L41638):**

  ```lm2
  math\transform\wavelib\getDWPTCoeffs(input_wt input_X input_Y input_coeffs input_N)
  ```

  **C implementation:** [wavelib.c:1455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1455)

  Source: [wavelib.h:257](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L257)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_e570752fc1ab069e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: getDWPTCoeffs](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L257)

- [`math\transform\getDWPTNodelength`](../../docs/core_catalog/bindings/math.lm2#L41621)

  **Call shape [`getDWPTNodelength`](../../docs/core_catalog/bindings/math.lm2#L41621):**

  ```lm2
  math\transform\wavelib\getDWPTNodelength(input_wt input_X)
  ```

  <a id="worked-capi_4a1f3d25be4691a1"></a>
  **LMX example · `getDWPTNodelength`**

  Compare the result of `getDWPTNodelength` with a threshold of 16, including the boundary.

  ```lm2
  int: measured math\transform\wavelib\getDWPTNodelength(wt X)
  int: atLeast16 measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [wavelib.c:1400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1400)

  Source: [wavelib.h:255](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L255)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4a1f3d25be4691a1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: getDWPTNodelength](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L255)

- [`math\transform\getDWTmra`](../../docs/core_catalog/bindings/math.lm2#L41818)

  **Call shape [`getDWTmra`](../../docs/core_catalog/bindings/math.lm2#L41818):**

  ```lm2
  math\transform\wavelib\getDWTmra(input_wt input_wavecoeffs)
  ```

  **C implementation:** [wavelib.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-986)

  Source: [wavelib.h:219](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L219) · [wavelib.c:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/wavelib/src/wavelib.c#L986)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_868cb5a788edd286).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: getDWTmra](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L219)

- [`math\transform\getMODWTmra`](../../docs/core_catalog/bindings/math.lm2#L41824)

  **Call shape [`getMODWTmra`](../../docs/core_catalog/bindings/math.lm2#L41824):**

  ```lm2
  math\transform\wavelib\getMODWTmra(input_wt input_wavecoeffs)
  ```

  **C implementation:** [wavelib.c:2943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-2943)

  Source: [wavelib.h:237](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L237) · [wavelib.c:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/wavelib/src/wavelib.c#L986)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4e368fa64c89e437).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: getMODWTmra](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L237)

- [`math\transform\getSWTmra`](../../docs/core_catalog/bindings/math.lm2#L41830)

  **Call shape [`getSWTmra`](../../docs/core_catalog/bindings/math.lm2#L41830):**

  ```lm2
  math\transform\wavelib\getSWTmra(input_wt input_wavecoeffs)
  ```

  **C implementation:** [wavelib.c:2468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-2468)

  Source: [wavelib.h:231](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L231) · [wavelib.c:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/wavelib/src/wavelib.c#L986)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_b2f5e120252935c9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: getSWTmra](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L231)

- [`math\transform\getWT2Coeffs`](../../docs/core_catalog/bindings/math.lm2#L41704)

  **Call shape [`getWT2Coeffs`](../../docs/core_catalog/bindings/math.lm2#L41704):**

  ```lm2
  math\transform\wavelib\getWT2Coeffs(input_wt input_wcoeffs input_level input_type input_rows input_cols)
  ```

  **C implementation:** [wavelib.c:4001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4001)

  Source: [wavelib.h:283](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_7decb97f79f1ddb0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: getWT2Coeffs](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L283)

- [`math\transform\getWTREECoeffs`](../../docs/core_catalog/bindings/math.lm2#L41881)

  **Call shape [`getWTREECoeffs`](../../docs/core_catalog/bindings/math.lm2#L41881):**

  ```lm2
  math\transform\wavelib\getWTREECoeffs(input_wt input_X input_Y input_coeffs input_N)
  ```

  **C implementation:** [wavelib.c:1416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1416)

  Source: [wavelib.h:253](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L253)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_60ebd134b37cc450).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: getWTREECoeffs](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L253)

- [`math\transform\getWTREENodelength`](../../docs/core_catalog/bindings/math.lm2#L41864)

  **Call shape [`getWTREENodelength`](../../docs/core_catalog/bindings/math.lm2#L41864):**

  ```lm2
  math\transform\wavelib\getWTREENodelength(input_wt input_X)
  ```

  **C implementation:** [wavelib.c:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1384)

  Source: [wavelib.h:251](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L251)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_beeaeb65e382cfa3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: getWTREENodelength](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L251)

- [`math\transform\idwpt`](../../docs/core_catalog/bindings/math.lm2#L41649)

  **Call shape [`idwpt`](../../docs/core_catalog/bindings/math.lm2#L41649):**

  ```lm2
  math\transform\wavelib\idwpt(input_wt input_dwtop)
  ```

  **C implementation:** [wavelib.c:1894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1894)

  Source: [wavelib.h:225](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L225)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_9db07e5a0b125fec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: idwpt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L225)

- [`math\transform\iswt`](../../docs/core_catalog/bindings/math.lm2#L41807)

  **Call shape [`iswt`](../../docs/core_catalog/bindings/math.lm2#L41807):**

  ```lm2
  math\transform\wavelib\iswt(input_wt input_swtop)
  ```

  **C implementation:** [wavelib.c:2490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-2490)

  Source: [wavelib.h:229](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L229)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_d5e7efd9b40849da).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: iswt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L229)

- [`math\transform\iswt2`](../../docs/core_catalog/bindings/math.lm2#L41736)

  **Call shape [`iswt2`](../../docs/core_catalog/bindings/math.lm2#L41736):**

  ```lm2
  math\transform\wavelib\iswt2(input_wt input_wavecoeffs input_oup)
  ```

  **C implementation:** [wavelib.c:3764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3764)

  Source: [wavelib.h:277](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_5f9fa70e79c28176).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: iswt2](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L277)

- [`math\transform\kfc_cleanup`](../../docs/core_catalog/bindings/math.lm2#L40539)

  free all cached objects

  **Call shape [`kfc_cleanup`](../../docs/core_catalog/bindings/math.lm2#L40539):**

  ```lm2
  math\transform\kissfft\kfc_cleanup()
  ```

  **C implementation:** [kfc.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.c&lang=en#line-63)

  Source: [kfc.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L47) · [kfc.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/base_kissfft.md#method-capi_99508543c44899a0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)

- [`math\transform\mad`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_953e0b2b1aed8f89)

  **Call form `mad`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:52](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_953e0b2b1aed8f89).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\setDWPTEntropy`](../../docs/core_catalog/bindings/math.lm2#L41598)

  **Call shape [`setDWPTEntropy`](../../docs/core_catalog/bindings/math.lm2#L41598):**

  ```lm2
  math\transform\wavelib\setDWPTEntropy(input_wt input_entropy input_eparam)
  ```

  **C implementation:** [wavelib.c:3328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3328)

  Source: [wavelib.h:247](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_a065b04b72bbe16a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: setDWPTEntropy](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L247)

- [`math\transform\setDWPTExtension`](../../docs/core_catalog/bindings/math.lm2#L41585)

  **Call shape [`setDWPTExtension`](../../docs/core_catalog/bindings/math.lm2#L41585):**

  ```lm2
  math\transform\wavelib\setDWPTExtension(input_wt input_extension)
  ```

  **C implementation:** [wavelib.c:3290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3290)

  Source: [wavelib.h:243](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4c62ac78d2aa3162).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: setDWPTExtension](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L243)

- [`math\transform\setDenoiseMethod`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_48c76368f5cc260a)

  **Call form `setDenoiseMethod`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:39](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_48c76368f5cc260a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\setDenoiseParameters`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_91b5dfa30ee38f07)

  **Call form `setDenoiseParameters`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:45](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_91b5dfa30ee38f07).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\setDenoiseWTExtension`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4c3dca67b4a11b16)

  **Call form `setDenoiseWTExtension`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:43](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4c3dca67b4a11b16).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\setDenoiseWTMethod`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4590f3bda001078f)

  **Call form `setDenoiseWTMethod`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:41](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4590f3bda001078f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\setWTConv`](../../docs/core_catalog/bindings/math.lm2#L41747)

  **Call shape [`setWTConv`](../../docs/core_catalog/bindings/math.lm2#L41747):**

  ```lm2
  math\transform\wavelib\setWTConv(input_wt input_cmethod)
  ```

  **C implementation:** [wavelib.c:3349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3349)

  Source: [wavelib.h:249](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L249)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_e417438a54aed4ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: setWTConv](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L249)

- [`math\transform\setWTREEExtension`](../../docs/core_catalog/bindings/math.lm2#L41841)

  **Call shape [`setWTREEExtension`](../../docs/core_catalog/bindings/math.lm2#L41841):**

  ```lm2
  math\transform\wavelib\setWTREEExtension(input_wt input_extension)
  ```

  **C implementation:** [wavelib.c:3277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3277)

  Source: [wavelib.h:241](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_d7beeea8e21e2cf4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: setWTREEExtension](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L241)

- [`math\transform\sureshrink`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_b628ba5f93808aad)

  **Call form `sureshrink`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:33](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_b628ba5f93808aad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\swt`](../../docs/core_catalog/bindings/math.lm2#L41780)

  **Call shape [`swt`](../../docs/core_catalog/bindings/math.lm2#L41780):**

  ```lm2
  math\transform\wavelib\swt(input_wt input_inp)
  ```

  **C implementation:** [wavelib.c:2311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-2311)

  Source: [wavelib.h:227](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L227)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_b772e5a05fcfeb27).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: swt](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L227)

- [`math\transform\swt2`](../../docs/core_catalog/bindings/math.lm2#L41684)

  **Call shape [`swt2`](../../docs/core_catalog/bindings/math.lm2#L41684):**

  ```lm2
  math\transform\wavelib\swt2(input_wt input_inp)
  ```

  **C implementation:** [wavelib.c:3684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-3684)

  Source: [wavelib.h:275](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L275)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_9c91e9acabef4a4c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: swt2](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L275)

- [`math\transform\visushrink`](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_70adcb569b4fe9bf)

  **Call form `visushrink`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [wauxlib.h:31](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wauxlib.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_70adcb569b4fe9bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib](https://github.com/rafat/wavelib)

- [`math\transform\wave_free`](../../docs/core_catalog/bindings/math.lm2#L41908)

  **Call shape [`wave_free`](../../docs/core_catalog/bindings/math.lm2#L41908):**

  ```lm2
  math\transform\wavelib\wave_free(input_object)
  ```

  **C implementation:** [wavelib.c:4264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4264)

  Source: [wavelib.h:299](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L299)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_a03d2a1a7379fb65).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wave_free](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L299)

- [`math\transform\wave_init`](../../docs/core_catalog/bindings/math.lm2#L41303)

  **Call shape [`wave_init`](../../docs/core_catalog/bindings/math.lm2#L41303):**

  ```lm2
  math\transform\wavelib\wave_init(input_wname)
  ```

  **C implementation:** [wavelib.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-14)

  Source: [wavelib.h:29](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_32b928228bb44578).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wave_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L29)

- [`math\transform\wave_summary`](../../docs/core_catalog/bindings/math.lm2#L41900)

  **Call shape [`wave_summary`](../../docs/core_catalog/bindings/math.lm2#L41900):**

  ```lm2
  math\transform\wavelib\wave_summary(input_obj)
  ```

  **C implementation:** [wavelib.c:4060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4060)

  Source: [wavelib.h:287](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L287)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_8769c93ac9a85ba3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wave_summary](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L287)

- [`math\transform\wpt_free`](../../docs/core_catalog/bindings/math.lm2#L41927)

  **Call shape [`wpt_free`](../../docs/core_catalog/bindings/math.lm2#L41927):**

  ```lm2
  math\transform\wavelib\wpt_free(input_object)
  ```

  **C implementation:** [wavelib.c:4276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4276)

  Source: [wavelib.h:305](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_163639cb77e47a2a).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wpt_free](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L305)

- [`math\transform\wpt_init`](../../docs/core_catalog/bindings/math.lm2#L41561)

  **Call shape [`wpt_init`](../../docs/core_catalog/bindings/math.lm2#L41561):**

  ```lm2
  math\transform\wavelib\wpt_init(input_wave input_siglength input_J)
  ```

  **C implementation:** [wavelib.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-198)

  Source: [wavelib.h:139](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_6b5751ec676b5fc7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wpt_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L139)

- [`math\transform\wpt_summary`](../../docs/core_catalog/bindings/math.lm2#L41935)

  **Call shape [`wpt_summary`](../../docs/core_catalog/bindings/math.lm2#L41935):**

  ```lm2
  math\transform\wavelib\wpt_summary(input_wt)
  ```

  **C implementation:** [wavelib.c:4158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4158)

  Source: [wavelib.h:293](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L293)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_acd1d5ad4a3e735e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wpt_summary](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L293)

- [`math\transform\wt2_free`](../../docs/core_catalog/bindings/math.lm2#L41954)

  **Call shape [`wt2_free`](../../docs/core_catalog/bindings/math.lm2#L41954):**

  ```lm2
  math\transform\wavelib\wt2_free(input_wt)
  ```

  **C implementation:** [wavelib.c:4284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4284)

  Source: [wavelib.h:309](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L309)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_496716d982e9e6dc).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wt2_free](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L309)

- [`math\transform\wt2_init`](../../docs/core_catalog/bindings/math.lm2#L41547)

  **Call shape [`wt2_init`](../../docs/core_catalog/bindings/math.lm2#L41547):**

  ```lm2
  math\transform\wavelib\wt2_init(input_wave input_method input_rows input_cols input_J)
  ```

  **C implementation:** [wavelib.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-369)

  Source: [wavelib.h:196](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L196)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_e417b9633363c89d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wt2_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L196)

- [`math\transform\wt2_summary`](../../docs/core_catalog/bindings/math.lm2#L41959)

  **Call shape [`wt2_summary`](../../docs/core_catalog/bindings/math.lm2#L41959):**

  ```lm2
  math\transform\wavelib\wt2_summary(input_wt)
  ```

  **C implementation:** [wavelib.c:4223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4223)

  Source: [wavelib.h:297](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L297)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_21eee4040705c64e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wt2_summary](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L297)

- [`math\transform\wt_free`](../../docs/core_catalog/bindings/math.lm2#L41978)

  **Call shape [`wt_free`](../../docs/core_catalog/bindings/math.lm2#L41978):**

  ```lm2
  math\transform\wavelib\wt_free(input_object)
  ```

  **C implementation:** [wavelib.c:4268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4268)

  Source: [wavelib.h:301](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L301)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_b2b384b494bafc16).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wt_free](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L301)

- [`math\transform\wt_init`](../../docs/core_catalog/bindings/math.lm2#L41529)

  **Call shape [`wt_init`](../../docs/core_catalog/bindings/math.lm2#L41529):**

  ```lm2
  math\transform\wavelib\wt_init(input_wave input_method input_siglength input_J)
  ```

  **C implementation:** [wavelib.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-40)

  Source: [wavelib.h:86](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_5376050f6d67c1a1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wt_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L86)

- [`math\transform\wt_summary`](../../docs/core_catalog/bindings/math.lm2#L41986)

  **Call shape [`wt_summary`](../../docs/core_catalog/bindings/math.lm2#L41986):**

  ```lm2
  math\transform\wavelib\wt_summary(input_wt)
  ```

  **C implementation:** [wavelib.c:4093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4093)

  Source: [wavelib.h:289](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L289)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_32fcd698d8ec8ca5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wt_summary](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L289)

- [`math\transform\wtree`](../../docs/core_catalog/bindings/math.lm2#L41852)

  **Call shape [`wtree`](../../docs/core_catalog/bindings/math.lm2#L41852):**

  ```lm2
  math\transform\wavelib\wtree(input_wt input_inp)
  ```

  **C implementation:** [wavelib.c:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-1008)

  Source: [wavelib.h:221](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L221)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_1728cff4783058d9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wtree](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L221)

- [`math\transform\wtree_free`](../../docs/core_catalog/bindings/math.lm2#L42005)

  **Call shape [`wtree_free`](../../docs/core_catalog/bindings/math.lm2#L42005):**

  ```lm2
  math\transform\wavelib\wtree_free(input_object)
  ```

  **C implementation:** [wavelib.c:4272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4272)

  Source: [wavelib.h:303](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L303)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_4c69c8588e95ea15).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wtree_free](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L303)

- [`math\transform\wtree_init`](../../docs/core_catalog/bindings/math.lm2#L41574)

  **Call shape [`wtree_init`](../../docs/core_catalog/bindings/math.lm2#L41574):**

  ```lm2
  math\transform\wavelib\wtree_init(input_wave input_siglength input_J)
  ```

  **C implementation:** [wavelib.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-136)

  Source: [wavelib.h:112](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_3cdd0875904a0ed8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wtree_init](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L112)

- [`math\transform\wtree_summary`](../../docs/core_catalog/bindings/math.lm2#L42013)

  **Call shape [`wtree_summary`](../../docs/core_catalog/bindings/math.lm2#L42013):**

  ```lm2
  math\transform\wavelib\wtree_summary(input_wt)
  ```

  **C implementation:** [wavelib.c:4126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwavelib%2Fsrc%2Fwavelib.c&lang=en#line-4126)

  Source: [wavelib.h:291](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/base_wavelib.md#method-capi_d1a6083cb1671f35).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Wavelet transform](https://en.wikipedia.org/wiki/Wavelet_transform) · [Repository: wavelib: wtree_summary](https://github.com/rafat/wavelib/blob/7f61bf592f3c470b2a7d8199431fde821d7253ac/header/wavelib.h#L291)

[All operator groups](../operators.en.md)
