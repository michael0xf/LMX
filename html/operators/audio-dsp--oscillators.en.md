# Oscillators and signal generation

Oscillators and signal generation — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio.dsp`.

An oscillator stores phase and frequency and produces the next sample or block. An NCO also mixes an input signal with its phase; stream generators assemble symbol sequences and multiple sources.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4719) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-oscillators"></a>
## Oscillators and signal generation


<a id="family-dsp-noise"></a>
### Random samples and distributions

| Arguments | Meaning and use |
| --- | --- |
| `_x`, `_y` | Density/probability evaluation point; `awgn` and `cawgn` add noise to `_x` in place, `crandnf` writes a complex sample to `_y`. |
| `_a`, `_b` | For a uniform distribution, lower and upper bounds; in Weibull they specify shape and scale. |
| `_eta`, `_sig`, `_nstd` | Normal mean and standard deviation; `_nstd` is the standard deviation of added noise. |
| `_alpha`, `_beta`, `_gamma`, `_g`, `_lambda`, `_m`, `_omega`, `_K` | Parameters of the selected distribution: Gamma/Weibull, exponential rate, Nakagami shape/power or Rice factor. |

- [`audio.dsp\awgn`](../../docs/core_catalog/bindings/audio.lm2#L18984)

  **Call shape [`awgn`](../../docs/core_catalog/bindings/audio.lm2#L18984):**

  ```lm2
  audio.dsp\liquid_dsp\awgn(input__x input__nstd)
  ```

  **C implementation:** [randn.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandn.c&lang=en#line-50)

  Source: [liquid.h:10499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10499) · [LMX adapter: audio.lm2:18978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18978)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2dad3968b468159b).

  <a id="reading-method-capi_2dad3968b468159b"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\cawgn`](../../docs/core_catalog/bindings/audio.lm2#L20692)

  **Call shape [`cawgn`](../../docs/core_catalog/bindings/audio.lm2#L20692):**

  ```lm2
  audio.dsp\liquid_dsp\cawgn(input__x input__nstd)
  ```

  **C implementation:** [randn.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandn.c&lang=en#line-79)

  Source: [liquid.h:10501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10501) · [LMX adapter: audio.lm2:20685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20685)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_24a29dcf5e9807c0).

  <a id="reading-method-capi_24a29dcf5e9807c0"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\crandnf`](../../docs/core_catalog/bindings/audio.lm2#L28577)

  **Call shape [`crandnf`](../../docs/core_catalog/bindings/audio.lm2#L28577):**

  ```lm2
  audio.dsp\liquid_dsp\crandnf(input__y)
  ```

  **C implementation:** [randn.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandn.c&lang=en#line-56)

  Source: [liquid.h:10500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10500) · [LMX adapter: audio.lm2:28572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28572)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_696c9ffa94d382a1).

  <a id="reading-method-capi_696c9ffa94d382a1"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\randexpf`](../../docs/core_catalog/bindings/audio.lm2#L8055)

  Exponential f(x) = lambda exp{ -lambda x } where lambda = spread parameter, lambda > 0 x >= 0

  **Call shape [`randexpf`](../../docs/core_catalog/bindings/audio.lm2#L8055):**

  ```lm2
  audio.dsp\liquid_dsp\randexpf(input__lambda)
  ```

  <a id="worked-capi_542b5682a7c3cd08"></a>
  **LMX example · `randexpf`**

  Measure how far the result of `randexpf` lies from `reference`.

  ```lm2
  float:
      observed := audio.dsp\liquid_dsp\randexpf(_lambda)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  <details>
  <summary>Details from the library documentation</summary>

  Exponential

  </details>

  **C implementation:** [randexp.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandexp.c&lang=en#line-34)

  Source: [randexp.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandexp.c&lang=en#line-33) · [liquid.h:10505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10505) · [LMX adapter: audio.lm2:8049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8049)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_542b5682a7c3cd08).

  <a id="reading-method-capi_542b5682a7c3cd08"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\randexpf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8339)

  Exponential random number cumulative distribution function

  **Call shape [`randexpf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8339):**

  ```lm2
  audio.dsp\liquid_dsp\randexpf_cdf(input__x input__lambda)
  ```

  **C implementation:** [randexp.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandexp.c&lang=en#line-69)

  Source: [randexp.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandexp.c&lang=en#line-68) · [liquid.h:10512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10512) · [LMX adapter: audio.lm2:8332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8332)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_db200a03e9f28f16).

  <a id="reading-method-capi_db200a03e9f28f16"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\randexpf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8346)

  Exponential random number probability distribution function

  **Call shape [`randexpf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8346):**

  ```lm2
  audio.dsp\liquid_dsp\randexpf_pdf(input__x input__lambda)
  ```

  **C implementation:** [randexp.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandexp.c&lang=en#line-53)

  Source: [randexp.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandexp.c&lang=en#line-52) · [liquid.h:10511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10511) · [LMX adapter: audio.lm2:8332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8332)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e7ac70cb8cb61896).

  <a id="reading-method-capi_e7ac70cb8cb61896"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\randf`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fd8bb2080fccb3a0)

  MODULE : random (number generators)

  **Call form `randf`:** C99 f() does not establish the argument contract

  <details>
  <summary>Details from the library documentation</summary>

  Uniform random number generator, [0,1)

  </details>

  **C implementation:** [rand.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=en#line-34)

  Source: [liquid.h:10476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10476) · [LMX description: acoustic_liquid_dsp.lmx:2354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2354) · [liquid.h:10482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10482) · [LMX description: acoustic_liquid_dsp.lmx:2354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2354)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fd8bb2080fccb3a0).

  <a id="reading-method-capi_fd8bb2080fccb3a0"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\randf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8210)

  uniform random number cumulative distribution function

  **Call shape [`randf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8210):**

  ```lm2
  audio.dsp\liquid_dsp\randf_cdf(input__x)
  ```

  **C implementation:** [rand.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=en#line-45)

  Source: [rand.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=en#line-44) · [liquid.h:10484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10484) · [LMX adapter: audio.lm2:8204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8204)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e35c962a103a2ba9).

  <a id="reading-method-capi_e35c962a103a2ba9"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\randf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8216)

  uniform random number probability distribution function

  **Call shape [`randf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8216):**

  ```lm2
  audio.dsp\liquid_dsp\randf_pdf(input__x)
  ```

  **C implementation:** [rand.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=en#line-39)

  Source: [rand.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=en#line-38) · [liquid.h:10483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10483) · [LMX adapter: audio.lm2:8204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8204)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_60e32078d587760b).

  <a id="reading-method-capi_60e32078d587760b"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\randgammaf`](../../docs/core_catalog/bindings/audio.lm2#L7958)

  Gamma x^(a-1) exp(-x/b) f(x) = ------------------- Gamma(a) b^a where a = alpha : shape parameter, a > 0 b = beta : scale parameter, b > 0 Gamma(z) = regular gamma function x >= 0

  **Call shape [`randgammaf`](../../docs/core_catalog/bindings/audio.lm2#L7958):**

  ```lm2
  audio.dsp\liquid_dsp\randgammaf(input__alpha input__beta)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Gamma distribution

  </details>

  **C implementation:** [randgamma.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandgamma.c&lang=en#line-33)

  Source: [randgamma.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandgamma.c&lang=en#line-23) · [liquid.h:10525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10525) · [LMX adapter: audio.lm2:7943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7943)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4ee6df3c2b3df618).

  <a id="reading-method-capi_4ee6df3c2b3df618"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\randgammaf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8299)

  Gamma distribution cumulative distribution function F(x) = gamma(a,x/b) / Gamma(a) where a = alpha, alpha > 0 b = beta, beta > 0 gamma(a,z) = lower incomplete gamma function Gamma(z) = regular gamma function

  **Call shape [`randgammaf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8299):**

  ```lm2
  audio.dsp\liquid_dsp\randgammaf_cdf(input__x input__alpha input__beta)
  ```

  **C implementation:** [randgamma.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandgamma.c&lang=en#line-106)

  Source: [randgamma.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandgamma.c&lang=en#line-98) · [liquid.h:10536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10536) · [LMX adapter: audio.lm2:8290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8290)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_951d887a902d8082).

  <a id="reading-method-capi_951d887a902d8082"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\randgammaf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8308)

  Gamma distribution cumulative distribution function x^(a-1) exp{-x/b) f(x) = ------------------- Gamma(a) b^a where a = alpha, a > 0 b = beta, b > 0 Gamma(z) = regular gamma function x >= 0

  **Call shape [`randgammaf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8308):**

  ```lm2
  audio.dsp\liquid_dsp\randgammaf_pdf(input__x input__alpha input__beta)
  ```

  **C implementation:** [randgamma.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandgamma.c&lang=en#line-74)

  Source: [randgamma.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandgamma.c&lang=en#line-65) · [liquid.h:10535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10535) · [LMX adapter: audio.lm2:8290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8290)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2f816bae48d93bcf).

  <a id="reading-method-capi_2f816bae48d93bcf"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\randnakmf`](../../docs/core_catalog/bindings/audio.lm2#L8067)

  Nakagami-m f(x) = (2/Gamma(m)) (m/omega)^m x^(2m-1) exp{-(m/omega)x^2} where m : shape parameter, m >= 0.5 omega : spread parameter, omega > 0 Gamma(z): regular complete gamma function x >= 0

  **Call shape [`randnakmf`](../../docs/core_catalog/bindings/audio.lm2#L8067):**

  ```lm2
  audio.dsp\liquid_dsp\randnakmf(input__m input__omega)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Nakagami-m distribution

  </details>

  **C implementation:** [randnakm.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandnakm.c&lang=en#line-33)

  Source: [randnakm.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandnakm.c&lang=en#line-23) · [liquid.h:10538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10538) · [LMX adapter: audio.lm2:8059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8059)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_477ffe7e1020afa1).

  <a id="reading-method-capi_477ffe7e1020afa1"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\randnakmf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8359)

  Nakagami-m distribution cumulative distribution function F(x) = gamma(m, x^2 m / omega) / Gamma(m) where gamma(z,a) = lower incomplete gamma function Gamma(z) = regular gamma function

  **Call shape [`randnakmf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8359):**

  ```lm2
  audio.dsp\liquid_dsp\randnakmf_cdf(input__x input__m input__omega)
  ```

  **C implementation:** [randnakm.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandnakm.c&lang=en#line-92)

  Source: [randnakm.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandnakm.c&lang=en#line-86) · [liquid.h:10547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10547) · [LMX adapter: audio.lm2:8350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8350)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c459dce503ae581c).

  <a id="reading-method-capi_c459dce503ae581c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\randnakmf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8369)

  Nakagami-m distribution probability distribution function Nakagami-m f(x) = (2/Gamma(m)) (m/omega)^m x^(2m-1) exp{-(m/omega)x^2} where m : shape parameter, m >= 0.5 omega : spread parameter, omega > 0 Gamma(z): regular complete gamma function x >= 0

  **Call shape [`randnakmf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8369):**

  ```lm2
  audio.dsp\liquid_dsp\randnakmf_pdf(input__x input__m input__omega)
  ```

  **C implementation:** [randnakm.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandnakm.c&lang=en#line-62)

  Source: [randnakm.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandnakm.c&lang=en#line-54) · [liquid.h:10546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10546) · [LMX adapter: audio.lm2:8350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8350)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_45254f3c59277f04).

  <a id="reading-method-capi_45254f3c59277f04"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\randnf`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f693373e764aca09)

  Gauss random number generator, N(0,1) f(x) = 1/sqrt(2*pi*sigma^2) * exp{-(x-eta)^2/(2*sigma^2)}

  **Call form `randnf`:** C99 f() does not establish the argument contract

  <details>
  <summary>Details from the library documentation</summary>

  where
  eta   = mean
  sigma = standard deviation

  </details>

  **C implementation:** [randn.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandn.c&lang=en#line-34)

  Source: [liquid.h:10491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10491) · [LMX description: acoustic_liquid_dsp.lmx:2363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2363) · [liquid.h:10498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10498) · [LMX description: acoustic_liquid_dsp.lmx:2363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2363)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f693373e764aca09).

  <a id="reading-method-capi_f693373e764aca09"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\randnf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8320)

  Gauss random number cumulative distribution function

  **Call shape [`randnf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8320):**

  ```lm2
  audio.dsp\liquid_dsp\randnf_cdf(input__x input__eta input__sig)
  ```

  **C implementation:** [randn.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandn.c&lang=en#line-101)

  Source: [randn.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandn.c&lang=en#line-100) · [liquid.h:10503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10503) · [LMX adapter: audio.lm2:8312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8312)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5a8d6104cfb1923e).

  <a id="reading-method-capi_5a8d6104cfb1923e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\randnf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8328)

  Gauss random number probability distribution function

  **Call shape [`randnf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8328):**

  ```lm2
  audio.dsp\liquid_dsp\randnf_pdf(input__x input__eta input__sig)
  ```

  **C implementation:** [randn.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandn.c&lang=en#line-85)

  Source: [randn.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandn.c&lang=en#line-84) · [liquid.h:10502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10502) · [LMX adapter: audio.lm2:8312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8312)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0fa8c5cb4e465f23).

  <a id="reading-method-capi_0fa8c5cb4e465f23"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\randricekf`](../../docs/core_catalog/bindings/audio.lm2#L7928)

  Rice-K f(x) = (x/sigma^2) exp{ -(x^2+s^2)/(2sigma^2) } I0( x s / sigma^2 ) where s = sqrt( omega*K/(K+1) ) sigma = sqrt(0.5 omega/(K+1)) and K = shape parameter omega = spread parameter I0 = modified Bessel function of the first kind x >= 0

  **Call shape [`randricekf`](../../docs/core_catalog/bindings/audio.lm2#L7928):**

  ```lm2
  audio.dsp\liquid_dsp\randricekf(input__K input__omega)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Rice-K

  </details>

  **C implementation:** [randricek.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandricek.c&lang=en#line-34)

  Source: [randricek.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandricek.c&lang=en#line-33) · [liquid.h:10549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10549) · [LMX adapter: audio.lm2:7919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7919)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_51f879c1f9ee545f).

  <a id="reading-method-capi_51f879c1f9ee545f"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\randricekf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8234)

  Rice-K random number cumulative distribution function

  **Call shape [`randricekf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8234):**

  ```lm2
  audio.dsp\liquid_dsp\randricekf_cdf(input__x input__K input__omega)
  ```

  **C implementation:** [randricek.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandricek.c&lang=en#line-83)

  Source: [randricek.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandricek.c&lang=en#line-82) · [liquid.h:10560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10560) · [LMX adapter: audio.lm2:8226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8226)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7e0f30b3fde2b9ae).

  <a id="reading-method-capi_7e0f30b3fde2b9ae"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\randricekf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8244)

  Rice-K random number probability distribution function f(x) = (x/sigma^2) exp{ -(x^2+s^2)/(2sigma^2) } I0( x s / sigma^2 ) where s = sqrt( omega*K/(K+1) ) sigma = sqrt(0.5 omega/(K+1)) and K = shape parameter omega = spread parameter I0 = modified Bessel function of the first kind x >= 0

  **Call shape [`randricekf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8244):**

  ```lm2
  audio.dsp\liquid_dsp\randricekf_pdf(input__x input__K input__omega)
  ```

  **C implementation:** [randricek.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandricek.c&lang=en#line-56)

  Source: [randricek.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandricek.c&lang=en#line-46) · [liquid.h:10561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10561) · [LMX adapter: audio.lm2:8226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8226)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_df26af60b1a4c838).

  <a id="reading-method-capi_df26af60b1a4c838"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\randuf`](../../docs/core_catalog/bindings/audio.lm2#L7939)

  Uniform random number generator with arbitrary bounds, [a,b)

  **Call shape [`randuf`](../../docs/core_catalog/bindings/audio.lm2#L7939):**

  ```lm2
  audio.dsp\liquid_dsp\randuf(input__a input__b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  uniform random number generator with arbitrary bounds

  </details>

  **C implementation:** [rand.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=en#line-57)

  Source: [rand.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=en#line-56) · [liquid.h:10486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10486) · [LMX adapter: audio.lm2:7932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7932)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6be4c30cb94a7124).

  <a id="reading-method-capi_6be4c30cb94a7124"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\randuf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8256)

  uniform random number cumulative distribution function

  **Call shape [`randuf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8256):**

  ```lm2
  audio.dsp\liquid_dsp\randuf_cdf(input__x input__a input__b)
  ```

  **C implementation:** [rand.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=en#line-83)

  Source: [rand.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=en#line-82) · [liquid.h:10489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10489) · [LMX adapter: audio.lm2:8248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8248)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_97d54f39ace981cd).

  <a id="reading-method-capi_97d54f39ace981cd"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\randuf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8264)

  uniform random number probability distribution function

  **Call shape [`randuf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8264):**

  ```lm2
  audio.dsp\liquid_dsp\randuf_pdf(input__x input__a input__b)
  ```

  **C implementation:** [rand.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=en#line-69)

  Source: [rand.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=en#line-68) · [liquid.h:10488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10488) · [LMX adapter: audio.lm2:8248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8248)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8dba88d10d49a849).

  <a id="reading-method-capi_8dba88d10d49a849"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\randweibf`](../../docs/core_catalog/bindings/audio.lm2#L7971)

  Weibull f(x) = (a/b) (x/b)^(a-1) exp{ -(x/b)^a } where a = alpha : shape parameter b = beta : scaling parameter g = gamma : location (threshold) parameter

  **Call shape [`randweibf`](../../docs/core_catalog/bindings/audio.lm2#L7971):**

  ```lm2
  audio.dsp\liquid_dsp\randweibf(input__alpha input__beta input__gamma)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Weibull

  </details>

  **C implementation:** [randweib.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandweib.c&lang=en#line-34)

  Source: [randweib.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandweib.c&lang=en#line-33) · [liquid.h:10514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10514) · [LMX adapter: audio.lm2:7962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7962)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f4b1fc66dc08663e).

  <a id="reading-method-capi_f4b1fc66dc08663e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\randweibf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8277)

  Weibull random number cumulative distribution function

  **Call shape [`randweibf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8277):**

  ```lm2
  audio.dsp\liquid_dsp\randweibf_cdf(input__x input__a input__b input__g)
  ```

  **C implementation:** [randweib.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandweib.c&lang=en#line-80)

  Source: [randweib.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandweib.c&lang=en#line-79) · [liquid.h:10523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10523) · [LMX adapter: audio.lm2:8268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8268)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c726a7c44a7f4cfa).

  <a id="reading-method-capi_c726a7c44a7f4cfa"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\randweibf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8286)

  Weibull random number probability distribution function

  **Call shape [`randweibf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8286):**

  ```lm2
  audio.dsp\liquid_dsp\randweibf_pdf(input__x input__a input__b input__g)
  ```

  **C implementation:** [randweib.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandweib.c&lang=en#line-56)

  Source: [randweib.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandweib.c&lang=en#line-55) · [liquid.h:10522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10522) · [LMX adapter: audio.lm2:8268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8268)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aad6bbb1cf6c5f08).

  <a id="reading-method-capi_aad6bbb1cf6c5f08"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

<a id="family-dsp-channel"></a>
### Channel models

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_noise_floor`, `_snr` | Noise floor and signal-to-noise ratio in dB for the AWGN channel model. |

- [`audio.dsp\channel_cccf_add_awgn`](../../docs/core_catalog/bindings/audio.lm2#L10652)

  Include additive white Gaussian noise impairment

  **Call shape [`channel_cccf_add_awgn`](../../docs/core_catalog/bindings/audio.lm2#L10652):**

  ```lm2
  audio.dsp\liquid_dsp\channel_cccf_add_awgn(input__q input__noise_floor input__snr)
  ```

  <a id="worked-capi_784076de596d9841"></a>
  **LMX example · `channel_cccf_add_awgn`**

  Compare the result of `channel_cccf_add_awgn` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := audio.dsp\liquid_dsp\channel_cccf_add_awgn(_q _noise_floor _snr)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [channel.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=en#line-139)

  Source: [liquid.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1169) · [LMX adapter: audio.lm2:10643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10643) · [liquid.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1219) · [LMX adapter: audio.lm2:10643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10643)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_784076de596d9841).

  <a id="reading-method-capi_784076de596d9841"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

<a id="family-dsp-dds"></a>
### DDS synthesis and frequency translation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_num_stages` | Number of stages: the rate ratio is `2^_num_stages`. |
| `_fc`, `_bw`, `_as` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |
| `_scale` | Output-sample scale: a value for `set_scale`, a result location for `get_scale`. |

- [`audio.dsp\dds_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6099)

  Copy object including all internal objects and state

  **Call shape [`dds_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6099):**

  ```lm2
  audio.dsp\liquid_dsp\dds_cccf_copy(input__q)
  ```

  **C implementation:** [dds.proto.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=en#line-145)

  Source: [liquid.h:5388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5388) · [LMX adapter: audio.lm2:6093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6093) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:6093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6093)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_265081667e7a9401).

  <a id="reading-method-capi_265081667e7a9401"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\dds_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L24578)

  Create digital synthesizer object

  **Call shape [`dds_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L24578):**

  ```lm2
  audio.dsp\liquid_dsp\dds_cccf_create(input__num_stages input__fc input__bw input__as)
  ```

  **C implementation:** [dds.proto.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=en#line-67)

  Source: [liquid.h:5378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5378) · [LMX adapter: audio.lm2:24568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24568) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:24568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dd98602e11a7fc5c).

  <a id="reading-method-capi_dd98602e11a7fc5c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\dds_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6119)

  Destroy digital synthesizer object

  **Call shape [`dds_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6119):**

  ```lm2
  audio.dsp\liquid_dsp\dds_cccf_destroy(input__q)
  ```

  **C implementation:** [dds.proto.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=en#line-179)

  Source: [liquid.h:5391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5391) · [LMX adapter: audio.lm2:6113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6113) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:6113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6113)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b0bf688d83e5f94d).

  <a id="reading-method-capi_b0bf688d83e5f94d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\dds_cccf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L6147)

  Get number of half-band states in DDS object

  **Call shape [`dds_cccf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L6147):**

  ```lm2
  audio.dsp\liquid_dsp\dds_cccf_get_num_stages(input__q)
  ```

  <a id="worked-capi_9f13e642e4f943d1"></a>
  **LMX example · `dds_cccf_get_num_stages`**

  Compare the result of `dds_cccf_get_num_stages` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\dds_cccf_get_num_stages(_q)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [dds.proto.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=en#line-256)

  Source: [liquid.h:5412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5412) · [LMX adapter: audio.lm2:6135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6135) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:6135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6135)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9f13e642e4f943d1).

  <a id="reading-method-capi_9f13e642e4f943d1"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\dds_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L10970)

  Get output scaling for synthesizer

  **Call shape [`dds_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L10970):**

  ```lm2
  audio.dsp\liquid_dsp\dds_cccf_get_scale(input__q input__scale)
  ```

  **C implementation:** [dds.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=en#line-248)

  Source: [liquid.h:5406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5406) · [LMX adapter: audio.lm2:10962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10962) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:10962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10962)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5881669189f0de50).

  <a id="reading-method-capi_5881669189f0de50"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\dds_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6125)

  Print synthesizer object internals

  **Call shape [`dds_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6125):**

  ```lm2
  audio.dsp\liquid_dsp\dds_cccf_print(input__q)
  ```

  **C implementation:** [dds.proto.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=en#line-206)

  Source: [liquid.h:5394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5394) · [LMX adapter: audio.lm2:6113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6113) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:6113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6113)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d620c9addccde652).

  <a id="reading-method-capi_d620c9addccde652"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\dds_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6131)

  Reset synthesizer object internals

  **Call shape [`dds_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6131):**

  ```lm2
  audio.dsp\liquid_dsp\dds_cccf_reset(input__q)
  ```

  **C implementation:** [dds.proto.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=en#line-223)

  Source: [liquid.h:5397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5397) · [LMX adapter: audio.lm2:6113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6113) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:6113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6113)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_56fbea64bfa8b133).

  <a id="reading-method-capi_56fbea64bfa8b133"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\dds_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L10942)

  Set output scaling for synthesizer

  **Call shape [`dds_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L10942):**

  ```lm2
  audio.dsp\liquid_dsp\dds_cccf_set_scale(input__q input__scale)
  ```

  **C implementation:** [dds.proto.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=en#line-238)

  Source: [liquid.h:5400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5400) · [LMX adapter: audio.lm2:10934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10934) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:10934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10934)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f751b8091cb21a50).

  <a id="reading-method-capi_f751b8091cb21a50"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

<a id="family-dsp-modem"></a>
### Symbol modulation

**Arguments:** `_q` — Processing object with current settings and history; `copy` takes the original object, `reset` resets its state.

- [`audio.dsp\modem_gen_rand_sym`](../../docs/core_catalog/bindings/audio.lm2#L26732)

  Generate random symbol for modulation

  **Call shape [`modem_gen_rand_sym`](../../docs/core_catalog/bindings/audio.lm2#L26732):**

  ```lm2
  audio.dsp\liquid_dsp\modem_gen_rand_sym(input__q)
  ```

  <a id="worked-capi_e0b33ad8a211e736"></a>
  **LMX example · `modem_gen_rand_sym`**

  Compare the result of `modem_gen_rand_sym` with a reference value `expected` of the same type.

  ```lm2
  observed :uint audio.dsp\liquid_dsp\modem_gen_rand_sym(_q)
  matches :int (observed = expected)
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [modem.shim.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=en#line-48)

  Source: [liquid.h:8905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8905) · [LMX adapter: audio.lm2:26726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26726) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8966) · [LMX adapter: audio.lm2:26726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26726)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e0b33ad8a211e736).

  <a id="reading-method-capi_e0b33ad8a211e736"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\modemcf_gen_rand_sym`](../../docs/core_catalog/bindings/audio.lm2#L26808)

  Generate random symbol for modulation

  **Call shape [`modemcf_gen_rand_sym`](../../docs/core_catalog/bindings/audio.lm2#L26808):**

  ```lm2
  audio.dsp\liquid_dsp\modemcf_gen_rand_sym(input__q)
  ```

  **C implementation:** [modem_common.proto.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=en#line-367)

  Source: [liquid.h:8905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8905) · [LMX adapter: audio.lm2:26802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26802) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8965) · [LMX adapter: audio.lm2:26802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26802)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d53bb26e665ccbad).

  <a id="reading-method-capi_d53bb26e665ccbad"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

<a id="family-dsp-msource"></a>
### Multiple signal sources

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_id` | Source ID within the multiple-signal generator. |
| `_fc`, `_bw`, `_gain` | Center frequency and bandwidth relative to sample rate; source `_gain` is in dB. |
| `_k`, `_m`, `_bt`, `_beta`, `_ms` | Pulse/symbol parameters: samples per symbol, delay, bandwidth–time, roll-off and modulation scheme. |
| `_buf`, `_num_samples` | Output buffer of `_num_samples` complex samples of the combined signal. |
| `_userdata`, `_callback` | User-defined sample generator and its user data. |

- [`audio.dsp\msourcecf_add_chirp`](../../docs/core_catalog/bindings/audio.lm2#L16898)

  Add chirp to signal generator, returning id of signal _single : run single chirp? or repeatedly

  **Call shape [`msourcecf_add_chirp`](../../docs/core_catalog/bindings/audio.lm2#L16898):**

  ```lm2
  audio.dsp\liquid_dsp\msourcecf_add_chirp(input__q input__fc input__bw input__gain input__duration input__negate input__repeat)
  ```

  **C implementation:** [msource.proto.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-213)

  Source: [liquid.h:7535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7535) · [LMX adapter: audio.lm2:16883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16883) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:16883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16883)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_70ae7286f01fb731).

  <a id="reading-method-capi_70ae7286f01fb731"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\msourcecf_add_fsk`](../../docs/core_catalog/bindings/audio.lm2#L16979)

  Add frequency-shift keying modem signal source, returning id of signal

  **Call shape [`msourcecf_add_fsk`](../../docs/core_catalog/bindings/audio.lm2#L16979):**

  ```lm2
  audio.dsp\liquid_dsp\msourcecf_add_fsk(input__q input__fc input__bw input__gain input__m input__k)
  ```

  **C implementation:** [msource.proto.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-253)

  Source: [liquid.h:7571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7571) · [LMX adapter: audio.lm2:16965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16965) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:16965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16965)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_70c13d2ac97b678c).

  <a id="reading-method-capi_70c13d2ac97b678c"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\msourcecf_add_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L16960)

  Add GMSK modem signal source, returning id of signal

  **Call shape [`msourcecf_add_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L16960):**

  ```lm2
  audio.dsp\liquid_dsp\msourcecf_add_gmsk(input__q input__fc input__bw input__gain input__m input__bt)
  ```

  **C implementation:** [msource.proto.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-267)

  Source: [liquid.h:7583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7583) · [LMX adapter: audio.lm2:16945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16945) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:16945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16945)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0d0b5d16949eacce).

  <a id="reading-method-capi_0d0b5d16949eacce"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\msourcecf_add_modem`](../../docs/core_catalog/bindings/audio.lm2#L16920)

  Add modem signal source, returning id of signal

  **Call shape [`msourcecf_add_modem`](../../docs/core_catalog/bindings/audio.lm2#L16920):**

  ```lm2
  audio.dsp\liquid_dsp\msourcecf_add_modem(input__q input__fc input__bw input__gain input__ms input__m input__beta)
  ```

  **C implementation:** [msource.proto.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-238)

  Source: [liquid.h:7558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7558) · [LMX adapter: audio.lm2:16903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16903) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:16903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16903)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_45430c49b2886ff1).

  <a id="reading-method-capi_45430c49b2886ff1"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`audio.dsp\msourcecf_add_noise`](../../docs/core_catalog/bindings/audio.lm2#L16869)

  Add noise source to signal generator, returning id of signal _nstd : ...

  **Call shape [`msourcecf_add_noise`](../../docs/core_catalog/bindings/audio.lm2#L16869):**

  ```lm2
  audio.dsp\liquid_dsp\msourcecf_add_noise(input__q input__fc input__bw input__gain)
  ```

  **C implementation:** [msource.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-227)

  Source: [liquid.h:7548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7548) · [LMX adapter: audio.lm2:16859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16859) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:16859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16859)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_79f459164369ee09).

  <a id="reading-method-capi_79f459164369ee09"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\msourcecf_add_tone`](../../docs/core_catalog/bindings/audio.lm2#L16878)

  Add tone to signal generator, returning id of signal

  **Call shape [`msourcecf_add_tone`](../../docs/core_catalog/bindings/audio.lm2#L16878):**

  ```lm2
  audio.dsp\liquid_dsp\msourcecf_add_tone(input__q input__fc input__bw input__gain)
  ```

  **C implementation:** [msource.proto.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-202)

  Source: [liquid.h:7529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7529) · [LMX adapter: audio.lm2:16859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16859) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:16859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16859)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_126058dda8bcca07).

  <a id="reading-method-capi_126058dda8bcca07"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\msourcecf_add_user`](../../docs/core_catalog/bindings/audio.lm2#L16940)

  Add user-defined signal generator

  **Call shape [`msourcecf_add_user`](../../docs/core_catalog/bindings/audio.lm2#L16940):**

  ```lm2
  audio.dsp\liquid_dsp\msourcecf_add_user(input__q input__fc input__bw input__gain input__userdata input__callback)
  ```

  **C implementation:** [msource.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-189)

  Source: [liquid.h:7521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7521) · [LMX adapter: audio.lm2:16925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16925) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:16925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16925)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_06a5031f69cb40d4).

  <a id="reading-method-capi_06a5031f69cb40d4"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\msourcecf_copy`](../../docs/core_catalog/bindings/audio.lm2#L26955)

  Copy object recursively, including all internal objects and state

  **Call shape [`msourcecf_copy`](../../docs/core_catalog/bindings/audio.lm2#L26955):**

  ```lm2
  audio.dsp\liquid_dsp\msourcecf_copy(input__q)
  ```

  **C implementation:** [msource.proto.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-118)

  Source: [liquid.h:7500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7500) · [LMX adapter: audio.lm2:26949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26949) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:26949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26949)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_52c5d65ba1ef6d4a).

  <a id="reading-method-capi_52c5d65ba1ef6d4a"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\msourcecf_create`](../../docs/core_catalog/bindings/audio.lm2#L25617)

  Create msource object by specifying channelizer parameters

  **Call shape [`msourcecf_create`](../../docs/core_catalog/bindings/audio.lm2#L25617):**

  ```lm2
  audio.dsp\liquid_dsp\msourcecf_create(input__M input__m input__as)
  ```

  **C implementation:** [msource.proto.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-74)

  Source: [liquid.h:7492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7492) · [LMX adapter: audio.lm2:25608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25608) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:25608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25608)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a6709f85606b038b).

  <a id="reading-method-capi_a6709f85606b038b"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\msourcecf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L27526)

  Create default msource object with default parameters: M = 1200, m = 4, as = 60

  **Call shape [`msourcecf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L27526):**

  ```lm2
  audio.dsp\liquid_dsp\msourcecf_create_default()
  ```

  **C implementation:** [msource.proto.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-112)

  Source: [liquid.h:7503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7503) · [LMX adapter: audio.lm2:27520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27520) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:27520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27520)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cf44627abb5e2c56).

  <a id="reading-method-capi_cf44627abb5e2c56"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\msourcecf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L26965)

  Destroy msource object

  **Call shape [`msourcecf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L26965):**

  ```lm2
  audio.dsp\liquid_dsp\msourcecf_destroy(input__q)
  ```

  **C implementation:** [msource.proto.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-145)

  Source: [liquid.h:7507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7507) · [LMX adapter: audio.lm2:26959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26959) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:26959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26959)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2c6bd669476a3d25).

  <a id="reading-method-capi_2c6bd669476a3d25"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\msourcecf_disable`](../../docs/core_catalog/bindings/audio.lm2#L16992)

  Disable signal source with a particular id

  **Call shape [`msourcecf_disable`](../../docs/core_catalog/bindings/audio.lm2#L16992):**

  ```lm2
  audio.dsp\liquid_dsp\msourcecf_disable(input__q input__id)
  ```

  **C implementation:** [msource.proto.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-323)

  Source: [liquid.h:7604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7604) · [LMX adapter: audio.lm2:16984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16984) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:16984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16984)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_888b9ac4b8bf5f10).

  <a id="reading-method-capi_888b9ac4b8bf5f10"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\msourcecf_enable`](../../docs/core_catalog/bindings/audio.lm2#L16999)

  Enable signal source with a particular id

  **Call shape [`msourcecf_enable`](../../docs/core_catalog/bindings/audio.lm2#L16999):**

  ```lm2
  audio.dsp\liquid_dsp\msourcecf_enable(input__q input__id)
  ```

  **C implementation:** [msource.proto.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-312)

  Source: [liquid.h:7600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7600) · [LMX adapter: audio.lm2:16984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16984) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:16984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16984)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_605fe3e918a63f23).

  <a id="reading-method-capi_605fe3e918a63f23"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\msourcecf_get_frequency`](../../docs/core_catalog/bindings/audio.lm2#L17050)

  Get carrier offset to signal _fc : normalized carrier frequency offset

  **Call shape [`msourcecf_get_frequency`](../../docs/core_catalog/bindings/audio.lm2#L17050):**

  ```lm2
  audio.dsp\liquid_dsp\msourcecf_get_frequency(input__q input__id input__dphi)
  ```

  **C implementation:** [msource.proto.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-406)

  Source: [liquid.h:7645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7645) · [LMX adapter: audio.lm2:17040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17040) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:17040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17040)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dc23c95a047de57e).

  <a id="reading-method-capi_dc23c95a047de57e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\msourcecf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L17064)

  Get gain in decibels on signal

  **Call shape [`msourcecf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L17064):**

  ```lm2
  audio.dsp\liquid_dsp\msourcecf_get_gain(input__q input__id input__gain)
  ```

  **C implementation:** [msource.proto.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-373)

  Source: [liquid.h:7629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7629) · [LMX adapter: audio.lm2:17054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17054) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:17054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17054)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1b670a72bee5c138).

  <a id="reading-method-capi_1b670a72bee5c138"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\msourcecf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L26987)

  Get number of samples generated by the object so far _return : number of time-domain samples generated

  **Call shape [`msourcecf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L26987):**

  ```lm2
  audio.dsp\liquid_dsp\msourcecf_get_num_samples(input__q)
  ```

  <a id="worked-capi_2152903379d67d4d"></a>
  **LMX example · `msourcecf_get_num_samples`**

  Compare the result of `msourcecf_get_num_samples` with a threshold of 16, including the boundary.

  ```lm2
  measured :ulonglong audio.dsp\liquid_dsp\msourcecf_get_num_samples(_q)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [msource.proto.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-335)

  Source: [liquid.h:7608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7608) · [LMX adapter: audio.lm2:26981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26981) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:26981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26981)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2152903379d67d4d).

  <a id="reading-method-capi_2152903379d67d4d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\msourcecf_get_num_samples_source`](../../docs/core_catalog/bindings/audio.lm2#L17079)

  Get number of samples generated by specific source so far

  **Call shape [`msourcecf_get_num_samples_source`](../../docs/core_catalog/bindings/audio.lm2#L17079):**

  ```lm2
  audio.dsp\liquid_dsp\msourcecf_get_num_samples_source(input__q input__id input__num_samples)
  ```

  **C implementation:** [msource.proto.c:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-341)

  Source: [liquid.h:7613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7613) · [LMX adapter: audio.lm2:17069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17069) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:17069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17069)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f2eae4716152e4fe).

  <a id="reading-method-capi_f2eae4716152e4fe"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\msourcecf_print`](../../docs/core_catalog/bindings/audio.lm2#L26971)

  Print msource object

  **Call shape [`msourcecf_print`](../../docs/core_catalog/bindings/audio.lm2#L26971):**

  ```lm2
  audio.dsp\liquid_dsp\msourcecf_print(input__q)
  ```

  **C implementation:** [msource.proto.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-176)

  Source: [liquid.h:7510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7510) · [LMX adapter: audio.lm2:26959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26959) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:26959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26959)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a9e5864d25758cae).

  <a id="reading-method-capi_a9e5864d25758cae"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\msourcecf_remove`](../../docs/core_catalog/bindings/audio.lm2#L17006)

  Remove signal with a particular id, returning 0 upon success

  **Call shape [`msourcecf_remove`](../../docs/core_catalog/bindings/audio.lm2#L17006):**

  ```lm2
  audio.dsp\liquid_dsp\msourcecf_remove(input__q input__id)
  ```

  **C implementation:** [msource.proto.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-281)

  Source: [liquid.h:7594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7594) · [LMX adapter: audio.lm2:16984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16984) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:16984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16984)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bfc7ae33594d8b05).

  <a id="reading-method-capi_bfc7ae33594d8b05"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\msourcecf_reset`](../../docs/core_catalog/bindings/audio.lm2#L26977)

  Reset msource object

  **Call shape [`msourcecf_reset`](../../docs/core_catalog/bindings/audio.lm2#L26977):**

  ```lm2
  audio.dsp\liquid_dsp\msourcecf_reset(input__q)
  ```

  **C implementation:** [msource.proto.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-168)

  Source: [liquid.h:7513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7513) · [LMX adapter: audio.lm2:26959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26959) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:26959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26959)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3359379434d7dab7).

  <a id="reading-method-capi_3359379434d7dab7"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\msourcecf_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L17021)

  Set carrier offset to signal _fc : normalized carrier frequency offset, -0.5 <= _fc <= 0.5

  **Call shape [`msourcecf_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L17021):**

  ```lm2
  audio.dsp\liquid_dsp\msourcecf_set_frequency(input__q input__id input__dphi)
  ```

  **C implementation:** [msource.proto.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-390)

  Source: [liquid.h:7637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7637) · [LMX adapter: audio.lm2:17011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17011) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:17011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17011)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_384375ed75061c17).

  <a id="reading-method-capi_384375ed75061c17"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\msourcecf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L17035)

  Set gain in decibels on signal

  **Call shape [`msourcecf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L17035):**

  ```lm2
  audio.dsp\liquid_dsp\msourcecf_set_gain(input__q input__id input__gain)
  ```

  **C implementation:** [msource.proto.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-357)

  Source: [liquid.h:7621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7621) · [LMX adapter: audio.lm2:17025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17025) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:17025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17025)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_06ec6e00d2750e3b).

  <a id="reading-method-capi_06ec6e00d2750e3b"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\msourcecf_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L17094)

  Write block of samples to output buffer

  **Call shape [`msourcecf_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L17094):**

  ```lm2
  audio.dsp\liquid_dsp\msourcecf_write_samples(input__q input__buf input__buf_len)
  ```

  **C implementation:** [msource.proto.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-423)

  Source: [liquid.h:7653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7653) · [LMX adapter: audio.lm2:17084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17084) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:17084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17084)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0ecb44b0a80b7b5c).

  <a id="reading-method-capi_0ecb44b0a80b7b5c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

<a id="family-dsp-nco"></a>
### Phase, frequency and mixing

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_dtheta`, `_step` | Frequency or its increment in radians per sample. |
| `_phi`, `_dphi` | Phase, phase increment or PLL error in radians. |
| `_x`, `_y`, `_n` | For mixing, input/output samples and block length; in `vcodirect_frequency`, `_n/_m` specifies a fraction of sample rate. |
| `_s`, `_c` | Destinations for the sine and cosine of the current phase. |
| `_bw`, `_type` | PLL bandwidth and NCO type. |

- [`audio.dsp\nco_crcf_adjust_frequency`](../../docs/core_catalog/bindings/audio.lm2#L17310)

  Adjust frequency of nco object by a step size in radians per sample

  **Call shape [`nco_crcf_adjust_frequency`](../../docs/core_catalog/bindings/audio.lm2#L17310):**

  ```lm2
  audio.dsp\liquid_dsp\nco_crcf_adjust_frequency(input__q input__step)
  ```

  **C implementation:** [nco.proto.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-302)

  Source: [liquid.h:9902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9902) · [LMX adapter: audio.lm2:17302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17302) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17302)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4010f8e8c451c456).

  <a id="reading-method-capi_4010f8e8c451c456"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\nco_crcf_adjust_phase`](../../docs/core_catalog/bindings/audio.lm2#L17266)

  Adjust phase of nco object by a step of \(\Delta \phi\) radians

  **Call shape [`nco_crcf_adjust_phase`](../../docs/core_catalog/bindings/audio.lm2#L17266):**

  ```lm2
  audio.dsp\liquid_dsp\nco_crcf_adjust_phase(input__q input__dphi)
  ```

  **C implementation:** [nco.proto.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-326)

  Source: [liquid.h:9917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9917) · [LMX adapter: audio.lm2:17258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17258) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17258)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ac6ef58d711f0fb9).

  <a id="reading-method-capi_ac6ef58d711f0fb9"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\nco_crcf_cexpf`](../../docs/core_catalog/bindings/audio.lm2#L17388)

  Compute complex exponential output given internal phase

  **Call shape [`nco_crcf_cexpf`](../../docs/core_catalog/bindings/audio.lm2#L17388):**

  ```lm2
  audio.dsp\liquid_dsp\nco_crcf_cexpf(input__q input__y)
  ```

  **C implementation:** [nco.proto.c:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-520)

  Source: [liquid.h:9956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9956) · [LMX adapter: audio.lm2:17380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17380) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17380)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fa653f01b8113871).

  <a id="reading-method-capi_fa653f01b8113871"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\nco_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27341)

  Copy object including all internal objects and state

  **Call shape [`nco_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27341):**

  ```lm2
  audio.dsp\liquid_dsp\nco_crcf_copy(input__q)
  ```

  **C implementation:** [nco.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-177)

  Source: [liquid.h:9880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9880) · [LMX adapter: audio.lm2:27334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27334) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:27334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27334)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e2b1f4bb1c02955f).

  <a id="reading-method-capi_e2b1f4bb1c02955f"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\nco_crcf_cos`](../../docs/core_catalog/bindings/audio.lm2#L27352)

  Compute cosine output given internal phase

  **Call shape [`nco_crcf_cos`](../../docs/core_catalog/bindings/audio.lm2#L27352):**

  ```lm2
  audio.dsp\liquid_dsp\nco_crcf_cos(input__q)
  ```

  **C implementation:** [nco.proto.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-469)

  Source: [liquid.h:9945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9945) · [LMX adapter: audio.lm2:27345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27345) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:27345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27345)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cb51f836f0a7b936).

  <a id="reading-method-capi_cb51f836f0a7b936"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\nco_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L9626)

  Create nco object with either fixed-point or floating-point phase

  **Call shape [`nco_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L9626):**

  ```lm2
  audio.dsp\liquid_dsp\nco_crcf_create(input__type)
  ```

  **C implementation:** [nco.proto.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-98)

  Source: [liquid.h:9876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9876) · [LMX adapter: audio.lm2:9620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9620) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:9620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9620)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2cdf380984b5b252).

  <a id="reading-method-capi_2cdf380984b5b252"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\nco_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27384)

  Destroy nco object, freeing all internally allocated memory

  **Call shape [`nco_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27384):**

  ```lm2
  audio.dsp\liquid_dsp\nco_crcf_destroy(input__q)
  ```

  **C implementation:** [nco.proto.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-205)

  Source: [liquid.h:9883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9883) · [LMX adapter: audio.lm2:27377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27377) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:27377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27377)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1e4b58c10cd74213).

  <a id="reading-method-capi_1e4b58c10cd74213"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\nco_crcf_get_frequency`](../../docs/core_catalog/bindings/audio.lm2#L27359)

  Get frequency of nco object in radians per sample

  **Call shape [`nco_crcf_get_frequency`](../../docs/core_catalog/bindings/audio.lm2#L27359):**

  ```lm2
  audio.dsp\liquid_dsp\nco_crcf_get_frequency(input__q)
  ```

  **C implementation:** [nco.proto.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-361)

  Source: [liquid.h:9893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9893) · [LMX adapter: audio.lm2:27345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27345) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:27345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27345)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a3e718ea2fe799b2).

  <a id="reading-method-capi_a3e718ea2fe799b2"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\nco_crcf_get_phase`](../../docs/core_catalog/bindings/audio.lm2#L27366)

  Get phase of nco object in radians

  **Call shape [`nco_crcf_get_phase`](../../docs/core_catalog/bindings/audio.lm2#L27366):**

  ```lm2
  audio.dsp\liquid_dsp\nco_crcf_get_phase(input__q)
  ```

  **C implementation:** [nco.proto.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-351)

  Source: [liquid.h:9908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9908) · [LMX adapter: audio.lm2:27345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27345) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:27345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27345)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_897618694965e4d4).

  <a id="reading-method-capi_897618694965e4d4"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\nco_crcf_get_vcodirect_frequency`](../../docs/core_catalog/bindings/audio.lm2#L17375)

  Get frequency of nco object as fraction of sample rate (n/m)

  **Call shape [`nco_crcf_get_vcodirect_frequency`](../../docs/core_catalog/bindings/audio.lm2#L17375):**

  ```lm2
  audio.dsp\liquid_dsp\nco_crcf_get_vcodirect_frequency(input__q input__n input__m)
  ```

  **C implementation:** [nco.proto.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-372)

  Source: [liquid.h:9923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9923) · [LMX adapter: audio.lm2:17366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17366) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17366)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_27587cacfa802ec4).

  <a id="reading-method-capi_27587cacfa802ec4"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\nco_crcf_mix_block_down`](../../docs/core_catalog/bindings/audio.lm2#L17405)

  Rotate input vector down by NCO angle (stepping) Note that this *does* adjust the internal phase as the signal steps through each input sample.

  **Call shape [`nco_crcf_mix_block_down`](../../docs/core_catalog/bindings/audio.lm2#L17405):**

  ```lm2
  audio.dsp\liquid_dsp\nco_crcf_mix_block_down(input__q input__x input__y input__n)
  ```

  **C implementation:** [nco.proto.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-656)

  Source: [liquid.h:10006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10006) · [LMX adapter: audio.lm2:17393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17393) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17393)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cb57942dc90471f8).

  <a id="reading-method-capi_cb57942dc90471f8"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\nco_crcf_mix_block_up`](../../docs/core_catalog/bindings/audio.lm2#L17415)

  Rotate input vector up by NCO angle (stepping) Note that this *does* adjust the internal phase as the signal steps through each input sample.

  **Call shape [`nco_crcf_mix_block_up`](../../docs/core_catalog/bindings/audio.lm2#L17415):**

  ```lm2
  audio.dsp\liquid_dsp\nco_crcf_mix_block_up(input__q input__x input__y input__n)
  ```

  **C implementation:** [nco.proto.c:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-617)

  Source: [liquid.h:9994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9994) · [LMX adapter: audio.lm2:17393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17393) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17393)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7e10d1ce50114d40).

  <a id="reading-method-capi_7e10d1ce50114d40"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\nco_crcf_mix_down`](../../docs/core_catalog/bindings/audio.lm2#L17339)

  Rotate input sample down by nco angle. Note that this does not adjust the internal phase or frequency.

  **Call shape [`nco_crcf_mix_down`](../../docs/core_catalog/bindings/audio.lm2#L17339):**

  ```lm2
  audio.dsp\liquid_dsp\nco_crcf_mix_down(input__q input__x input__y)
  ```

  **C implementation:** [nco.proto.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-596)

  Source: [liquid.h:9985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9985) · [LMX adapter: audio.lm2:17329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17329) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17329)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bec9da87d1798685).

  <a id="reading-method-capi_bec9da87d1798685"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\nco_crcf_mix_up`](../../docs/core_catalog/bindings/audio.lm2#L17347)

  Rotate input sample up by nco angle. Note that this does not adjust the internal phase or frequency.

  **Call shape [`nco_crcf_mix_up`](../../docs/core_catalog/bindings/audio.lm2#L17347):**

  ```lm2
  audio.dsp\liquid_dsp\nco_crcf_mix_up(input__q input__x input__y)
  ```

  **C implementation:** [nco.proto.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-579)

  Source: [liquid.h:9976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9976) · [LMX adapter: audio.lm2:17329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17329) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17329)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a8fb1683cf4a1e4c).

  <a id="reading-method-capi_a8fb1683cf4a1e4c"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\nco_crcf_pll_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L17254)

  Set bandwidth of internal phase-locked loop

  **Call shape [`nco_crcf_pll_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L17254):**

  ```lm2
  audio.dsp\liquid_dsp\nco_crcf_pll_set_bandwidth(input__q input__bw)
  ```

  <a id="worked-capi_7530c861ac4d0567"></a>
  **LMX example · `nco_crcf_pll_set_bandwidth`**

  Compare the result of `nco_crcf_pll_set_bandwidth` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := audio.dsp\liquid_dsp\nco_crcf_pll_set_bandwidth(_q _bw)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [nco.proto.c:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-539)

  Source: [liquid.h:9962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9962) · [LMX adapter: audio.lm2:17246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17246) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17246)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7530c861ac4d0567).

  <a id="reading-method-capi_7530c861ac4d0567"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\nco_crcf_pll_step`](../../docs/core_catalog/bindings/audio.lm2#L17274)

  Step internal phase-locked loop given input phase error, adjusting internal phase and frequency proportional to coefficients defined by internal PLL bandwidth

  **Call shape [`nco_crcf_pll_step`](../../docs/core_catalog/bindings/audio.lm2#L17274):**

  ```lm2
  audio.dsp\liquid_dsp\nco_crcf_pll_step(input__q input__dphi)
  ```

  **C implementation:** [nco.proto.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-554)

  Source: [liquid.h:9968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9968) · [LMX adapter: audio.lm2:17258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17258) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17258)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_de8ecb6301b620ef).

  <a id="reading-method-capi_de8ecb6301b620ef"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\nco_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L27391)

  Print nco object internals to stdout

  **Call shape [`nco_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L27391):**

  ```lm2
  audio.dsp\liquid_dsp\nco_crcf_print(input__q)
  ```

  **C implementation:** [nco.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-230)

  Source: [liquid.h:9886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9886) · [LMX adapter: audio.lm2:27377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27377) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:27377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27377)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_123c197e5b041b5f).

  <a id="reading-method-capi_123c197e5b041b5f"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\nco_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27398)

  Set phase/frequency to zero and reset the phase-locked loop filter state

  **Call shape [`nco_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27398):**

  ```lm2
  audio.dsp\liquid_dsp\nco_crcf_reset(input__q)
  ```

  **C implementation:** [nco.proto.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-269)

  Source: [liquid.h:9889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9889) · [LMX adapter: audio.lm2:27377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27377) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:27377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27377)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5e022edbff768880).

  <a id="reading-method-capi_5e022edbff768880"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\nco_crcf_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L17286)

  Set frequency of nco object in radians per sample

  **Call shape [`nco_crcf_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L17286):**

  ```lm2
  audio.dsp\liquid_dsp\nco_crcf_set_frequency(input__q input__dtheta)
  ```

  **C implementation:** [nco.proto.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-290)

  Source: [liquid.h:9896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9896) · [LMX adapter: audio.lm2:17278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17278) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17278)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f1912c654488865d).

  <a id="reading-method-capi_f1912c654488865d"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\nco_crcf_set_phase`](../../docs/core_catalog/bindings/audio.lm2#L17298)

  Set phase of nco object in radians

  **Call shape [`nco_crcf_set_phase`](../../docs/core_catalog/bindings/audio.lm2#L17298):**

  ```lm2
  audio.dsp\liquid_dsp\nco_crcf_set_phase(input__q input__phi)
  ```

  **C implementation:** [nco.proto.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-314)

  Source: [liquid.h:9911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9911) · [LMX adapter: audio.lm2:17290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17290) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17290)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3135db85870c62b4).

  <a id="reading-method-capi_3135db85870c62b4"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\nco_crcf_set_vcodirect_frequency`](../../docs/core_catalog/bindings/audio.lm2#L17324)

  Set frequency of nco object as fraction of sample rate (n/m)

  **Call shape [`nco_crcf_set_vcodirect_frequency`](../../docs/core_catalog/bindings/audio.lm2#L17324):**

  ```lm2
  audio.dsp\liquid_dsp\nco_crcf_set_vcodirect_frequency(input__q input__n input__m)
  ```

  **C implementation:** [nco.proto.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-387)

  Source: [liquid.h:9931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9931) · [LMX adapter: audio.lm2:17315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17315) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17315)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c8aaea2d42896f2e).

  <a id="reading-method-capi_c8aaea2d42896f2e"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\nco_crcf_sin`](../../docs/core_catalog/bindings/audio.lm2#L27373)

  Compute sine output given internal phase

  **Call shape [`nco_crcf_sin`](../../docs/core_catalog/bindings/audio.lm2#L27373):**

  ```lm2
  audio.dsp\liquid_dsp\nco_crcf_sin(input__q)
  ```

  **C implementation:** [nco.proto.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-451)

  Source: [liquid.h:9942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9942) · [LMX adapter: audio.lm2:27345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27345) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:27345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27345)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c891eabcb7292a43).

  <a id="reading-method-capi_c891eabcb7292a43"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\nco_crcf_sincos`](../../docs/core_catalog/bindings/audio.lm2#L17361)

  Compute sine and cosine outputs given internal phase

  **Call shape [`nco_crcf_sincos`](../../docs/core_catalog/bindings/audio.lm2#L17361):**

  ```lm2
  audio.dsp\liquid_dsp\nco_crcf_sincos(input__q input__s input__c)
  ```

  **C implementation:** [nco.proto.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-492)

  Source: [liquid.h:9948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9948) · [LMX adapter: audio.lm2:17352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17352) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17352)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e17837d3a214d2ad).

  <a id="reading-method-capi_e17837d3a214d2ad"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\nco_crcf_step`](../../docs/core_catalog/bindings/audio.lm2#L27405)

  Increment phase by internal phase step (frequency)

  **Call shape [`nco_crcf_step`](../../docs/core_catalog/bindings/audio.lm2#L27405):**

  ```lm2
  audio.dsp\liquid_dsp\nco_crcf_step(input__q)
  ```

  **C implementation:** [nco.proto.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-338)

  Source: [liquid.h:9939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9939) · [LMX adapter: audio.lm2:27377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27377) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:27377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27377)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8d09866838d0fe32).

  <a id="reading-method-capi_8d09866838d0fe32"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

<a id="family-dsp-polynomial"></a>
### Polynomials

Write coefficients in ascending powers. For x² − 1 use `[-1 0 1]`. The zero keeps the place of the missing linear term. Include it when passing the number of coefficients in `count`.

Even real coefficients can yield complex roots. For a polynomial of degree n, reserve room for n complex values in `roots`. Choose one of the four methods by coefficient type and precision. They share a C99 implementation of the Durand–Kerner method. Repeated or closely spaced roots can prevent convergence. A nonzero return code leaves the output array unchanged.

- [`audio.dsp\liquid_dsp\poly_findroots_durandkerner`](../../docs/core_catalog/bindings/typed/audio.lm2#L11)

  Finds complex roots by the Durand–Kerner method. For real coefficients of type `double`, supply `double_complex` output storage. Read the roots on a zero status.

  **Call shape [`poly_findroots_durandkerner`](../../docs/core_catalog/bindings/typed/audio.lm2#L11):**

  ```lm2
  audio.dsp\liquid_dsp\poly_findroots_durandkerner(input_coefficients input_count input_roots)
  ```

  <a id="worked-capi_171fdad98ae31e9c"></a>
  **LMX example · `poly_findroots_durandkerner`**

  Find both roots of x² − 1. Start with the constant term and keep the zero coefficient of x.

  ```lm2
  coefficients :[]double [-1.0, 0.0, 1.0]
  roots :[2]double_complex
  count :uint 3
  status :int audio.dsp\liquid_dsp\poly_findroots_durandkerner(coefficients, count, roots)
  ```

  Pass both arrays by name to the `@[]...` formals, without copying. On status 0, `roots` contains approximately −1 and 1, in either order.

  **C implementation** [roots.h:132 (lmx_poly_findroots_durandkerner)](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Froots.h&lang=en#line-132) · [LMX adapter: audio.lm2:6](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Faudio.lm2&lang=en#line-6)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_171fdad98ae31e9c).

  <a id="reading-method-capi_171fdad98ae31e9c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_dsp\polyc_findroots_durandkerner`](../../docs/core_catalog/bindings/typed/audio.lm2#L29)

  Finds complex roots by the Durand–Kerner method. For complex coefficients of type `double_complex`, supply `double_complex` output storage. Read the roots on a zero status.

  **Call shape [`polyc_findroots_durandkerner`](../../docs/core_catalog/bindings/typed/audio.lm2#L29):**

  ```lm2
  audio.dsp\liquid_dsp\polyc_findroots_durandkerner(input_coefficients input_count input_roots)
  ```

  <a id="worked-capi_0f32d2228a61ca86"></a>
  **LMX example · `polyc_findroots_durandkerner`**

  Let the `[]double_complex` array `coefficients` contain −i and 1. These are the coefficients of x − i.

  ```lm2
  roots :[1]double_complex
  count :uint 2
  int:
      status := audio.dsp\liquid_dsp\polyc_findroots_durandkerner(coefficients, count, roots)
      solved := status = 0
  ```

  A linear equation has one root. When `solved` is 1, `roots[0]` contains i.

  **C implementation** [roots.h:134 (lmx_polyc_findroots_durandkerner)](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Froots.h&lang=en#line-134) · [LMX adapter: audio.lm2:24](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Faudio.lm2&lang=en#line-24)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0f32d2228a61ca86).

  <a id="reading-method-capi_0f32d2228a61ca86"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_dsp\polycf_findroots_durandkerner`](../../docs/core_catalog/bindings/typed/audio.lm2#L38)

  Finds complex roots by the Durand–Kerner method. For complex coefficients of type `float_complex`, supply `float_complex` output storage. Read the roots on a zero status.

  **Call shape [`polycf_findroots_durandkerner`](../../docs/core_catalog/bindings/typed/audio.lm2#L38):**

  ```lm2
  audio.dsp\liquid_dsp\polycf_findroots_durandkerner(input_coefficients input_count input_roots)
  ```

  <a id="worked-capi_c58b131823cdf0ca"></a>
  **LMX example · `polycf_findroots_durandkerner`**

  The `[]float_complex` array `coefficients` contains −2 − i, 2 − 2i and i. Pass the array to the solver, preserving this coefficient order.

  ```lm2
  roots :[2]float_complex
  count :uint 3
  status :int audio.dsp\liquid_dsp\polycf_findroots_durandkerner(coefficients, count, roots)
  ```

  On status 0 the roots are close to i and 2 + i. Expand i(x − i)(x − 2 − i) to check the coefficients.

  **C implementation** [roots.h:135 (lmx_polycf_findroots_durandkerner)](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Froots.h&lang=en#line-135) · [LMX adapter: audio.lm2:33](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Faudio.lm2&lang=en#line-33)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c58b131823cdf0ca).

  <a id="reading-method-capi_c58b131823cdf0ca"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_dsp\polyf_findroots_durandkerner`](../../docs/core_catalog/bindings/typed/audio.lm2#L20)

  Finds complex roots by the Durand–Kerner method. For real coefficients of type `float`, supply `float_complex` output storage. Read the roots on a zero status.

  **Call shape [`polyf_findroots_durandkerner`](../../docs/core_catalog/bindings/typed/audio.lm2#L20):**

  ```lm2
  audio.dsp\liquid_dsp\polyf_findroots_durandkerner(input_coefficients input_count input_roots)
  ```

  <a id="worked-capi_7f4dcfac3dc36578"></a>
  **LMX example · `polyf_findroots_durandkerner`**

  Solve x² − 5x + 6 = 0 in single precision. The count of 3 includes every coefficient.

  ```lm2
  coefficients :[]float [6.0, -5.0, 1.0]
  roots :[2]float_complex
  count :uint 3
  status :int audio.dsp\liquid_dsp\polyf_findroots_durandkerner(coefficients, count, roots)
  ```

  On status 0 the two roots are close to 2 and 3. Their sum of 5 and product of 6 agree with the coefficients.

  **C implementation** [roots.h:133 (lmx_polyf_findroots_durandkerner)](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Froots.h&lang=en#line-133) · [LMX adapter: audio.lm2:15](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Faudio.lm2&lang=en#line-15)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7f4dcfac3dc36578).

  <a id="reading-method-capi_7f4dcfac3dc36578"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

<a id="family-dsp-symstream"></a>
### Modulated symbol streams

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_ftype`, `_k`, `_m`, `_beta` | Prototype type; for pulse-shaping filters, `_k` is samples per symbol, `_m` delay in symbols, `_beta` roll-off, and `_dt`/`_mu` a fractional-sample offset. |
| `_ms` | Modulation scheme for generated symbols. |
| `_gain` | Linear output-sample gain. |
| `_bw` | Normalized signal bandwidth for `symstreamr`. |
| `_buf`, `_buf_len` | Output buffer and number of complex samples to write. |

- [`audio.dsp\symstreamcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29806)

  Copy object recursively including all internal objects and state

  **Call shape [`symstreamcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29806):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamcf_copy(input__q)
  ```

  **C implementation:** [symstream.proto.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-103)

  Source: [liquid.h:7342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7342) · [LMX adapter: audio.lm2:29800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29800) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29800)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_701751f6fdf59885).

  <a id="reading-method-capi_701751f6fdf59885"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamcf_create`](../../docs/core_catalog/bindings/audio.lm2#L27536)

  Create symstream object with default parameters. This is equivalent to invoking the create_linear() method with _ftype=LIQUID_FIRFILT_ARKAISER, _k=2, _m=7, _beta=0.3, and with _ms=LIQUID_MODEM_QPSK

  **Call shape [`symstreamcf_create`](../../docs/core_catalog/bindings/audio.lm2#L27536):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamcf_create()
  ```

  **C implementation:** [symstream.proto.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-46)

  Source: [liquid.h:7324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7324) · [LMX adapter: audio.lm2:27529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27529) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:27529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27529)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e9f0181235feda25).

  <a id="reading-method-capi_e9f0181235feda25"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamcf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L15986)

  Create symstream object with linear modulation

  **Call shape [`symstreamcf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L15986):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamcf_create_linear(input__ftype input__k input__m input__beta input__ms)
  ```

  **C implementation:** [symstream.proto.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-61)

  Source: [liquid.h:7330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7330) · [LMX adapter: audio.lm2:15973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15973) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:15973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15973)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1b390c3189b58733).

  <a id="reading-method-capi_1b390c3189b58733"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29838)

  Destroy symstream object, freeing all internal memory

  **Call shape [`symstreamcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29838):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamcf_destroy(input__q)
  ```

  **C implementation:** [symstream.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-124)

  Source: [liquid.h:7345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7345) · [LMX adapter: audio.lm2:29832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29832) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29832)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_10afbf820470c5a6).

  <a id="reading-method-capi_10afbf820470c5a6"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamcf_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L29816)

  Get internal filter excess bandwidth factor

  **Call shape [`symstreamcf_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L29816):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamcf_get_beta(input__q)
  ```

  **C implementation:** [symstream.proto.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-180)

  Source: [liquid.h:7368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7368) · [LMX adapter: audio.lm2:29810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29810) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29810)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_db8b84053d6c0576).

  <a id="reading-method-capi_db8b84053d6c0576"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29872)

  Get delay in samples

  **Call shape [`symstreamcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29872):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamcf_get_delay(input__q)
  ```

  **C implementation:** [symstream.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-215)

  Source: [liquid.h:7381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7381) · [LMX adapter: audio.lm2:29866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29866) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29866)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d2bbd7a9e1610559).

  <a id="reading-method-capi_d2bbd7a9e1610559"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamcf_get_ftype`](../../docs/core_catalog/bindings/audio.lm2#L29844)

  Get internal filter type

  **Call shape [`symstreamcf_get_ftype`](../../docs/core_catalog/bindings/audio.lm2#L29844):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamcf_get_ftype(input__q)
  ```

  **C implementation:** [symstream.proto.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-162)

  Source: [liquid.h:7359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7359) · [LMX adapter: audio.lm2:29832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29832) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29832)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_24226fb48f568cfc).

  <a id="reading-method-capi_24226fb48f568cfc"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamcf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L29822)

  Get internal linear gain (before interpolation)

  **Call shape [`symstreamcf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L29822):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamcf_get_gain(input__q)
  ```

  **C implementation:** [symstream.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-209)

  Source: [liquid.h:7378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7378) · [LMX adapter: audio.lm2:29810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29810) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29810)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_19c7fe38c5c54e1a).

  <a id="reading-method-capi_19c7fe38c5c54e1a"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamcf_get_k`](../../docs/core_catalog/bindings/audio.lm2#L29828)

  Get internal samples per symbol

  **Call shape [`symstreamcf_get_k`](../../docs/core_catalog/bindings/audio.lm2#L29828):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamcf_get_k(input__q)
  ```

  **C implementation:** [symstream.proto.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-168)

  Source: [liquid.h:7362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7362) · [LMX adapter: audio.lm2:29810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29810) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29810)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1274b114570822b9).

  <a id="reading-method-capi_1274b114570822b9"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L29878)

  Get internal filter semi-length

  **Call shape [`symstreamcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L29878):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamcf_get_m(input__q)
  ```

  **C implementation:** [symstream.proto.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-174)

  Source: [liquid.h:7365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7365) · [LMX adapter: audio.lm2:29866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29866) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29866)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_20d8d88aa95867ce).

  <a id="reading-method-capi_20d8d88aa95867ce"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29888)

  Get number of samples generated by the object so far _return : number of time-domain samples generated

  **Call shape [`symstreamcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29888):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamcf_get_num_samples_total(input__q)
  ```

  <a id="worked-capi_767a8907903e1bea"></a>
  **LMX example · `symstreamcf_get_num_samples_total`**

  Compare the result of `symstreamcf_get_num_samples_total` with a threshold of 16, including the boundary.

  ```lm2
  measured :ulonglong audio.dsp\liquid_dsp\symstreamcf_get_num_samples_total(_q)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [symstream.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-221)

  Source: [liquid.h:7384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7384) · [LMX adapter: audio.lm2:29882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29882) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29882)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_767a8907903e1bea).

  <a id="reading-method-capi_767a8907903e1bea"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamcf_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L29850)

  Get internal linear modulation scheme

  **Call shape [`symstreamcf_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L29850):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamcf_get_scheme(input__q)
  ```

  **C implementation:** [symstream.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-195)

  Source: [liquid.h:7371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7371) · [LMX adapter: audio.lm2:29832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29832) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29832)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_362a77eaeac254eb).

  <a id="reading-method-capi_362a77eaeac254eb"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29856)

  Print symstream object's parameters

  **Call shape [`symstreamcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29856):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamcf_print(input__q)
  ```

  **C implementation:** [symstream.proto.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-138)

  Source: [liquid.h:7348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7348) · [LMX adapter: audio.lm2:29832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29832) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29832)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_51bd3119bb74d3c6).

  <a id="reading-method-capi_51bd3119bb74d3c6"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29862)

  Reset symstream internal state

  **Call shape [`symstreamcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29862):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamcf_reset(input__q)
  ```

  **C implementation:** [symstream.proto.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-151)

  Source: [liquid.h:7351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7351) · [LMX adapter: audio.lm2:29832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29832) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29832)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d45aa8364e0f5714).

  <a id="reading-method-capi_d45aa8364e0f5714"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamcf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L23736)

  Set internal linear gain (before interpolation)

  **Call shape [`symstreamcf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L23736):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamcf_set_gain(input__q input__gain)
  ```

  **C implementation:** [symstream.proto.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-201)

  Source: [liquid.h:7374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7374) · [LMX adapter: audio.lm2:23728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23728) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:23728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23728)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3b59be4ef985f1b7).

  <a id="reading-method-capi_3b59be4ef985f1b7"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamcf_set_scheme`](../../docs/core_catalog/bindings/audio.lm2#L23749)

  Set internal linear modulation scheme, leaving the filter parameters (interpolator) unmodified

  **Call shape [`symstreamcf_set_scheme`](../../docs/core_catalog/bindings/audio.lm2#L23749):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamcf_set_scheme(input__q input__ms)
  ```

  **C implementation:** [symstream.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-187)

  Source: [liquid.h:7354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7354) · [LMX adapter: audio.lm2:23741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23741) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:23741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23741)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_72e31678aa5c3b4a).

  <a id="reading-method-capi_72e31678aa5c3b4a"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamcf_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L23764)

  Write block of samples to output buffer

  **Call shape [`symstreamcf_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L23764):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamcf_write_samples(input__q input__buf input__buf_len)
  ```

  **C implementation:** [symstream.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-248)

  Source: [liquid.h:7389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7389) · [LMX adapter: audio.lm2:23754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23754) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:23754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23754)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0d8cdc730ed9e88f).

  <a id="reading-method-capi_0d8cdc730ed9e88f"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamrcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29899)

  Copy object recursively including all internal objects and state

  **Call shape [`symstreamrcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29899):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamrcf_copy(input__q)
  ```

  **C implementation:** [symstreamr.proto.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-92)

  Source: [liquid.h:7427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7427) · [LMX adapter: audio.lm2:29893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29893) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29893)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2edb1fe27832901d).

  <a id="reading-method-capi_2edb1fe27832901d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamrcf_create`](../../docs/core_catalog/bindings/audio.lm2#L27546)

  Create symstream object with default parameters. This is equivalent to invoking the create_linear() method with _ftype=LIQUID_FIRFILT_ARKAISER, _k=2, _m=7, _beta=0.3, and with _ms=LIQUID_MODEM_QPSK

  **Call shape [`symstreamrcf_create`](../../docs/core_catalog/bindings/audio.lm2#L27546):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamrcf_create()
  ```

  **C implementation:** [symstreamr.proto.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-41)

  Source: [liquid.h:7409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7409) · [LMX adapter: audio.lm2:27539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27539) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:27539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27539)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_73777ff2543c7dcd).

  <a id="reading-method-capi_73777ff2543c7dcd"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamrcf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L15671)

  Create symstream object with linear modulation

  **Call shape [`symstreamrcf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L15671):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamrcf_create_linear(input__ftype input__bw input__m input__beta input__ms)
  ```

  **C implementation:** [symstreamr.proto.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-56)

  Source: [liquid.h:7415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7415) · [LMX adapter: audio.lm2:15657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15657) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:15657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15657)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_522ce1924bd4ec81).

  <a id="reading-method-capi_522ce1924bd4ec81"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamrcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29937)

  Destroy symstream object, freeing all internal memory

  **Call shape [`symstreamrcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29937):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamrcf_destroy(input__q)
  ```

  **C implementation:** [symstreamr.proto.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-113)

  Source: [liquid.h:7430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7430) · [LMX adapter: audio.lm2:29931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29931) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29931)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_46a59b45cbe2cf6d).

  <a id="reading-method-capi_46a59b45cbe2cf6d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamrcf_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L29909)

  Get internal filter excess bandwidth factor

  **Call shape [`symstreamrcf_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L29909):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamrcf_get_beta(input__q)
  ```

  **C implementation:** [symstreamr.proto.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-171)

  Source: [liquid.h:7448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7448) · [LMX adapter: audio.lm2:29903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29903) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29903)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_137e50ac3234c8de).

  <a id="reading-method-capi_137e50ac3234c8de"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamrcf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L29915)

  Get internal signal bandwidth (symbol rate)

  **Call shape [`symstreamrcf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L29915):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamrcf_get_bw(input__q)
  ```

  **C implementation:** [symstreamr.proto.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-159)

  Source: [liquid.h:7442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7442) · [LMX adapter: audio.lm2:29903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29903) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29903)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d4679293e15c875).

  <a id="reading-method-capi_3d4679293e15c875"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamrcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29921)

  Get delay in samples

  **Call shape [`symstreamrcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29921):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamrcf_get_delay(input__q)
  ```

  **C implementation:** [symstreamr.proto.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-204)

  Source: [liquid.h:7466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7466) · [LMX adapter: audio.lm2:29903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29903) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29903)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9e8dadc5951b2d36).

  <a id="reading-method-capi_9e8dadc5951b2d36"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamrcf_get_ftype`](../../docs/core_catalog/bindings/audio.lm2#L29943)

  Get internal filter type

  **Call shape [`symstreamrcf_get_ftype`](../../docs/core_catalog/bindings/audio.lm2#L29943):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamrcf_get_ftype(input__q)
  ```

  **C implementation:** [symstreamr.proto.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-153)

  Source: [liquid.h:7439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7439) · [LMX adapter: audio.lm2:29931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29931) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29931)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e2427cdac96173b9).

  <a id="reading-method-capi_e2427cdac96173b9"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamrcf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L29927)

  Get internal linear gain (before interpolation)

  **Call shape [`symstreamrcf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L29927):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamrcf_get_gain(input__q)
  ```

  **C implementation:** [symstreamr.proto.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-198)

  Source: [liquid.h:7463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7463) · [LMX adapter: audio.lm2:29903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29903) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29903)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_869ca21f4c826d44).

  <a id="reading-method-capi_869ca21f4c826d44"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamrcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L29971)

  Get internal filter semi-length

  **Call shape [`symstreamrcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L29971):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamrcf_get_m(input__q)
  ```

  **C implementation:** [symstreamr.proto.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-165)

  Source: [liquid.h:7445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7445) · [LMX adapter: audio.lm2:29965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29965) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29965)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1bd8e93c2e4f70f5).

  <a id="reading-method-capi_1bd8e93c2e4f70f5"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamrcf_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L29949)

  Get internal linear modulation scheme

  **Call shape [`symstreamrcf_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L29949):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamrcf_get_scheme(input__q)
  ```

  **C implementation:** [symstreamr.proto.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-185)

  Source: [liquid.h:7456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7456) · [LMX adapter: audio.lm2:29931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29931) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29931)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2049ed69f5c50861).

  <a id="reading-method-capi_2049ed69f5c50861"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamrcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29955)

  Print symstream object's parameters

  **Call shape [`symstreamrcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29955):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamrcf_print(input__q)
  ```

  **C implementation:** [symstreamr.proto.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-128)

  Source: [liquid.h:7433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7433) · [LMX adapter: audio.lm2:29931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29931) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29931)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3a06c655249c5b9f).

  <a id="reading-method-capi_3a06c655249c5b9f"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamrcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29961)

  Reset symstream internal state

  **Call shape [`symstreamrcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29961):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamrcf_reset(input__q)
  ```

  **C implementation:** [symstreamr.proto.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-142)

  Source: [liquid.h:7436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7436) · [LMX adapter: audio.lm2:29931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29931) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29931)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9a07b5be203f251e).

  <a id="reading-method-capi_9a07b5be203f251e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamrcf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L23777)

  Set internal linear gain (before interpolation)

  **Call shape [`symstreamrcf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L23777):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamrcf_set_gain(input__q input__gain)
  ```

  **C implementation:** [symstreamr.proto.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-191)

  Source: [liquid.h:7459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7459) · [LMX adapter: audio.lm2:23769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23769) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:23769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23769)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5675237609e7c384).

  <a id="reading-method-capi_5675237609e7c384"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamrcf_set_scheme`](../../docs/core_catalog/bindings/audio.lm2#L23790)

  Set internal linear modulation scheme, leaving the filter parameters (interpolator) unmodified

  **Call shape [`symstreamrcf_set_scheme`](../../docs/core_catalog/bindings/audio.lm2#L23790):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamrcf_set_scheme(input__q input__ms)
  ```

  **C implementation:** [symstreamr.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-178)

  Source: [liquid.h:7451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7451) · [LMX adapter: audio.lm2:23782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23782) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:23782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23782)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9989634be4979788).

  <a id="reading-method-capi_9989634be4979788"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\symstreamrcf_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L23805)

  Write block of samples to output buffer

  **Call shape [`symstreamrcf_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L23805):**

  ```lm2
  audio.dsp\liquid_dsp\symstreamrcf_write_samples(input__q input__buf input__buf_len)
  ```

  **C implementation:** [symstreamr.proto.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-238)

  Source: [liquid.h:7469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7469) · [LMX adapter: audio.lm2:23795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23795) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:23795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23795)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9d5c69800fb84077).

  <a id="reading-method-capi_9d5c69800fb84077"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

<a id="family-dsp-synth"></a>
### Frequency synthesis

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_f`, `_df` | Frequency and frequency adjustment in radians per sample. |
| `_phi`, `_dphi` | Phase and phase correction in radians. |
| `_table`, `_length` | Complex waveform table and its element count. |
| `_x`, `_y`, `_n` | Input `_x` and output `_y` samples; block forms process `_n` elements. |
| `_early`, `_punctual`, `_late`, `_bandwidth` | Tracking correlation points and loop bandwidth. |

- [`audio.dsp\synth_crcf_adjust_frequency`](../../docs/core_catalog/bindings/audio.lm2#L24058)

  **Call shape [`synth_crcf_adjust_frequency`](../../docs/core_catalog/bindings/audio.lm2#L24058):**

  ```lm2
  audio.dsp\liquid_dsp\synth_crcf_adjust_frequency(input__q input__df)
  ```

  **C implementation:** [synth.proto.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-101)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24051) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6505d5451ae96667).

  <a id="reading-method-capi_6505d5451ae96667"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\synth_crcf_adjust_phase`](../../docs/core_catalog/bindings/audio.lm2#L24069)

  **Call shape [`synth_crcf_adjust_phase`](../../docs/core_catalog/bindings/audio.lm2#L24069):**

  ```lm2
  audio.dsp\liquid_dsp\synth_crcf_adjust_phase(input__q input__dphi)
  ```

  **C implementation:** [synth.proto.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-113)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24062) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d430ba30ffd31bef).

  <a id="reading-method-capi_d430ba30ffd31bef"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\synth_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L18413)

  **Call shape [`synth_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L18413):**

  ```lm2
  audio.dsp\liquid_dsp\synth_crcf_create(input__table input__length)
  ```

  **C implementation:** [synth.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-55)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:18405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18405)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_076179db7ea01e3e).

  <a id="reading-method-capi_076179db7ea01e3e"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\synth_crcf_despread`](../../docs/core_catalog/bindings/audio.lm2#L24147)

  **Call shape [`synth_crcf_despread`](../../docs/core_catalog/bindings/audio.lm2#L24147):**

  ```lm2
  audio.dsp\liquid_dsp\synth_crcf_despread(input__q input__x input__y)
  ```

  **C implementation:** [synth.proto.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-238)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24137) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fd5becd9ec4b3dc3).

  <a id="reading-method-capi_fd5becd9ec4b3dc3"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\synth_crcf_despread_triple`](../../docs/core_catalog/bindings/audio.lm2#L24163)

  **Call shape [`synth_crcf_despread_triple`](../../docs/core_catalog/bindings/audio.lm2#L24163):**

  ```lm2
  audio.dsp\liquid_dsp\synth_crcf_despread_triple(input__q input__x input__early input__punctual input__late)
  ```

  **C implementation:** [synth.proto.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-255)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24152) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ebdda31db07f0285).

  <a id="reading-method-capi_ebdda31db07f0285"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\synth_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30295)

  **Call shape [`synth_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30295):**

  ```lm2
  audio.dsp\liquid_dsp\synth_crcf_destroy(input__q)
  ```

  **C implementation:** [synth.proto.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-74)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:30290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30290) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f98a2720dd3d80d1).

  <a id="reading-method-capi_f98a2720dd3d80d1"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\synth_crcf_get_current`](../../docs/core_catalog/bindings/audio.lm2#L30264)

  **Call shape [`synth_crcf_get_current`](../../docs/core_catalog/bindings/audio.lm2#L30264):**

  ```lm2
  audio.dsp\liquid_dsp\synth_crcf_get_current(input__q)
  ```

  **C implementation:** [synth.proto.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-143)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:30258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30258) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_81f2f42a862ae132).

  <a id="reading-method-capi_81f2f42a862ae132"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\synth_crcf_get_frequency`](../../docs/core_catalog/bindings/audio.lm2#L30248)

  get/set/adjust internal frequency/phase

  **Call shape [`synth_crcf_get_frequency`](../../docs/core_catalog/bindings/audio.lm2#L30248):**

  ```lm2
  audio.dsp\liquid_dsp\synth_crcf_get_frequency(input__q)
  ```

  **C implementation:** [synth.proto.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-133)

  Source: [liquid.h:10047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10047) · [LMX adapter: audio.lm2:30241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30241) · [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:30241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30241)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ff3696ede86c925d).

  <a id="reading-method-capi_ff3696ede86c925d"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\synth_crcf_get_half_next`](../../docs/core_catalog/bindings/audio.lm2#L30270)

  **Call shape [`synth_crcf_get_half_next`](../../docs/core_catalog/bindings/audio.lm2#L30270):**

  ```lm2
  audio.dsp\liquid_dsp\synth_crcf_get_half_next(input__q)
  ```

  **C implementation:** [synth.proto.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-153)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:30258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30258) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b37c87948e49c220).

  <a id="reading-method-capi_b37c87948e49c220"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\synth_crcf_get_half_previous`](../../docs/core_catalog/bindings/audio.lm2#L30276)

  **Call shape [`synth_crcf_get_half_previous`](../../docs/core_catalog/bindings/audio.lm2#L30276):**

  ```lm2
  audio.dsp\liquid_dsp\synth_crcf_get_half_previous(input__q)
  ```

  **C implementation:** [synth.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-148)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:30258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30258) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1eece961c44520a7).

  <a id="reading-method-capi_1eece961c44520a7"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\synth_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L30286)

  **Call shape [`synth_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L30286):**

  ```lm2
  audio.dsp\liquid_dsp\synth_crcf_get_length(input__q)
  ```

  <a id="worked-capi_9067c865a3a152a9"></a>
  **LMX example · `synth_crcf_get_length`**

  Compare the result of `synth_crcf_get_length` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\synth_crcf_get_length(_q)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [synth.proto.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-138)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:30280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30280) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9067c865a3a152a9).

  <a id="reading-method-capi_9067c865a3a152a9"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\synth_crcf_get_phase`](../../docs/core_catalog/bindings/audio.lm2#L30254)

  **Call shape [`synth_crcf_get_phase`](../../docs/core_catalog/bindings/audio.lm2#L30254):**

  ```lm2
  audio.dsp\liquid_dsp\synth_crcf_get_phase(input__q)
  ```

  **C implementation:** [synth.proto.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-127)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:30241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30241) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_27a0ce0b9ca2ba10).

  <a id="reading-method-capi_27a0ce0b9ca2ba10"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\synth_crcf_mix_block_down`](../../docs/core_catalog/bindings/audio.lm2#L24180)

  Rotate input vector down by SYNTH angle (stepping)

  **Call shape [`synth_crcf_mix_block_down`](../../docs/core_catalog/bindings/audio.lm2#L24180):**

  ```lm2
  audio.dsp\liquid_dsp\synth_crcf_mix_block_down(input__q input__x input__y input__n)
  ```

  **C implementation:** [synth.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-216)

  Source: [liquid.h:10078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10078) · [LMX adapter: audio.lm2:24168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24168) · [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24168)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d7878eeb8ba6441b).

  <a id="reading-method-capi_d7878eeb8ba6441b"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\synth_crcf_mix_block_up`](../../docs/core_catalog/bindings/audio.lm2#L24191)

  Rotate input vector up by SYNTH angle (stepping)

  **Call shape [`synth_crcf_mix_block_up`](../../docs/core_catalog/bindings/audio.lm2#L24191):**

  ```lm2
  audio.dsp\liquid_dsp\synth_crcf_mix_block_up(input__q input__x input__y input__n)
  ```

  **C implementation:** [synth.proto.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-204)

  Source: [liquid.h:10072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10072) · [LMX adapter: audio.lm2:24168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24168) · [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24168)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c40e3abe15a5c743).

  <a id="reading-method-capi_c40e3abe15a5c743"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\synth_crcf_mix_down`](../../docs/core_catalog/bindings/audio.lm2#L24114)

  Rotate input sample down by SYNTH angle (no stepping)

  **Call shape [`synth_crcf_mix_down`](../../docs/core_catalog/bindings/audio.lm2#L24114):**

  ```lm2
  audio.dsp\liquid_dsp\synth_crcf_mix_down(input__q input__x input__y)
  ```

  **C implementation:** [synth.proto.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-199)

  Source: [liquid.h:10069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10069) · [LMX adapter: audio.lm2:24103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24103) · [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24103)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4f807c8ebab2f204).

  <a id="reading-method-capi_4f807c8ebab2f204"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\synth_crcf_mix_up`](../../docs/core_catalog/bindings/audio.lm2#L24124)

  Rotate input sample up by SYNTH angle (no stepping)

  **Call shape [`synth_crcf_mix_up`](../../docs/core_catalog/bindings/audio.lm2#L24124):**

  ```lm2
  audio.dsp\liquid_dsp\synth_crcf_mix_up(input__q input__x input__y)
  ```

  **C implementation:** [synth.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-194)

  Source: [liquid.h:10066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10066) · [LMX adapter: audio.lm2:24103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24103) · [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24103)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_225c0c535132791e).

  <a id="reading-method-capi_225c0c535132791e"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\synth_crcf_pll_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L24047)

  pll : phase-locked loop

  **Call shape [`synth_crcf_pll_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L24047):**

  ```lm2
  audio.dsp\liquid_dsp\synth_crcf_pll_set_bandwidth(input__q input__bandwidth)
  ```

  **C implementation:** [synth.proto.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-166)

  Source: [liquid.h:10062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10062) · [LMX adapter: audio.lm2:24038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24038) · [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24038)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_be396e3e48fa6905).

  <a id="reading-method-capi_be396e3e48fa6905"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\synth_crcf_pll_step`](../../docs/core_catalog/bindings/audio.lm2#L24076)

  **Call shape [`synth_crcf_pll_step`](../../docs/core_catalog/bindings/audio.lm2#L24076):**

  ```lm2
  audio.dsp\liquid_dsp\synth_crcf_pll_step(input__q input__dphi)
  ```

  **C implementation:** [synth.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-178)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24062) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_991e2bef8720deb6).

  <a id="reading-method-capi_991e2bef8720deb6"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\synth_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30301)

  **Call shape [`synth_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30301):**

  ```lm2
  audio.dsp\liquid_dsp\synth_crcf_reset(input__q)
  ```

  **C implementation:** [synth.proto.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-84)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:30290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30290) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_139857a04cf68e35).

  <a id="reading-method-capi_139857a04cf68e35"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\synth_crcf_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L24087)

  **Call shape [`synth_crcf_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L24087):**

  ```lm2
  audio.dsp\liquid_dsp\synth_crcf_set_frequency(input__q input__f)
  ```

  **C implementation:** [synth.proto.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-96)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24080) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c79a49a7eeadea24).

  <a id="reading-method-capi_c79a49a7eeadea24"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\synth_crcf_set_phase`](../../docs/core_catalog/bindings/audio.lm2#L24098)

  **Call shape [`synth_crcf_set_phase`](../../docs/core_catalog/bindings/audio.lm2#L24098):**

  ```lm2
  audio.dsp\liquid_dsp\synth_crcf_set_phase(input__q input__phi)
  ```

  **C implementation:** [synth.proto.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-106)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24091) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_162f982009e03459).

  <a id="reading-method-capi_162f982009e03459"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\synth_crcf_spread`](../../docs/core_catalog/bindings/audio.lm2#L24132)

  **Call shape [`synth_crcf_spread`](../../docs/core_catalog/bindings/audio.lm2#L24132):**

  ```lm2
  audio.dsp\liquid_dsp\synth_crcf_spread(input__q input__x input__y)
  ```

  **C implementation:** [synth.proto.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-228)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24103) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5971fa78604f2cf1).

  <a id="reading-method-capi_5971fa78604f2cf1"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\synth_crcf_step`](../../docs/core_catalog/bindings/audio.lm2#L30307)

  **Call shape [`synth_crcf_step`](../../docs/core_catalog/bindings/audio.lm2#L30307):**

  ```lm2
  audio.dsp\liquid_dsp\synth_crcf_step(input__q)
  ```

  **C implementation:** [synth.proto.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-119)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:30290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30290) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c8affb4340ba1f03).

  <a id="reading-method-capi_c8affb4340ba1f03"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
