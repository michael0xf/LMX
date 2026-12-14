# Oscillators and signal generation

Oscillators and signal generation — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

An oscillator stores phase and frequency and produces the next sample or block. An NCO also mixes an input signal with its phase; stream generators assemble symbol sequences and multiple sources.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4720) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio\dsp\awgn`](../../docs/core_catalog/bindings/audio.lm2#L18985)

  **Call shape [`awgn`](../../docs/core_catalog/bindings/audio.lm2#L18985):**

  ```lm2
  audio\dsp\liquid_dsp\awgn(input__x input__nstd)
  ```

  **C implementation:** [randn.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandn.c&lang=en#line-50)

  Source: [liquid.h:10499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10499) · [LMX adapter: audio.lm2:18979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18979)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2dad3968b468159b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10499 (liquid_dsp: awgn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10499) · [LMX adapter: audio.lm2:18979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18979)

- [`audio\dsp\cawgn`](../../docs/core_catalog/bindings/audio.lm2#L20693)

  **Call shape [`cawgn`](../../docs/core_catalog/bindings/audio.lm2#L20693):**

  ```lm2
  audio\dsp\liquid_dsp\cawgn(input__x input__nstd)
  ```

  **C implementation:** [randn.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandn.c&lang=en#line-79)

  Source: [liquid.h:10501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10501) · [LMX adapter: audio.lm2:20686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20686)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_24a29dcf5e9807c0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10501 (liquid_dsp: cawgn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10501) · [LMX adapter: audio.lm2:20686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20686)

- [`audio\dsp\crandnf`](../../docs/core_catalog/bindings/audio.lm2#L28578)

  **Call shape [`crandnf`](../../docs/core_catalog/bindings/audio.lm2#L28578):**

  ```lm2
  audio\dsp\liquid_dsp\crandnf(input__y)
  ```

  **C implementation:** [randn.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandn.c&lang=en#line-56)

  Source: [liquid.h:10500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10500) · [LMX adapter: audio.lm2:28573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28573)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_696c9ffa94d382a1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10500 (liquid_dsp: crandnf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10500) · [LMX adapter: audio.lm2:28573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28573)

- [`audio\dsp\randexpf`](../../docs/core_catalog/bindings/audio.lm2#L8056)

  Exponential f(x) = lambda exp{ -lambda x } where lambda = spread parameter, lambda > 0 x >= 0

  **Call shape [`randexpf`](../../docs/core_catalog/bindings/audio.lm2#L8056):**

  ```lm2
  audio\dsp\liquid_dsp\randexpf(input__lambda)
  ```

  <a id="worked-capi_542b5682a7c3cd08"></a>
  **LMX example · `randexpf`**

  Measure how far the result of `randexpf` lies from `reference`.

  ```lm2
  float:
      observed := audio\dsp\liquid_dsp\randexpf(_lambda)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  <details>
  <summary>Details from the library documentation</summary>

  Exponential

  </details>

  **C implementation:** [randexp.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandexp.c&lang=en#line-34)

  Source: [randexp.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandexp.c&lang=en#line-33) · [liquid.h:10505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10505) · [LMX adapter: audio.lm2:8050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8050)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_542b5682a7c3cd08).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10510 (liquid_dsp: randexpf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10510) · [LMX adapter: audio.lm2:8050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8050)

- [`audio\dsp\randexpf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8340)

  Exponential random number cumulative distribution function

  **Call shape [`randexpf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8340):**

  ```lm2
  audio\dsp\liquid_dsp\randexpf_cdf(input__x input__lambda)
  ```

  **C implementation:** [randexp.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandexp.c&lang=en#line-69)

  Source: [randexp.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandexp.c&lang=en#line-68) · [liquid.h:10512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10512) · [LMX adapter: audio.lm2:8333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_db200a03e9f28f16).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10512 (liquid_dsp: randexpf_cdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10512) · [LMX adapter: audio.lm2:8333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8333)

- [`audio\dsp\randexpf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8347)

  Exponential random number probability distribution function

  **Call shape [`randexpf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8347):**

  ```lm2
  audio\dsp\liquid_dsp\randexpf_pdf(input__x input__lambda)
  ```

  **C implementation:** [randexp.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandexp.c&lang=en#line-53)

  Source: [randexp.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandexp.c&lang=en#line-52) · [liquid.h:10511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10511) · [LMX adapter: audio.lm2:8333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e7ac70cb8cb61896).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10511 (liquid_dsp: randexpf_pdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10511) · [LMX adapter: audio.lm2:8333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8333)

- [`audio\dsp\randf`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fd8bb2080fccb3a0)

  MODULE : random (number generators)

  **Call form `randf`:** C99 f() does not establish the argument contract

  <details>
  <summary>Details from the library documentation</summary>

  Uniform random number generator, [0,1)

  </details>

  **C implementation:** [rand.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=en#line-34)

  Source: [liquid.h:10476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10476) · [LMX description: acoustic_liquid_dsp.lmx:2354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2354) · [liquid.h:10482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10482) · [LMX description: acoustic_liquid_dsp.lmx:2354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2354)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fd8bb2080fccb3a0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10482 (liquid_dsp: randf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10482) · [LMX description: acoustic_liquid_dsp.lmx:2354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2354)

- [`audio\dsp\randf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8211)

  uniform random number cumulative distribution function

  **Call shape [`randf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8211):**

  ```lm2
  audio\dsp\liquid_dsp\randf_cdf(input__x)
  ```

  **C implementation:** [rand.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=en#line-45)

  Source: [rand.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=en#line-44) · [liquid.h:10484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10484) · [LMX adapter: audio.lm2:8205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8205)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e35c962a103a2ba9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10484 (liquid_dsp: randf_cdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10484) · [LMX adapter: audio.lm2:8205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8205)

- [`audio\dsp\randf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8217)

  uniform random number probability distribution function

  **Call shape [`randf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8217):**

  ```lm2
  audio\dsp\liquid_dsp\randf_pdf(input__x)
  ```

  **C implementation:** [rand.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=en#line-39)

  Source: [rand.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=en#line-38) · [liquid.h:10483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10483) · [LMX adapter: audio.lm2:8205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8205)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_60e32078d587760b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10483 (liquid_dsp: randf_pdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10483) · [LMX adapter: audio.lm2:8205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8205)

- [`audio\dsp\randgammaf`](../../docs/core_catalog/bindings/audio.lm2#L7959)

  Gamma x^(a-1) exp(-x/b) f(x) = ------------------- Gamma(a) b^a where a = alpha : shape parameter, a > 0 b = beta : scale parameter, b > 0 Gamma(z) = regular gamma function x >= 0

  **Call shape [`randgammaf`](../../docs/core_catalog/bindings/audio.lm2#L7959):**

  ```lm2
  audio\dsp\liquid_dsp\randgammaf(input__alpha input__beta)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Gamma distribution

  </details>

  **C implementation:** [randgamma.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandgamma.c&lang=en#line-33)

  Source: [randgamma.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandgamma.c&lang=en#line-23) · [liquid.h:10525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10525) · [LMX adapter: audio.lm2:7944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7944)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4ee6df3c2b3df618).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10534 (liquid_dsp: randgammaf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10534) · [LMX adapter: audio.lm2:7944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7944)

- [`audio\dsp\randgammaf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8300)

  Gamma distribution cumulative distribution function F(x) = gamma(a,x/b) / Gamma(a) where a = alpha, alpha > 0 b = beta, beta > 0 gamma(a,z) = lower incomplete gamma function Gamma(z) = regular gamma function

  **Call shape [`randgammaf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8300):**

  ```lm2
  audio\dsp\liquid_dsp\randgammaf_cdf(input__x input__alpha input__beta)
  ```

  **C implementation:** [randgamma.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandgamma.c&lang=en#line-106)

  Source: [randgamma.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandgamma.c&lang=en#line-98) · [liquid.h:10536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10536) · [LMX adapter: audio.lm2:8291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8291)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_951d887a902d8082).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10536 (liquid_dsp: randgammaf_cdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10536) · [LMX adapter: audio.lm2:8291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8291)

- [`audio\dsp\randgammaf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8309)

  Gamma distribution cumulative distribution function x^(a-1) exp{-x/b) f(x) = ------------------- Gamma(a) b^a where a = alpha, a > 0 b = beta, b > 0 Gamma(z) = regular gamma function x >= 0

  **Call shape [`randgammaf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8309):**

  ```lm2
  audio\dsp\liquid_dsp\randgammaf_pdf(input__x input__alpha input__beta)
  ```

  **C implementation:** [randgamma.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandgamma.c&lang=en#line-74)

  Source: [randgamma.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandgamma.c&lang=en#line-65) · [liquid.h:10535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10535) · [LMX adapter: audio.lm2:8291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8291)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2f816bae48d93bcf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10535 (liquid_dsp: randgammaf_pdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10535) · [LMX adapter: audio.lm2:8291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8291)

- [`audio\dsp\randnakmf`](../../docs/core_catalog/bindings/audio.lm2#L8068)

  Nakagami-m f(x) = (2/Gamma(m)) (m/omega)^m x^(2m-1) exp{-(m/omega)x^2} where m : shape parameter, m >= 0.5 omega : spread parameter, omega > 0 Gamma(z): regular complete gamma function x >= 0

  **Call shape [`randnakmf`](../../docs/core_catalog/bindings/audio.lm2#L8068):**

  ```lm2
  audio\dsp\liquid_dsp\randnakmf(input__m input__omega)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Nakagami-m distribution

  </details>

  **C implementation:** [randnakm.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandnakm.c&lang=en#line-33)

  Source: [randnakm.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandnakm.c&lang=en#line-23) · [liquid.h:10538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10538) · [LMX adapter: audio.lm2:8060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8060)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_477ffe7e1020afa1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10545 (liquid_dsp: randnakmf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10545) · [LMX adapter: audio.lm2:8060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8060)

- [`audio\dsp\randnakmf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8360)

  Nakagami-m distribution cumulative distribution function F(x) = gamma(m, x^2 m / omega) / Gamma(m) where gamma(z,a) = lower incomplete gamma function Gamma(z) = regular gamma function

  **Call shape [`randnakmf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8360):**

  ```lm2
  audio\dsp\liquid_dsp\randnakmf_cdf(input__x input__m input__omega)
  ```

  **C implementation:** [randnakm.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandnakm.c&lang=en#line-92)

  Source: [randnakm.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandnakm.c&lang=en#line-86) · [liquid.h:10547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10547) · [LMX adapter: audio.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8351)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c459dce503ae581c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10547 (liquid_dsp: randnakmf_cdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10547) · [LMX adapter: audio.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8351)

- [`audio\dsp\randnakmf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8370)

  Nakagami-m distribution probability distribution function Nakagami-m f(x) = (2/Gamma(m)) (m/omega)^m x^(2m-1) exp{-(m/omega)x^2} where m : shape parameter, m >= 0.5 omega : spread parameter, omega > 0 Gamma(z): regular complete gamma function x >= 0

  **Call shape [`randnakmf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8370):**

  ```lm2
  audio\dsp\liquid_dsp\randnakmf_pdf(input__x input__m input__omega)
  ```

  **C implementation:** [randnakm.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandnakm.c&lang=en#line-62)

  Source: [randnakm.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandnakm.c&lang=en#line-54) · [liquid.h:10546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10546) · [LMX adapter: audio.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8351)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_45254f3c59277f04).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10546 (liquid_dsp: randnakmf_pdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10546) · [LMX adapter: audio.lm2:8351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8351)

- [`audio\dsp\randnf`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f693373e764aca09)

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

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10498 (liquid_dsp: randnf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10498) · [LMX description: acoustic_liquid_dsp.lmx:2363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2363)

- [`audio\dsp\randnf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8321)

  Gauss random number cumulative distribution function

  **Call shape [`randnf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8321):**

  ```lm2
  audio\dsp\liquid_dsp\randnf_cdf(input__x input__eta input__sig)
  ```

  **C implementation:** [randn.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandn.c&lang=en#line-101)

  Source: [randn.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandn.c&lang=en#line-100) · [liquid.h:10503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10503) · [LMX adapter: audio.lm2:8313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8313)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5a8d6104cfb1923e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10503 (liquid_dsp: randnf_cdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10503) · [LMX adapter: audio.lm2:8313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8313)

- [`audio\dsp\randnf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8329)

  Gauss random number probability distribution function

  **Call shape [`randnf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8329):**

  ```lm2
  audio\dsp\liquid_dsp\randnf_pdf(input__x input__eta input__sig)
  ```

  **C implementation:** [randn.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandn.c&lang=en#line-85)

  Source: [randn.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandn.c&lang=en#line-84) · [liquid.h:10502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10502) · [LMX adapter: audio.lm2:8313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8313)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0fa8c5cb4e465f23).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10502 (liquid_dsp: randnf_pdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10502) · [LMX adapter: audio.lm2:8313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8313)

- [`audio\dsp\randricekf`](../../docs/core_catalog/bindings/audio.lm2#L7929)

  Rice-K f(x) = (x/sigma^2) exp{ -(x^2+s^2)/(2sigma^2) } I0( x s / sigma^2 ) where s = sqrt( omega*K/(K+1) ) sigma = sqrt(0.5 omega/(K+1)) and K = shape parameter omega = spread parameter I0 = modified Bessel function of the first kind x >= 0

  **Call shape [`randricekf`](../../docs/core_catalog/bindings/audio.lm2#L7929):**

  ```lm2
  audio\dsp\liquid_dsp\randricekf(input__K input__omega)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Rice-K

  </details>

  **C implementation:** [randricek.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandricek.c&lang=en#line-34)

  Source: [randricek.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandricek.c&lang=en#line-33) · [liquid.h:10549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10549) · [LMX adapter: audio.lm2:7920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7920)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_51f879c1f9ee545f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10559 (liquid_dsp: randricekf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10559) · [LMX adapter: audio.lm2:7920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7920)

- [`audio\dsp\randricekf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8235)

  Rice-K random number cumulative distribution function

  **Call shape [`randricekf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8235):**

  ```lm2
  audio\dsp\liquid_dsp\randricekf_cdf(input__x input__K input__omega)
  ```

  **C implementation:** [randricek.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandricek.c&lang=en#line-83)

  Source: [randricek.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandricek.c&lang=en#line-82) · [liquid.h:10560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10560) · [LMX adapter: audio.lm2:8227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8227)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7e0f30b3fde2b9ae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10560 (liquid_dsp: randricekf_cdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10560) · [LMX adapter: audio.lm2:8227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8227)

- [`audio\dsp\randricekf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8245)

  Rice-K random number probability distribution function f(x) = (x/sigma^2) exp{ -(x^2+s^2)/(2sigma^2) } I0( x s / sigma^2 ) where s = sqrt( omega*K/(K+1) ) sigma = sqrt(0.5 omega/(K+1)) and K = shape parameter omega = spread parameter I0 = modified Bessel function of the first kind x >= 0

  **Call shape [`randricekf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8245):**

  ```lm2
  audio\dsp\liquid_dsp\randricekf_pdf(input__x input__K input__omega)
  ```

  **C implementation:** [randricek.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandricek.c&lang=en#line-56)

  Source: [randricek.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandricek.c&lang=en#line-46) · [liquid.h:10561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10561) · [LMX adapter: audio.lm2:8227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8227)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_df26af60b1a4c838).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10561 (liquid_dsp: randricekf_pdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10561) · [LMX adapter: audio.lm2:8227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8227)

- [`audio\dsp\randuf`](../../docs/core_catalog/bindings/audio.lm2#L7940)

  Uniform random number generator with arbitrary bounds, [a,b)

  **Call shape [`randuf`](../../docs/core_catalog/bindings/audio.lm2#L7940):**

  ```lm2
  audio\dsp\liquid_dsp\randuf(input__a input__b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  uniform random number generator with arbitrary bounds

  </details>

  **C implementation:** [rand.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=en#line-57)

  Source: [rand.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=en#line-56) · [liquid.h:10486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10486) · [LMX adapter: audio.lm2:7933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7933)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6be4c30cb94a7124).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10487 (liquid_dsp: randuf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10487) · [LMX adapter: audio.lm2:7933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7933)

- [`audio\dsp\randuf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8257)

  uniform random number cumulative distribution function

  **Call shape [`randuf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8257):**

  ```lm2
  audio\dsp\liquid_dsp\randuf_cdf(input__x input__a input__b)
  ```

  **C implementation:** [rand.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=en#line-83)

  Source: [rand.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=en#line-82) · [liquid.h:10489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10489) · [LMX adapter: audio.lm2:8249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8249)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_97d54f39ace981cd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10489 (liquid_dsp: randuf_cdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10489) · [LMX adapter: audio.lm2:8249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8249)

- [`audio\dsp\randuf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8265)

  uniform random number probability distribution function

  **Call shape [`randuf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8265):**

  ```lm2
  audio\dsp\liquid_dsp\randuf_pdf(input__x input__a input__b)
  ```

  **C implementation:** [rand.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=en#line-69)

  Source: [rand.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frand.c&lang=en#line-68) · [liquid.h:10488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10488) · [LMX adapter: audio.lm2:8249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8249)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8dba88d10d49a849).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10488 (liquid_dsp: randuf_pdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10488) · [LMX adapter: audio.lm2:8249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8249)

- [`audio\dsp\randweibf`](../../docs/core_catalog/bindings/audio.lm2#L7972)

  Weibull f(x) = (a/b) (x/b)^(a-1) exp{ -(x/b)^a } where a = alpha : shape parameter b = beta : scaling parameter g = gamma : location (threshold) parameter

  **Call shape [`randweibf`](../../docs/core_catalog/bindings/audio.lm2#L7972):**

  ```lm2
  audio\dsp\liquid_dsp\randweibf(input__alpha input__beta input__gamma)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Weibull

  </details>

  **C implementation:** [randweib.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandweib.c&lang=en#line-34)

  Source: [randweib.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandweib.c&lang=en#line-33) · [liquid.h:10514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10514) · [LMX adapter: audio.lm2:7963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7963)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f4b1fc66dc08663e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10521 (liquid_dsp: randweibf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10521) · [LMX adapter: audio.lm2:7963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7963)

- [`audio\dsp\randweibf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8278)

  Weibull random number cumulative distribution function

  **Call shape [`randweibf_cdf`](../../docs/core_catalog/bindings/audio.lm2#L8278):**

  ```lm2
  audio\dsp\liquid_dsp\randweibf_cdf(input__x input__a input__b input__g)
  ```

  **C implementation:** [randweib.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandweib.c&lang=en#line-80)

  Source: [randweib.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandweib.c&lang=en#line-79) · [liquid.h:10523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10523) · [LMX adapter: audio.lm2:8269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8269)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c726a7c44a7f4cfa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10523 (liquid_dsp: randweibf_cdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10523) · [LMX adapter: audio.lm2:8269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8269)

- [`audio\dsp\randweibf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8287)

  Weibull random number probability distribution function

  **Call shape [`randweibf_pdf`](../../docs/core_catalog/bindings/audio.lm2#L8287):**

  ```lm2
  audio\dsp\liquid_dsp\randweibf_pdf(input__x input__a input__b input__g)
  ```

  **C implementation:** [randweib.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandweib.c&lang=en#line-56)

  Source: [randweib.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Frandom%2Fsrc%2Frandweib.c&lang=en#line-55) · [liquid.h:10522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10522) · [LMX adapter: audio.lm2:8269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8269)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aad6bbb1cf6c5f08).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10522 (liquid_dsp: randweibf_pdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10522) · [LMX adapter: audio.lm2:8269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8269)

<a id="family-dsp-channel"></a>
### Channel models

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_noise_floor`, `_snr` | Noise floor and signal-to-noise ratio in dB for the AWGN channel model. |

- [`audio\dsp\channel_cccf_add_awgn`](../../docs/core_catalog/bindings/audio.lm2#L10653)

  Include additive white Gaussian noise impairment

  **Call shape [`channel_cccf_add_awgn`](../../docs/core_catalog/bindings/audio.lm2#L10653):**

  ```lm2
  audio\dsp\liquid_dsp\channel_cccf_add_awgn(input__q input__noise_floor input__snr)
  ```

  <a id="worked-capi_784076de596d9841"></a>
  **LMX example · `channel_cccf_add_awgn`**

  Compare the result of `channel_cccf_add_awgn` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := audio\dsp\liquid_dsp\channel_cccf_add_awgn(_q _noise_floor _snr)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [channel.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fchannel%2Fsrc%2Fchannel.proto.c&lang=en#line-139)

  Source: [liquid.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1169) · [LMX adapter: audio.lm2:10644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10644) · [liquid.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1219) · [LMX adapter: audio.lm2:10644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10644)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_784076de596d9841).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1219 (liquid_dsp: channel_cccf_add_awgn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1219) · [LMX adapter: audio.lm2:10644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10644)

<a id="family-dsp-dds"></a>
### DDS synthesis and frequency translation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_num_stages` | Number of stages: the rate ratio is `2^_num_stages`. |
| `_fc`, `_bw`, `_as` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |
| `_scale` | Output-sample scale: a value for `set_scale`, a result location for `get_scale`. |

- [`audio\dsp\dds_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6100)

  Copy object including all internal objects and state

  **Call shape [`dds_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6100):**

  ```lm2
  audio\dsp\liquid_dsp\dds_cccf_copy(input__q)
  ```

  **C implementation:** [dds.proto.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=en#line-145)

  Source: [liquid.h:5388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5388) · [LMX adapter: audio.lm2:6094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6094) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:6094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6094)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_265081667e7a9401).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5437 (liquid_dsp: dds_cccf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:6094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6094)

- [`audio\dsp\dds_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L24579)

  Create digital synthesizer object

  **Call shape [`dds_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L24579):**

  ```lm2
  audio\dsp\liquid_dsp\dds_cccf_create(input__num_stages input__fc input__bw input__as)
  ```

  **C implementation:** [dds.proto.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=en#line-67)

  Source: [liquid.h:5378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5378) · [LMX adapter: audio.lm2:24569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24569) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:24569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24569)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dd98602e11a7fc5c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5437 (liquid_dsp: dds_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:24569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24569)

- [`audio\dsp\dds_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6120)

  Destroy digital synthesizer object

  **Call shape [`dds_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6120):**

  ```lm2
  audio\dsp\liquid_dsp\dds_cccf_destroy(input__q)
  ```

  **C implementation:** [dds.proto.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=en#line-179)

  Source: [liquid.h:5391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5391) · [LMX adapter: audio.lm2:6114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6114) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:6114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6114)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b0bf688d83e5f94d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5437 (liquid_dsp: dds_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:6114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6114)

- [`audio\dsp\dds_cccf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L6148)

  Get number of half-band states in DDS object

  **Call shape [`dds_cccf_get_num_stages`](../../docs/core_catalog/bindings/audio.lm2#L6148):**

  ```lm2
  audio\dsp\liquid_dsp\dds_cccf_get_num_stages(input__q)
  ```

  <a id="worked-capi_9f13e642e4f943d1"></a>
  **LMX example · `dds_cccf_get_num_stages`**

  Compare the result of `dds_cccf_get_num_stages` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint audio\dsp\liquid_dsp\dds_cccf_get_num_stages(_q)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [dds.proto.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=en#line-256)

  Source: [liquid.h:5412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5412) · [LMX adapter: audio.lm2:6136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6136) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:6136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6136)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9f13e642e4f943d1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5437 (liquid_dsp: dds_cccf_get_num_stages)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:6136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6136)

- [`audio\dsp\dds_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L10971)

  Get output scaling for synthesizer

  **Call shape [`dds_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L10971):**

  ```lm2
  audio\dsp\liquid_dsp\dds_cccf_get_scale(input__q input__scale)
  ```

  **C implementation:** [dds.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=en#line-248)

  Source: [liquid.h:5406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5406) · [LMX adapter: audio.lm2:10963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10963) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:10963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10963)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5881669189f0de50).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5437 (liquid_dsp: dds_cccf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:10963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10963)

- [`audio\dsp\dds_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6126)

  Print synthesizer object internals

  **Call shape [`dds_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6126):**

  ```lm2
  audio\dsp\liquid_dsp\dds_cccf_print(input__q)
  ```

  **C implementation:** [dds.proto.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=en#line-206)

  Source: [liquid.h:5394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5394) · [LMX adapter: audio.lm2:6114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6114) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:6114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6114)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d620c9addccde652).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5437 (liquid_dsp: dds_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:6114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6114)

- [`audio\dsp\dds_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6132)

  Reset synthesizer object internals

  **Call shape [`dds_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L6132):**

  ```lm2
  audio\dsp\liquid_dsp\dds_cccf_reset(input__q)
  ```

  **C implementation:** [dds.proto.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=en#line-223)

  Source: [liquid.h:5397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5397) · [LMX adapter: audio.lm2:6114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6114) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:6114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6114)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_56fbea64bfa8b133).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5437 (liquid_dsp: dds_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:6114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6114)

- [`audio\dsp\dds_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L10943)

  Set output scaling for synthesizer

  **Call shape [`dds_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L10943):**

  ```lm2
  audio\dsp\liquid_dsp\dds_cccf_set_scale(input__q input__scale)
  ```

  **C implementation:** [dds.proto.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fdds.proto.c&lang=en#line-238)

  Source: [liquid.h:5400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5400) · [LMX adapter: audio.lm2:10935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10935) · [liquid.h:5437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:10935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10935)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f751b8091cb21a50).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5437 (liquid_dsp: dds_cccf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5437) · [LMX adapter: audio.lm2:10935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10935)

<a id="family-dsp-modem"></a>
### Symbol modulation

**Arguments:** `_q` — Processing object with current settings and history; `copy` takes the original object, `reset` resets its state.

- [`audio\dsp\modem_gen_rand_sym`](../../docs/core_catalog/bindings/audio.lm2#L26733)

  Generate random symbol for modulation

  **Call shape [`modem_gen_rand_sym`](../../docs/core_catalog/bindings/audio.lm2#L26733):**

  ```lm2
  audio\dsp\liquid_dsp\modem_gen_rand_sym(input__q)
  ```

  <a id="worked-capi_e0b33ad8a211e736"></a>
  **LMX example · `modem_gen_rand_sym`**

  Compare the result of `modem_gen_rand_sym` with a reference value `expected` of the same type.

  ```lm2
  observed :uint audio\dsp\liquid_dsp\modem_gen_rand_sym(_q)
  matches :int (observed = expected)
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [modem.shim.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem.shim.c&lang=en#line-48)

  Source: [liquid.h:8905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8905) · [LMX adapter: audio.lm2:26727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26727) · [liquid.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8966) · [LMX adapter: audio.lm2:26727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26727)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e0b33ad8a211e736).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Signal modulation](https://en.wikipedia.org/wiki/Signal_modulation) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8966 (liquid_dsp: modem_gen_rand_sym)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8966) · [LMX adapter: audio.lm2:26727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26727)

- [`audio\dsp\modemcf_gen_rand_sym`](../../docs/core_catalog/bindings/audio.lm2#L26809)

  Generate random symbol for modulation

  **Call shape [`modemcf_gen_rand_sym`](../../docs/core_catalog/bindings/audio.lm2#L26809):**

  ```lm2
  audio\dsp\liquid_dsp\modemcf_gen_rand_sym(input__q)
  ```

  **C implementation:** [modem_common.proto.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmodem%2Fsrc%2Fmodem_common.proto.c&lang=en#line-367)

  Source: [liquid.h:8905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8905) · [LMX adapter: audio.lm2:26803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26803) · [liquid.h:8965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8965) · [LMX adapter: audio.lm2:26803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26803)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d53bb26e665ccbad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Signal modulation](https://en.wikipedia.org/wiki/Signal_modulation) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8965 (liquid_dsp: modemcf_gen_rand_sym)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8965) · [LMX adapter: audio.lm2:26803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26803)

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

- [`audio\dsp\msourcecf_add_chirp`](../../docs/core_catalog/bindings/audio.lm2#L16899)

  Add chirp to signal generator, returning id of signal _single : run single chirp? or repeatedly

  **Call shape [`msourcecf_add_chirp`](../../docs/core_catalog/bindings/audio.lm2#L16899):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_add_chirp(input__q input__fc input__bw input__gain input__duration input__negate input__repeat)
  ```

  **C implementation:** [msource.proto.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-213)

  Source: [liquid.h:7535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7535) · [LMX adapter: audio.lm2:16884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16884) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:16884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16884)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_70ae7286f01fb731).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7661 (liquid_dsp: msourcecf_add_chirp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:16884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16884)

- [`audio\dsp\msourcecf_add_fsk`](../../docs/core_catalog/bindings/audio.lm2#L16980)

  Add frequency-shift keying modem signal source, returning id of signal

  **Call shape [`msourcecf_add_fsk`](../../docs/core_catalog/bindings/audio.lm2#L16980):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_add_fsk(input__q input__fc input__bw input__gain input__m input__k)
  ```

  **C implementation:** [msource.proto.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-253)

  Source: [liquid.h:7571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7571) · [LMX adapter: audio.lm2:16966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16966) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:16966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16966)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_70c13d2ac97b678c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Signal modulation](https://en.wikipedia.org/wiki/Signal_modulation) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7661 (liquid_dsp: msourcecf_add_fsk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:16966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16966)

- [`audio\dsp\msourcecf_add_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L16961)

  Add GMSK modem signal source, returning id of signal

  **Call shape [`msourcecf_add_gmsk`](../../docs/core_catalog/bindings/audio.lm2#L16961):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_add_gmsk(input__q input__fc input__bw input__gain input__m input__bt)
  ```

  **C implementation:** [msource.proto.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-267)

  Source: [liquid.h:7583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7583) · [LMX adapter: audio.lm2:16946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16946) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:16946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16946)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0d0b5d16949eacce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7661 (liquid_dsp: msourcecf_add_gmsk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:16946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16946)

- [`audio\dsp\msourcecf_add_modem`](../../docs/core_catalog/bindings/audio.lm2#L16921)

  Add modem signal source, returning id of signal

  **Call shape [`msourcecf_add_modem`](../../docs/core_catalog/bindings/audio.lm2#L16921):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_add_modem(input__q input__fc input__bw input__gain input__ms input__m input__beta)
  ```

  **C implementation:** [msource.proto.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-238)

  Source: [liquid.h:7558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7558) · [LMX adapter: audio.lm2:16904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16904) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:16904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16904)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_45430c49b2886ff1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Signal modulation](https://en.wikipedia.org/wiki/Signal_modulation) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7661 (liquid_dsp: msourcecf_add_modem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:16904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16904)

- [`audio\dsp\msourcecf_add_noise`](../../docs/core_catalog/bindings/audio.lm2#L16870)

  Add noise source to signal generator, returning id of signal _nstd : ...

  **Call shape [`msourcecf_add_noise`](../../docs/core_catalog/bindings/audio.lm2#L16870):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_add_noise(input__q input__fc input__bw input__gain)
  ```

  **C implementation:** [msource.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-227)

  Source: [liquid.h:7548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7548) · [LMX adapter: audio.lm2:16860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16860) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:16860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16860)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_79f459164369ee09).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7661 (liquid_dsp: msourcecf_add_noise)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:16860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16860)

- [`audio\dsp\msourcecf_add_tone`](../../docs/core_catalog/bindings/audio.lm2#L16879)

  Add tone to signal generator, returning id of signal

  **Call shape [`msourcecf_add_tone`](../../docs/core_catalog/bindings/audio.lm2#L16879):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_add_tone(input__q input__fc input__bw input__gain)
  ```

  **C implementation:** [msource.proto.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-202)

  Source: [liquid.h:7529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7529) · [LMX adapter: audio.lm2:16860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16860) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:16860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16860)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_126058dda8bcca07).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7661 (liquid_dsp: msourcecf_add_tone)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:16860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16860)

- [`audio\dsp\msourcecf_add_user`](../../docs/core_catalog/bindings/audio.lm2#L16941)

  Add user-defined signal generator

  **Call shape [`msourcecf_add_user`](../../docs/core_catalog/bindings/audio.lm2#L16941):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_add_user(input__q input__fc input__bw input__gain input__userdata input__callback)
  ```

  **C implementation:** [msource.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-189)

  Source: [liquid.h:7521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7521) · [LMX adapter: audio.lm2:16926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16926) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:16926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16926)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_06a5031f69cb40d4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7661 (liquid_dsp: msourcecf_add_user)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:16926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16926)

- [`audio\dsp\msourcecf_copy`](../../docs/core_catalog/bindings/audio.lm2#L26956)

  Copy object recursively, including all internal objects and state

  **Call shape [`msourcecf_copy`](../../docs/core_catalog/bindings/audio.lm2#L26956):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_copy(input__q)
  ```

  **C implementation:** [msource.proto.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-118)

  Source: [liquid.h:7500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7500) · [LMX adapter: audio.lm2:26950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26950) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:26950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26950)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_52c5d65ba1ef6d4a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7661 (liquid_dsp: msourcecf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:26950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26950)

- [`audio\dsp\msourcecf_create`](../../docs/core_catalog/bindings/audio.lm2#L25618)

  Create msource object by specifying channelizer parameters

  **Call shape [`msourcecf_create`](../../docs/core_catalog/bindings/audio.lm2#L25618):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_create(input__M input__m input__as)
  ```

  **C implementation:** [msource.proto.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-74)

  Source: [liquid.h:7492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7492) · [LMX adapter: audio.lm2:25609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25609) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:25609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25609)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a6709f85606b038b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7661 (liquid_dsp: msourcecf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:25609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25609)

- [`audio\dsp\msourcecf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L27527)

  Create default msource object with default parameters: M = 1200, m = 4, as = 60

  **Call shape [`msourcecf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L27527):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_create_default()
  ```

  **C implementation:** [msource.proto.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-112)

  Source: [liquid.h:7503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7503) · [LMX adapter: audio.lm2:27521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27521) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:27521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27521)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cf44627abb5e2c56).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7661 (liquid_dsp: msourcecf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:27521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27521)

- [`audio\dsp\msourcecf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L26966)

  Destroy msource object

  **Call shape [`msourcecf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L26966):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_destroy(input__q)
  ```

  **C implementation:** [msource.proto.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-145)

  Source: [liquid.h:7507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7507) · [LMX adapter: audio.lm2:26960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26960) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:26960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26960)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2c6bd669476a3d25).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7661 (liquid_dsp: msourcecf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:26960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26960)

- [`audio\dsp\msourcecf_disable`](../../docs/core_catalog/bindings/audio.lm2#L16993)

  Disable signal source with a particular id

  **Call shape [`msourcecf_disable`](../../docs/core_catalog/bindings/audio.lm2#L16993):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_disable(input__q input__id)
  ```

  **C implementation:** [msource.proto.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-323)

  Source: [liquid.h:7604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7604) · [LMX adapter: audio.lm2:16985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16985) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:16985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16985)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_888b9ac4b8bf5f10).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7661 (liquid_dsp: msourcecf_disable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:16985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16985)

- [`audio\dsp\msourcecf_enable`](../../docs/core_catalog/bindings/audio.lm2#L17000)

  Enable signal source with a particular id

  **Call shape [`msourcecf_enable`](../../docs/core_catalog/bindings/audio.lm2#L17000):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_enable(input__q input__id)
  ```

  **C implementation:** [msource.proto.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-312)

  Source: [liquid.h:7600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7600) · [LMX adapter: audio.lm2:16985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16985) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:16985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16985)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_605fe3e918a63f23).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7661 (liquid_dsp: msourcecf_enable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:16985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16985)

- [`audio\dsp\msourcecf_get_frequency`](../../docs/core_catalog/bindings/audio.lm2#L17051)

  Get carrier offset to signal _fc : normalized carrier frequency offset

  **Call shape [`msourcecf_get_frequency`](../../docs/core_catalog/bindings/audio.lm2#L17051):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_get_frequency(input__q input__id input__dphi)
  ```

  **C implementation:** [msource.proto.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-406)

  Source: [liquid.h:7645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7645) · [LMX adapter: audio.lm2:17041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17041) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:17041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17041)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dc23c95a047de57e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7661 (liquid_dsp: msourcecf_get_frequency)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:17041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17041)

- [`audio\dsp\msourcecf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L17065)

  Get gain in decibels on signal

  **Call shape [`msourcecf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L17065):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_get_gain(input__q input__id input__gain)
  ```

  **C implementation:** [msource.proto.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-373)

  Source: [liquid.h:7629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7629) · [LMX adapter: audio.lm2:17055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17055) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:17055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17055)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1b670a72bee5c138).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7661 (liquid_dsp: msourcecf_get_gain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:17055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17055)

- [`audio\dsp\msourcecf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L26988)

  Get number of samples generated by the object so far _return : number of time-domain samples generated

  **Call shape [`msourcecf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L26988):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_get_num_samples(input__q)
  ```

  <a id="worked-capi_2152903379d67d4d"></a>
  **LMX example · `msourcecf_get_num_samples`**

  Compare the result of `msourcecf_get_num_samples` with a threshold of 16, including the boundary.

  ```lm2
  measured :ulonglong audio\dsp\liquid_dsp\msourcecf_get_num_samples(_q)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [msource.proto.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-335)

  Source: [liquid.h:7608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7608) · [LMX adapter: audio.lm2:26982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26982) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:26982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26982)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2152903379d67d4d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7661 (liquid_dsp: msourcecf_get_num_samples)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:26982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26982)

- [`audio\dsp\msourcecf_get_num_samples_source`](../../docs/core_catalog/bindings/audio.lm2#L17080)

  Get number of samples generated by specific source so far

  **Call shape [`msourcecf_get_num_samples_source`](../../docs/core_catalog/bindings/audio.lm2#L17080):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_get_num_samples_source(input__q input__id input__num_samples)
  ```

  **C implementation:** [msource.proto.c:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-341)

  Source: [liquid.h:7613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7613) · [LMX adapter: audio.lm2:17070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17070) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:17070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17070)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f2eae4716152e4fe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7661 (liquid_dsp: msourcecf_get_num_samples_source)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:17070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17070)

- [`audio\dsp\msourcecf_print`](../../docs/core_catalog/bindings/audio.lm2#L26972)

  Print msource object

  **Call shape [`msourcecf_print`](../../docs/core_catalog/bindings/audio.lm2#L26972):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_print(input__q)
  ```

  **C implementation:** [msource.proto.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-176)

  Source: [liquid.h:7510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7510) · [LMX adapter: audio.lm2:26960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26960) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:26960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26960)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a9e5864d25758cae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7661 (liquid_dsp: msourcecf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:26960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26960)

- [`audio\dsp\msourcecf_remove`](../../docs/core_catalog/bindings/audio.lm2#L17007)

  Remove signal with a particular id, returning 0 upon success

  **Call shape [`msourcecf_remove`](../../docs/core_catalog/bindings/audio.lm2#L17007):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_remove(input__q input__id)
  ```

  **C implementation:** [msource.proto.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-281)

  Source: [liquid.h:7594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7594) · [LMX adapter: audio.lm2:16985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16985) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:16985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16985)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bfc7ae33594d8b05).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7661 (liquid_dsp: msourcecf_remove)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:16985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16985)

- [`audio\dsp\msourcecf_reset`](../../docs/core_catalog/bindings/audio.lm2#L26978)

  Reset msource object

  **Call shape [`msourcecf_reset`](../../docs/core_catalog/bindings/audio.lm2#L26978):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_reset(input__q)
  ```

  **C implementation:** [msource.proto.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-168)

  Source: [liquid.h:7513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7513) · [LMX adapter: audio.lm2:26960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26960) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:26960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26960)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3359379434d7dab7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7661 (liquid_dsp: msourcecf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:26960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26960)

- [`audio\dsp\msourcecf_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L17022)

  Set carrier offset to signal _fc : normalized carrier frequency offset, -0.5 <= _fc <= 0.5

  **Call shape [`msourcecf_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L17022):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_set_frequency(input__q input__id input__dphi)
  ```

  **C implementation:** [msource.proto.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-390)

  Source: [liquid.h:7637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7637) · [LMX adapter: audio.lm2:17012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17012) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:17012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17012)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_384375ed75061c17).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7661 (liquid_dsp: msourcecf_set_frequency)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:17012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17012)

- [`audio\dsp\msourcecf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L17036)

  Set gain in decibels on signal

  **Call shape [`msourcecf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L17036):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_set_gain(input__q input__id input__gain)
  ```

  **C implementation:** [msource.proto.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-357)

  Source: [liquid.h:7621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7621) · [LMX adapter: audio.lm2:17026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17026) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:17026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17026)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_06ec6e00d2750e3b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7661 (liquid_dsp: msourcecf_set_gain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:17026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17026)

- [`audio\dsp\msourcecf_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L17095)

  Write block of samples to output buffer

  **Call shape [`msourcecf_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L17095):**

  ```lm2
  audio\dsp\liquid_dsp\msourcecf_write_samples(input__q input__buf input__buf_len)
  ```

  **C implementation:** [msource.proto.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fmsource.proto.c&lang=en#line-423)

  Source: [liquid.h:7653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7653) · [LMX adapter: audio.lm2:17085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17085) · [liquid.h:7661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:17085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17085)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0ecb44b0a80b7b5c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7661 (liquid_dsp: msourcecf_write_samples)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7661) · [LMX adapter: audio.lm2:17085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17085)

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

- [`audio\dsp\nco_crcf_adjust_frequency`](../../docs/core_catalog/bindings/audio.lm2#L17311)

  Adjust frequency of nco object by a step size in radians per sample

  **Call shape [`nco_crcf_adjust_frequency`](../../docs/core_catalog/bindings/audio.lm2#L17311):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_adjust_frequency(input__q input__step)
  ```

  **C implementation:** [nco.proto.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-302)

  Source: [liquid.h:9902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9902) · [LMX adapter: audio.lm2:17303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17303) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17303)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4010f8e8c451c456).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10019 (liquid_dsp: nco_crcf_adjust_frequency)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17303)

- [`audio\dsp\nco_crcf_adjust_phase`](../../docs/core_catalog/bindings/audio.lm2#L17267)

  Adjust phase of nco object by a step of \(\Delta \phi\) radians

  **Call shape [`nco_crcf_adjust_phase`](../../docs/core_catalog/bindings/audio.lm2#L17267):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_adjust_phase(input__q input__dphi)
  ```

  **C implementation:** [nco.proto.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-326)

  Source: [liquid.h:9917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9917) · [LMX adapter: audio.lm2:17259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17259) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17259)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ac6ef58d711f0fb9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10019 (liquid_dsp: nco_crcf_adjust_phase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17259)

- [`audio\dsp\nco_crcf_cexpf`](../../docs/core_catalog/bindings/audio.lm2#L17389)

  Compute complex exponential output given internal phase

  **Call shape [`nco_crcf_cexpf`](../../docs/core_catalog/bindings/audio.lm2#L17389):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_cexpf(input__q input__y)
  ```

  **C implementation:** [nco.proto.c:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-520)

  Source: [liquid.h:9956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9956) · [LMX adapter: audio.lm2:17381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17381) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17381)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fa653f01b8113871).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10019 (liquid_dsp: nco_crcf_cexpf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17381)

- [`audio\dsp\nco_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27342)

  Copy object including all internal objects and state

  **Call shape [`nco_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27342):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_copy(input__q)
  ```

  **C implementation:** [nco.proto.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-177)

  Source: [liquid.h:9880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9880) · [LMX adapter: audio.lm2:27335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27335) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:27335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27335)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e2b1f4bb1c02955f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10019 (liquid_dsp: nco_crcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:27335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27335)

- [`audio\dsp\nco_crcf_cos`](../../docs/core_catalog/bindings/audio.lm2#L27353)

  Compute cosine output given internal phase

  **Call shape [`nco_crcf_cos`](../../docs/core_catalog/bindings/audio.lm2#L27353):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_cos(input__q)
  ```

  **C implementation:** [nco.proto.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-469)

  Source: [liquid.h:9945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9945) · [LMX adapter: audio.lm2:27346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27346) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:27346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27346)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cb51f836f0a7b936).

  **Further reading:** [DevDocs: cos (related C operation)](https://devdocs.io/c/numeric/math/cos) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10019 (liquid_dsp: nco_crcf_cos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:27346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27346)

- [`audio\dsp\nco_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L9627)

  Create nco object with either fixed-point or floating-point phase

  **Call shape [`nco_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L9627):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_create(input__type)
  ```

  **C implementation:** [nco.proto.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-98)

  Source: [liquid.h:9876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9876) · [LMX adapter: audio.lm2:9621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9621) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:9621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9621)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2cdf380984b5b252).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10019 (liquid_dsp: nco_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:9621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9621)

- [`audio\dsp\nco_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27385)

  Destroy nco object, freeing all internally allocated memory

  **Call shape [`nco_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27385):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_destroy(input__q)
  ```

  **C implementation:** [nco.proto.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-205)

  Source: [liquid.h:9883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9883) · [LMX adapter: audio.lm2:27378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27378) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:27378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27378)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1e4b58c10cd74213).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10019 (liquid_dsp: nco_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:27378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27378)

- [`audio\dsp\nco_crcf_get_frequency`](../../docs/core_catalog/bindings/audio.lm2#L27360)

  Get frequency of nco object in radians per sample

  **Call shape [`nco_crcf_get_frequency`](../../docs/core_catalog/bindings/audio.lm2#L27360):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_get_frequency(input__q)
  ```

  **C implementation:** [nco.proto.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-361)

  Source: [liquid.h:9893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9893) · [LMX adapter: audio.lm2:27346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27346) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:27346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27346)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a3e718ea2fe799b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10019 (liquid_dsp: nco_crcf_get_frequency)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:27346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27346)

- [`audio\dsp\nco_crcf_get_phase`](../../docs/core_catalog/bindings/audio.lm2#L27367)

  Get phase of nco object in radians

  **Call shape [`nco_crcf_get_phase`](../../docs/core_catalog/bindings/audio.lm2#L27367):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_get_phase(input__q)
  ```

  **C implementation:** [nco.proto.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-351)

  Source: [liquid.h:9908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9908) · [LMX adapter: audio.lm2:27346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27346) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:27346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27346)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_897618694965e4d4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10019 (liquid_dsp: nco_crcf_get_phase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:27346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27346)

- [`audio\dsp\nco_crcf_get_vcodirect_frequency`](../../docs/core_catalog/bindings/audio.lm2#L17376)

  Get frequency of nco object as fraction of sample rate (n/m)

  **Call shape [`nco_crcf_get_vcodirect_frequency`](../../docs/core_catalog/bindings/audio.lm2#L17376):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_get_vcodirect_frequency(input__q input__n input__m)
  ```

  **C implementation:** [nco.proto.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-372)

  Source: [liquid.h:9923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9923) · [LMX adapter: audio.lm2:17367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17367) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17367)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_27587cacfa802ec4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10019 (liquid_dsp: nco_crcf_get_vcodirect_frequency)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17367)

- [`audio\dsp\nco_crcf_mix_block_down`](../../docs/core_catalog/bindings/audio.lm2#L17406)

  Rotate input vector down by NCO angle (stepping) Note that this *does* adjust the internal phase as the signal steps through each input sample.

  **Call shape [`nco_crcf_mix_block_down`](../../docs/core_catalog/bindings/audio.lm2#L17406):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_mix_block_down(input__q input__x input__y input__n)
  ```

  **C implementation:** [nco.proto.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-656)

  Source: [liquid.h:10006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10006) · [LMX adapter: audio.lm2:17394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17394) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17394)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cb57942dc90471f8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10019 (liquid_dsp: nco_crcf_mix_block_down)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17394)

- [`audio\dsp\nco_crcf_mix_block_up`](../../docs/core_catalog/bindings/audio.lm2#L17416)

  Rotate input vector up by NCO angle (stepping) Note that this *does* adjust the internal phase as the signal steps through each input sample.

  **Call shape [`nco_crcf_mix_block_up`](../../docs/core_catalog/bindings/audio.lm2#L17416):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_mix_block_up(input__q input__x input__y input__n)
  ```

  **C implementation:** [nco.proto.c:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-617)

  Source: [liquid.h:9994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9994) · [LMX adapter: audio.lm2:17394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17394) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17394)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7e10d1ce50114d40).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10019 (liquid_dsp: nco_crcf_mix_block_up)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17394)

- [`audio\dsp\nco_crcf_mix_down`](../../docs/core_catalog/bindings/audio.lm2#L17340)

  Rotate input sample down by nco angle. Note that this does not adjust the internal phase or frequency.

  **Call shape [`nco_crcf_mix_down`](../../docs/core_catalog/bindings/audio.lm2#L17340):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_mix_down(input__q input__x input__y)
  ```

  **C implementation:** [nco.proto.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-596)

  Source: [liquid.h:9985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9985) · [LMX adapter: audio.lm2:17330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17330) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17330)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bec9da87d1798685).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10019 (liquid_dsp: nco_crcf_mix_down)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17330)

- [`audio\dsp\nco_crcf_mix_up`](../../docs/core_catalog/bindings/audio.lm2#L17348)

  Rotate input sample up by nco angle. Note that this does not adjust the internal phase or frequency.

  **Call shape [`nco_crcf_mix_up`](../../docs/core_catalog/bindings/audio.lm2#L17348):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_mix_up(input__q input__x input__y)
  ```

  **C implementation:** [nco.proto.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-579)

  Source: [liquid.h:9976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9976) · [LMX adapter: audio.lm2:17330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17330) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17330)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a8fb1683cf4a1e4c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10019 (liquid_dsp: nco_crcf_mix_up)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17330)

- [`audio\dsp\nco_crcf_pll_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L17255)

  Set bandwidth of internal phase-locked loop

  **Call shape [`nco_crcf_pll_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L17255):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_pll_set_bandwidth(input__q input__bw)
  ```

  <a id="worked-capi_7530c861ac4d0567"></a>
  **LMX example · `nco_crcf_pll_set_bandwidth`**

  Compare the result of `nco_crcf_pll_set_bandwidth` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := audio\dsp\liquid_dsp\nco_crcf_pll_set_bandwidth(_q _bw)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [nco.proto.c:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-539)

  Source: [liquid.h:9962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9962) · [LMX adapter: audio.lm2:17247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17247) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17247)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7530c861ac4d0567).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10019 (liquid_dsp: nco_crcf_pll_set_bandwidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17247)

- [`audio\dsp\nco_crcf_pll_step`](../../docs/core_catalog/bindings/audio.lm2#L17275)

  Step internal phase-locked loop given input phase error, adjusting internal phase and frequency proportional to coefficients defined by internal PLL bandwidth

  **Call shape [`nco_crcf_pll_step`](../../docs/core_catalog/bindings/audio.lm2#L17275):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_pll_step(input__q input__dphi)
  ```

  **C implementation:** [nco.proto.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-554)

  Source: [liquid.h:9968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9968) · [LMX adapter: audio.lm2:17259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17259) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17259)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_de8ecb6301b620ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10019 (liquid_dsp: nco_crcf_pll_step)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17259)

- [`audio\dsp\nco_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L27392)

  Print nco object internals to stdout

  **Call shape [`nco_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L27392):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_print(input__q)
  ```

  **C implementation:** [nco.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-230)

  Source: [liquid.h:9886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9886) · [LMX adapter: audio.lm2:27378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27378) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:27378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27378)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_123c197e5b041b5f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10019 (liquid_dsp: nco_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:27378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27378)

- [`audio\dsp\nco_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27399)

  Set phase/frequency to zero and reset the phase-locked loop filter state

  **Call shape [`nco_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27399):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_reset(input__q)
  ```

  **C implementation:** [nco.proto.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-269)

  Source: [liquid.h:9889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9889) · [LMX adapter: audio.lm2:27378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27378) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:27378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27378)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5e022edbff768880).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10019 (liquid_dsp: nco_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:27378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27378)

- [`audio\dsp\nco_crcf_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L17287)

  Set frequency of nco object in radians per sample

  **Call shape [`nco_crcf_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L17287):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_set_frequency(input__q input__dtheta)
  ```

  **C implementation:** [nco.proto.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-290)

  Source: [liquid.h:9896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9896) · [LMX adapter: audio.lm2:17279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17279) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17279)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f1912c654488865d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10019 (liquid_dsp: nco_crcf_set_frequency)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17279)

- [`audio\dsp\nco_crcf_set_phase`](../../docs/core_catalog/bindings/audio.lm2#L17299)

  Set phase of nco object in radians

  **Call shape [`nco_crcf_set_phase`](../../docs/core_catalog/bindings/audio.lm2#L17299):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_set_phase(input__q input__phi)
  ```

  **C implementation:** [nco.proto.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-314)

  Source: [liquid.h:9911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9911) · [LMX adapter: audio.lm2:17291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17291) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17291)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3135db85870c62b4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10019 (liquid_dsp: nco_crcf_set_phase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17291)

- [`audio\dsp\nco_crcf_set_vcodirect_frequency`](../../docs/core_catalog/bindings/audio.lm2#L17325)

  Set frequency of nco object as fraction of sample rate (n/m)

  **Call shape [`nco_crcf_set_vcodirect_frequency`](../../docs/core_catalog/bindings/audio.lm2#L17325):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_set_vcodirect_frequency(input__q input__n input__m)
  ```

  **C implementation:** [nco.proto.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-387)

  Source: [liquid.h:9931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9931) · [LMX adapter: audio.lm2:17316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17316) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17316)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c8aaea2d42896f2e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10019 (liquid_dsp: nco_crcf_set_vcodirect_frequency)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17316)

- [`audio\dsp\nco_crcf_sin`](../../docs/core_catalog/bindings/audio.lm2#L27374)

  Compute sine output given internal phase

  **Call shape [`nco_crcf_sin`](../../docs/core_catalog/bindings/audio.lm2#L27374):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_sin(input__q)
  ```

  **C implementation:** [nco.proto.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-451)

  Source: [liquid.h:9942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9942) · [LMX adapter: audio.lm2:27346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27346) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:27346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27346)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c891eabcb7292a43).

  **Further reading:** [DevDocs: sin (related C operation)](https://devdocs.io/c/numeric/math/sin) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10019 (liquid_dsp: nco_crcf_sin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:27346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27346)

- [`audio\dsp\nco_crcf_sincos`](../../docs/core_catalog/bindings/audio.lm2#L17362)

  Compute sine and cosine outputs given internal phase

  **Call shape [`nco_crcf_sincos`](../../docs/core_catalog/bindings/audio.lm2#L17362):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_sincos(input__q input__s input__c)
  ```

  **C implementation:** [nco.proto.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-492)

  Source: [liquid.h:9948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9948) · [LMX adapter: audio.lm2:17353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17353) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17353)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e17837d3a214d2ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10019 (liquid_dsp: nco_crcf_sincos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:17353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17353)

- [`audio\dsp\nco_crcf_step`](../../docs/core_catalog/bindings/audio.lm2#L27406)

  Increment phase by internal phase step (frequency)

  **Call shape [`nco_crcf_step`](../../docs/core_catalog/bindings/audio.lm2#L27406):**

  ```lm2
  audio\dsp\liquid_dsp\nco_crcf_step(input__q)
  ```

  **C implementation:** [nco.proto.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.proto.c&lang=en#line-338)

  Source: [liquid.h:9939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-9939) · [LMX adapter: audio.lm2:27378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27378) · [liquid.h:10019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:27378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27378)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8d09866838d0fe32).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10019 (liquid_dsp: nco_crcf_step)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10019) · [LMX adapter: audio.lm2:27378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27378)

<a id="family-dsp-polynomial"></a>
### Polynomials

Write coefficients in ascending powers. For x² − 1 use `[-1 0 1]`. The zero keeps the place of the missing linear term. Include it when passing the number of coefficients in `count`.

Even real coefficients can yield complex roots. For a polynomial of degree n, reserve room for n complex values in `roots`. Choose one of the four methods by coefficient type and precision. They share a C99 implementation of the Durand–Kerner method. Repeated or closely spaced roots can prevent convergence. A nonzero return code leaves the output array unchanged.

- [`audio\dsp\liquid_dsp\poly_findroots_durandkerner`](../../docs/core_catalog/bindings/typed/polynomial.lm2#L12)

  Finds complex roots by the Durand–Kerner method. For real coefficients of type `double`, supply `double_complex` output storage. Read the roots on a zero status.

  **Call shape [`poly_findroots_durandkerner`](../../docs/core_catalog/bindings/typed/polynomial.lm2#L12):**

  ```lm2
  audio\dsp\liquid_dsp\poly_findroots_durandkerner(input_coefficients input_count input_roots)
  ```

  <a id="worked-capi_171fdad98ae31e9c"></a>
  **LMX example · `poly_findroots_durandkerner`**

  Find both roots of x² − 1. Start with the constant term and keep the zero coefficient of x.

  ```lm2
  coefficients :[]double [-1.0, 0.0, 1.0]
  roots :[2]double_complex
  count :uint 3
  status :int audio\dsp\liquid_dsp\poly_findroots_durandkerner(coefficients, count, roots)
  ```

  Pass both arrays by name to the `@[]...` formals, without copying. On status 0, `roots` contains approximately −1 and 1, in either order.

  **C implementation** [roots.h:132 (lmx_poly_findroots_durandkerner)](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Froots.h&lang=en#line-132) · [LMX adapter: polynomial.lm2:7](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fpolynomial.lm2&lang=en#line-7)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_171fdad98ae31e9c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8156 (liquid_dsp: poly_findroots_durandkerner)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: polynomial.lm2:7](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fpolynomial.lm2&lang=en#line-7)

- [`audio\dsp\liquid_dsp\polyc_findroots_durandkerner`](../../docs/core_catalog/bindings/typed/polynomial.lm2#L30)

  Finds complex roots by the Durand–Kerner method. For complex coefficients of type `double_complex`, supply `double_complex` output storage. Read the roots on a zero status.

  **Call shape [`polyc_findroots_durandkerner`](../../docs/core_catalog/bindings/typed/polynomial.lm2#L30):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_findroots_durandkerner(input_coefficients input_count input_roots)
  ```

  <a id="worked-capi_0f32d2228a61ca86"></a>
  **LMX example · `polyc_findroots_durandkerner`**

  Let the `[]double_complex` array `coefficients` contain −i and 1. These are the coefficients of x − i.

  ```lm2
  roots :[1]double_complex
  count :uint 2
  int:
      status := audio\dsp\liquid_dsp\polyc_findroots_durandkerner(coefficients, count, roots)
      solved := status = 0
  ```

  A linear equation has one root. When `solved` is 1, `roots[0]` contains i.

  **C implementation** [roots.h:134 (lmx_polyc_findroots_durandkerner)](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Froots.h&lang=en#line-134) · [LMX adapter: polynomial.lm2:25](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fpolynomial.lm2&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0f32d2228a61ca86).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8164 (liquid_dsp: polyc_findroots_durandkerner)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: polynomial.lm2:25](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fpolynomial.lm2&lang=en#line-25)

- [`audio\dsp\liquid_dsp\polycf_findroots_durandkerner`](../../docs/core_catalog/bindings/typed/polynomial.lm2#L39)

  Finds complex roots by the Durand–Kerner method. For complex coefficients of type `float_complex`, supply `float_complex` output storage. Read the roots on a zero status.

  **Call shape [`polycf_findroots_durandkerner`](../../docs/core_catalog/bindings/typed/polynomial.lm2#L39):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_findroots_durandkerner(input_coefficients input_count input_roots)
  ```

  <a id="worked-capi_c58b131823cdf0ca"></a>
  **LMX example · `polycf_findroots_durandkerner`**

  The `[]float_complex` array `coefficients` contains −2 − i, 2 − 2i and i. Pass the array to the solver, preserving this coefficient order.

  ```lm2
  roots :[2]float_complex
  count :uint 3
  status :int audio\dsp\liquid_dsp\polycf_findroots_durandkerner(coefficients, count, roots)
  ```

  On status 0 the roots are close to i and 2 + i. Expand i(x − i)(x − 2 − i) to check the coefficients.

  **C implementation** [roots.h:135 (lmx_polycf_findroots_durandkerner)](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Froots.h&lang=en#line-135) · [LMX adapter: polynomial.lm2:34](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fpolynomial.lm2&lang=en#line-34)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c58b131823cdf0ca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8168 (liquid_dsp: polycf_findroots_durandkerner)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: polynomial.lm2:34](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fpolynomial.lm2&lang=en#line-34)

- [`audio\dsp\liquid_dsp\polyf_findroots_durandkerner`](../../docs/core_catalog/bindings/typed/polynomial.lm2#L21)

  Finds complex roots by the Durand–Kerner method. For real coefficients of type `float`, supply `float_complex` output storage. Read the roots on a zero status.

  **Call shape [`polyf_findroots_durandkerner`](../../docs/core_catalog/bindings/typed/polynomial.lm2#L21):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_findroots_durandkerner(input_coefficients input_count input_roots)
  ```

  <a id="worked-capi_7f4dcfac3dc36578"></a>
  **LMX example · `polyf_findroots_durandkerner`**

  Solve x² − 5x + 6 = 0 in single precision. The count of 3 includes every coefficient.

  ```lm2
  coefficients :[]float [6.0, -5.0, 1.0]
  roots :[2]float_complex
  count :uint 3
  status :int audio\dsp\liquid_dsp\polyf_findroots_durandkerner(coefficients, count, roots)
  ```

  On status 0 the two roots are close to 2 and 3. Their sum of 5 and product of 6 agree with the coefficients.

  **C implementation** [roots.h:133 (lmx_polyf_findroots_durandkerner)](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Froots.h&lang=en#line-133) · [LMX adapter: polynomial.lm2:16](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fpolynomial.lm2&lang=en#line-16)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7f4dcfac3dc36578).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8160 (liquid_dsp: polyf_findroots_durandkerner)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: polynomial.lm2:16](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fpolynomial.lm2&lang=en#line-16)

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

- [`audio\dsp\symstreamcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29807)

  Copy object recursively including all internal objects and state

  **Call shape [`symstreamcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29807):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_copy(input__q)
  ```

  **C implementation:** [symstream.proto.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-103)

  Source: [liquid.h:7342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7342) · [LMX adapter: audio.lm2:29801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29801) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29801)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_701751f6fdf59885).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7397 (liquid_dsp: symstreamcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29801)

- [`audio\dsp\symstreamcf_create`](../../docs/core_catalog/bindings/audio.lm2#L27537)

  Create symstream object with default parameters. This is equivalent to invoking the create_linear() method with _ftype=LIQUID_FIRFILT_ARKAISER, _k=2, _m=7, _beta=0.3, and with _ms=LIQUID_MODEM_QPSK

  **Call shape [`symstreamcf_create`](../../docs/core_catalog/bindings/audio.lm2#L27537):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_create()
  ```

  **C implementation:** [symstream.proto.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-46)

  Source: [liquid.h:7324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7324) · [LMX adapter: audio.lm2:27530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27530) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:27530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27530)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e9f0181235feda25).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7397 (liquid_dsp: symstreamcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:27530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27530)

- [`audio\dsp\symstreamcf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L15987)

  Create symstream object with linear modulation

  **Call shape [`symstreamcf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L15987):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_create_linear(input__ftype input__k input__m input__beta input__ms)
  ```

  **C implementation:** [symstream.proto.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-61)

  Source: [liquid.h:7330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7330) · [LMX adapter: audio.lm2:15974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15974) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:15974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15974)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1b390c3189b58733).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7397 (liquid_dsp: symstreamcf_create_linear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:15974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15974)

- [`audio\dsp\symstreamcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29839)

  Destroy symstream object, freeing all internal memory

  **Call shape [`symstreamcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29839):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_destroy(input__q)
  ```

  **C implementation:** [symstream.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-124)

  Source: [liquid.h:7345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7345) · [LMX adapter: audio.lm2:29833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29833) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29833)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_10afbf820470c5a6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7397 (liquid_dsp: symstreamcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29833)

- [`audio\dsp\symstreamcf_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L29817)

  Get internal filter excess bandwidth factor

  **Call shape [`symstreamcf_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L29817):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_get_beta(input__q)
  ```

  **C implementation:** [symstream.proto.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-180)

  Source: [liquid.h:7368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7368) · [LMX adapter: audio.lm2:29811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29811) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29811)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_db8b84053d6c0576).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7397 (liquid_dsp: symstreamcf_get_beta)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29811)

- [`audio\dsp\symstreamcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29873)

  Get delay in samples

  **Call shape [`symstreamcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29873):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_get_delay(input__q)
  ```

  **C implementation:** [symstream.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-215)

  Source: [liquid.h:7381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7381) · [LMX adapter: audio.lm2:29867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29867) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29867)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d2bbd7a9e1610559).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7397 (liquid_dsp: symstreamcf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29867)

- [`audio\dsp\symstreamcf_get_ftype`](../../docs/core_catalog/bindings/audio.lm2#L29845)

  Get internal filter type

  **Call shape [`symstreamcf_get_ftype`](../../docs/core_catalog/bindings/audio.lm2#L29845):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_get_ftype(input__q)
  ```

  **C implementation:** [symstream.proto.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-162)

  Source: [liquid.h:7359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7359) · [LMX adapter: audio.lm2:29833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29833) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29833)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_24226fb48f568cfc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7397 (liquid_dsp: symstreamcf_get_ftype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29833)

- [`audio\dsp\symstreamcf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L29823)

  Get internal linear gain (before interpolation)

  **Call shape [`symstreamcf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L29823):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_get_gain(input__q)
  ```

  **C implementation:** [symstream.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-209)

  Source: [liquid.h:7378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7378) · [LMX adapter: audio.lm2:29811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29811) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29811)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_19c7fe38c5c54e1a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7397 (liquid_dsp: symstreamcf_get_gain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29811)

- [`audio\dsp\symstreamcf_get_k`](../../docs/core_catalog/bindings/audio.lm2#L29829)

  Get internal samples per symbol

  **Call shape [`symstreamcf_get_k`](../../docs/core_catalog/bindings/audio.lm2#L29829):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_get_k(input__q)
  ```

  **C implementation:** [symstream.proto.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-168)

  Source: [liquid.h:7362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7362) · [LMX adapter: audio.lm2:29811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29811) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29811)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1274b114570822b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7397 (liquid_dsp: symstreamcf_get_k)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29811)

- [`audio\dsp\symstreamcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L29879)

  Get internal filter semi-length

  **Call shape [`symstreamcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L29879):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_get_m(input__q)
  ```

  **C implementation:** [symstream.proto.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-174)

  Source: [liquid.h:7365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7365) · [LMX adapter: audio.lm2:29867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29867) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29867)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_20d8d88aa95867ce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7397 (liquid_dsp: symstreamcf_get_m)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29867)

- [`audio\dsp\symstreamcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29889)

  Get number of samples generated by the object so far _return : number of time-domain samples generated

  **Call shape [`symstreamcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L29889):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_get_num_samples_total(input__q)
  ```

  <a id="worked-capi_767a8907903e1bea"></a>
  **LMX example · `symstreamcf_get_num_samples_total`**

  Compare the result of `symstreamcf_get_num_samples_total` with a threshold of 16, including the boundary.

  ```lm2
  measured :ulonglong audio\dsp\liquid_dsp\symstreamcf_get_num_samples_total(_q)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [symstream.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-221)

  Source: [liquid.h:7384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7384) · [LMX adapter: audio.lm2:29883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29883) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29883)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_767a8907903e1bea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7397 (liquid_dsp: symstreamcf_get_num_samples_total)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29883)

- [`audio\dsp\symstreamcf_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L29851)

  Get internal linear modulation scheme

  **Call shape [`symstreamcf_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L29851):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_get_scheme(input__q)
  ```

  **C implementation:** [symstream.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-195)

  Source: [liquid.h:7371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7371) · [LMX adapter: audio.lm2:29833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29833) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29833)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_362a77eaeac254eb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7397 (liquid_dsp: symstreamcf_get_scheme)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29833)

- [`audio\dsp\symstreamcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29857)

  Print symstream object's parameters

  **Call shape [`symstreamcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29857):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_print(input__q)
  ```

  **C implementation:** [symstream.proto.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-138)

  Source: [liquid.h:7348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7348) · [LMX adapter: audio.lm2:29833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29833) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29833)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_51bd3119bb74d3c6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7397 (liquid_dsp: symstreamcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29833)

- [`audio\dsp\symstreamcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29863)

  Reset symstream internal state

  **Call shape [`symstreamcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29863):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_reset(input__q)
  ```

  **C implementation:** [symstream.proto.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-151)

  Source: [liquid.h:7351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7351) · [LMX adapter: audio.lm2:29833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29833) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29833)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d45aa8364e0f5714).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7397 (liquid_dsp: symstreamcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:29833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29833)

- [`audio\dsp\symstreamcf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L23737)

  Set internal linear gain (before interpolation)

  **Call shape [`symstreamcf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L23737):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_set_gain(input__q input__gain)
  ```

  **C implementation:** [symstream.proto.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-201)

  Source: [liquid.h:7374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7374) · [LMX adapter: audio.lm2:23729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23729) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:23729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23729)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3b59be4ef985f1b7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7397 (liquid_dsp: symstreamcf_set_gain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:23729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23729)

- [`audio\dsp\symstreamcf_set_scheme`](../../docs/core_catalog/bindings/audio.lm2#L23750)

  Set internal linear modulation scheme, leaving the filter parameters (interpolator) unmodified

  **Call shape [`symstreamcf_set_scheme`](../../docs/core_catalog/bindings/audio.lm2#L23750):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_set_scheme(input__q input__ms)
  ```

  **C implementation:** [symstream.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-187)

  Source: [liquid.h:7354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7354) · [LMX adapter: audio.lm2:23742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23742) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:23742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23742)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_72e31678aa5c3b4a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7397 (liquid_dsp: symstreamcf_set_scheme)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:23742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23742)

- [`audio\dsp\symstreamcf_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L23765)

  Write block of samples to output buffer

  **Call shape [`symstreamcf_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L23765):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamcf_write_samples(input__q input__buf input__buf_len)
  ```

  **C implementation:** [symstream.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstream.proto.c&lang=en#line-248)

  Source: [liquid.h:7389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7389) · [LMX adapter: audio.lm2:23755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23755) · [liquid.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:23755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23755)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0d8cdc730ed9e88f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7397 (liquid_dsp: symstreamcf_write_samples)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7397) · [LMX adapter: audio.lm2:23755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23755)

- [`audio\dsp\symstreamrcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29900)

  Copy object recursively including all internal objects and state

  **Call shape [`symstreamrcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29900):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_copy(input__q)
  ```

  **C implementation:** [symstreamr.proto.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-92)

  Source: [liquid.h:7427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7427) · [LMX adapter: audio.lm2:29894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29894) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29894)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2edb1fe27832901d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7477 (liquid_dsp: symstreamrcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29894)

- [`audio\dsp\symstreamrcf_create`](../../docs/core_catalog/bindings/audio.lm2#L27547)

  Create symstream object with default parameters. This is equivalent to invoking the create_linear() method with _ftype=LIQUID_FIRFILT_ARKAISER, _k=2, _m=7, _beta=0.3, and with _ms=LIQUID_MODEM_QPSK

  **Call shape [`symstreamrcf_create`](../../docs/core_catalog/bindings/audio.lm2#L27547):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_create()
  ```

  **C implementation:** [symstreamr.proto.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-41)

  Source: [liquid.h:7409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7409) · [LMX adapter: audio.lm2:27540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27540) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:27540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27540)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_73777ff2543c7dcd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7477 (liquid_dsp: symstreamrcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:27540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27540)

- [`audio\dsp\symstreamrcf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L15672)

  Create symstream object with linear modulation

  **Call shape [`symstreamrcf_create_linear`](../../docs/core_catalog/bindings/audio.lm2#L15672):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_create_linear(input__ftype input__bw input__m input__beta input__ms)
  ```

  **C implementation:** [symstreamr.proto.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-56)

  Source: [liquid.h:7415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7415) · [LMX adapter: audio.lm2:15658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15658) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:15658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15658)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_522ce1924bd4ec81).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7477 (liquid_dsp: symstreamrcf_create_linear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:15658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15658)

- [`audio\dsp\symstreamrcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29938)

  Destroy symstream object, freeing all internal memory

  **Call shape [`symstreamrcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29938):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_destroy(input__q)
  ```

  **C implementation:** [symstreamr.proto.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-113)

  Source: [liquid.h:7430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7430) · [LMX adapter: audio.lm2:29932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29932) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29932)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_46a59b45cbe2cf6d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7477 (liquid_dsp: symstreamrcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29932)

- [`audio\dsp\symstreamrcf_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L29910)

  Get internal filter excess bandwidth factor

  **Call shape [`symstreamrcf_get_beta`](../../docs/core_catalog/bindings/audio.lm2#L29910):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_get_beta(input__q)
  ```

  **C implementation:** [symstreamr.proto.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-171)

  Source: [liquid.h:7448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7448) · [LMX adapter: audio.lm2:29904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29904) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29904)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_137e50ac3234c8de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7477 (liquid_dsp: symstreamrcf_get_beta)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29904)

- [`audio\dsp\symstreamrcf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L29916)

  Get internal signal bandwidth (symbol rate)

  **Call shape [`symstreamrcf_get_bw`](../../docs/core_catalog/bindings/audio.lm2#L29916):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_get_bw(input__q)
  ```

  **C implementation:** [symstreamr.proto.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-159)

  Source: [liquid.h:7442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7442) · [LMX adapter: audio.lm2:29904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29904) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29904)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d4679293e15c875).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7477 (liquid_dsp: symstreamrcf_get_bw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29904)

- [`audio\dsp\symstreamrcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29922)

  Get delay in samples

  **Call shape [`symstreamrcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L29922):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_get_delay(input__q)
  ```

  **C implementation:** [symstreamr.proto.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-204)

  Source: [liquid.h:7466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7466) · [LMX adapter: audio.lm2:29904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29904) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29904)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9e8dadc5951b2d36).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7477 (liquid_dsp: symstreamrcf_get_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29904)

- [`audio\dsp\symstreamrcf_get_ftype`](../../docs/core_catalog/bindings/audio.lm2#L29944)

  Get internal filter type

  **Call shape [`symstreamrcf_get_ftype`](../../docs/core_catalog/bindings/audio.lm2#L29944):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_get_ftype(input__q)
  ```

  **C implementation:** [symstreamr.proto.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-153)

  Source: [liquid.h:7439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7439) · [LMX adapter: audio.lm2:29932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29932) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29932)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e2427cdac96173b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7477 (liquid_dsp: symstreamrcf_get_ftype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29932)

- [`audio\dsp\symstreamrcf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L29928)

  Get internal linear gain (before interpolation)

  **Call shape [`symstreamrcf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L29928):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_get_gain(input__q)
  ```

  **C implementation:** [symstreamr.proto.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-198)

  Source: [liquid.h:7463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7463) · [LMX adapter: audio.lm2:29904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29904) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29904)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_869ca21f4c826d44).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7477 (liquid_dsp: symstreamrcf_get_gain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29904)

- [`audio\dsp\symstreamrcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L29972)

  Get internal filter semi-length

  **Call shape [`symstreamrcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L29972):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_get_m(input__q)
  ```

  **C implementation:** [symstreamr.proto.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-165)

  Source: [liquid.h:7445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7445) · [LMX adapter: audio.lm2:29966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29966) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29966)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1bd8e93c2e4f70f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7477 (liquid_dsp: symstreamrcf_get_m)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29966)

- [`audio\dsp\symstreamrcf_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L29950)

  Get internal linear modulation scheme

  **Call shape [`symstreamrcf_get_scheme`](../../docs/core_catalog/bindings/audio.lm2#L29950):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_get_scheme(input__q)
  ```

  **C implementation:** [symstreamr.proto.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-185)

  Source: [liquid.h:7456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7456) · [LMX adapter: audio.lm2:29932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29932) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29932)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2049ed69f5c50861).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7477 (liquid_dsp: symstreamrcf_get_scheme)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29932)

- [`audio\dsp\symstreamrcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29956)

  Print symstream object's parameters

  **Call shape [`symstreamrcf_print`](../../docs/core_catalog/bindings/audio.lm2#L29956):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_print(input__q)
  ```

  **C implementation:** [symstreamr.proto.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-128)

  Source: [liquid.h:7433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7433) · [LMX adapter: audio.lm2:29932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29932) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29932)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3a06c655249c5b9f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7477 (liquid_dsp: symstreamrcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29932)

- [`audio\dsp\symstreamrcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29962)

  Reset symstream internal state

  **Call shape [`symstreamrcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29962):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_reset(input__q)
  ```

  **C implementation:** [symstreamr.proto.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-142)

  Source: [liquid.h:7436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7436) · [LMX adapter: audio.lm2:29932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29932) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29932)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9a07b5be203f251e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7477 (liquid_dsp: symstreamrcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:29932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29932)

- [`audio\dsp\symstreamrcf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L23778)

  Set internal linear gain (before interpolation)

  **Call shape [`symstreamrcf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L23778):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_set_gain(input__q input__gain)
  ```

  **C implementation:** [symstreamr.proto.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-191)

  Source: [liquid.h:7459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7459) · [LMX adapter: audio.lm2:23770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23770) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:23770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23770)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5675237609e7c384).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7477 (liquid_dsp: symstreamrcf_set_gain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:23770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23770)

- [`audio\dsp\symstreamrcf_set_scheme`](../../docs/core_catalog/bindings/audio.lm2#L23791)

  Set internal linear modulation scheme, leaving the filter parameters (interpolator) unmodified

  **Call shape [`symstreamrcf_set_scheme`](../../docs/core_catalog/bindings/audio.lm2#L23791):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_set_scheme(input__q input__ms)
  ```

  **C implementation:** [symstreamr.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-178)

  Source: [liquid.h:7451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7451) · [LMX adapter: audio.lm2:23783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23783) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:23783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23783)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9989634be4979788).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7477 (liquid_dsp: symstreamrcf_set_scheme)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:23783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23783)

- [`audio\dsp\symstreamrcf_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L23806)

  Write block of samples to output buffer

  **Call shape [`symstreamrcf_write_samples`](../../docs/core_catalog/bindings/audio.lm2#L23806):**

  ```lm2
  audio\dsp\liquid_dsp\symstreamrcf_write_samples(input__q input__buf input__buf_len)
  ```

  **C implementation:** [symstreamr.proto.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fframing%2Fsrc%2Fsymstreamr.proto.c&lang=en#line-238)

  Source: [liquid.h:7469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7469) · [LMX adapter: audio.lm2:23796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23796) · [liquid.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:23796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23796)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9d5c69800fb84077).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7477 (liquid_dsp: symstreamrcf_write_samples)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7477) · [LMX adapter: audio.lm2:23796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23796)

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

- [`audio\dsp\synth_crcf_adjust_frequency`](../../docs/core_catalog/bindings/audio.lm2#L24059)

  **Call shape [`synth_crcf_adjust_frequency`](../../docs/core_catalog/bindings/audio.lm2#L24059):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_adjust_frequency(input__q input__df)
  ```

  **C implementation:** [synth.proto.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-101)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24052) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6505d5451ae96667).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10099 (liquid_dsp: synth_crcf_adjust_frequency)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24052)

- [`audio\dsp\synth_crcf_adjust_phase`](../../docs/core_catalog/bindings/audio.lm2#L24070)

  **Call shape [`synth_crcf_adjust_phase`](../../docs/core_catalog/bindings/audio.lm2#L24070):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_adjust_phase(input__q input__dphi)
  ```

  **C implementation:** [synth.proto.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-113)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24063) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d430ba30ffd31bef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10099 (liquid_dsp: synth_crcf_adjust_phase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24063)

- [`audio\dsp\synth_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L18414)

  **Call shape [`synth_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L18414):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_create(input__table input__length)
  ```

  **C implementation:** [synth.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-55)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:18406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18406)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_076179db7ea01e3e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10099 (liquid_dsp: synth_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:18406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18406)

- [`audio\dsp\synth_crcf_despread`](../../docs/core_catalog/bindings/audio.lm2#L24148)

  **Call shape [`synth_crcf_despread`](../../docs/core_catalog/bindings/audio.lm2#L24148):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_despread(input__q input__x input__y)
  ```

  **C implementation:** [synth.proto.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-238)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24138) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fd5becd9ec4b3dc3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10099 (liquid_dsp: synth_crcf_despread)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24138)

- [`audio\dsp\synth_crcf_despread_triple`](../../docs/core_catalog/bindings/audio.lm2#L24164)

  **Call shape [`synth_crcf_despread_triple`](../../docs/core_catalog/bindings/audio.lm2#L24164):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_despread_triple(input__q input__x input__early input__punctual input__late)
  ```

  **C implementation:** [synth.proto.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-255)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24153) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ebdda31db07f0285).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10099 (liquid_dsp: synth_crcf_despread_triple)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24153)

- [`audio\dsp\synth_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30296)

  **Call shape [`synth_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30296):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_destroy(input__q)
  ```

  **C implementation:** [synth.proto.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-74)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:30291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30291) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f98a2720dd3d80d1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10099 (liquid_dsp: synth_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:30291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30291)

- [`audio\dsp\synth_crcf_get_current`](../../docs/core_catalog/bindings/audio.lm2#L30265)

  **Call shape [`synth_crcf_get_current`](../../docs/core_catalog/bindings/audio.lm2#L30265):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_get_current(input__q)
  ```

  **C implementation:** [synth.proto.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-143)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:30259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30259) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_81f2f42a862ae132).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10099 (liquid_dsp: synth_crcf_get_current)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:30259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30259)

- [`audio\dsp\synth_crcf_get_frequency`](../../docs/core_catalog/bindings/audio.lm2#L30249)

  get/set/adjust internal frequency/phase

  **Call shape [`synth_crcf_get_frequency`](../../docs/core_catalog/bindings/audio.lm2#L30249):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_get_frequency(input__q)
  ```

  **C implementation:** [synth.proto.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-133)

  Source: [liquid.h:10047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10047) · [LMX adapter: audio.lm2:30242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30242) · [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:30242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30242)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ff3696ede86c925d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10099 (liquid_dsp: synth_crcf_get_frequency)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:30242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30242)

- [`audio\dsp\synth_crcf_get_half_next`](../../docs/core_catalog/bindings/audio.lm2#L30271)

  **Call shape [`synth_crcf_get_half_next`](../../docs/core_catalog/bindings/audio.lm2#L30271):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_get_half_next(input__q)
  ```

  **C implementation:** [synth.proto.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-153)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:30259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30259) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b37c87948e49c220).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10099 (liquid_dsp: synth_crcf_get_half_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:30259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30259)

- [`audio\dsp\synth_crcf_get_half_previous`](../../docs/core_catalog/bindings/audio.lm2#L30277)

  **Call shape [`synth_crcf_get_half_previous`](../../docs/core_catalog/bindings/audio.lm2#L30277):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_get_half_previous(input__q)
  ```

  **C implementation:** [synth.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-148)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:30259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30259) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1eece961c44520a7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10099 (liquid_dsp: synth_crcf_get_half_previous)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:30259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30259)

- [`audio\dsp\synth_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L30287)

  **Call shape [`synth_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L30287):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_get_length(input__q)
  ```

  <a id="worked-capi_9067c865a3a152a9"></a>
  **LMX example · `synth_crcf_get_length`**

  Compare the result of `synth_crcf_get_length` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint audio\dsp\liquid_dsp\synth_crcf_get_length(_q)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [synth.proto.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-138)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:30281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30281) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9067c865a3a152a9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10099 (liquid_dsp: synth_crcf_get_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:30281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30281)

- [`audio\dsp\synth_crcf_get_phase`](../../docs/core_catalog/bindings/audio.lm2#L30255)

  **Call shape [`synth_crcf_get_phase`](../../docs/core_catalog/bindings/audio.lm2#L30255):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_get_phase(input__q)
  ```

  **C implementation:** [synth.proto.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-127)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:30242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30242) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_27a0ce0b9ca2ba10).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10099 (liquid_dsp: synth_crcf_get_phase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:30242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30242)

- [`audio\dsp\synth_crcf_mix_block_down`](../../docs/core_catalog/bindings/audio.lm2#L24181)

  Rotate input vector down by SYNTH angle (stepping)

  **Call shape [`synth_crcf_mix_block_down`](../../docs/core_catalog/bindings/audio.lm2#L24181):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_mix_block_down(input__q input__x input__y input__n)
  ```

  **C implementation:** [synth.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-216)

  Source: [liquid.h:10078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10078) · [LMX adapter: audio.lm2:24169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24169) · [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24169)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d7878eeb8ba6441b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10099 (liquid_dsp: synth_crcf_mix_block_down)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24169)

- [`audio\dsp\synth_crcf_mix_block_up`](../../docs/core_catalog/bindings/audio.lm2#L24192)

  Rotate input vector up by SYNTH angle (stepping)

  **Call shape [`synth_crcf_mix_block_up`](../../docs/core_catalog/bindings/audio.lm2#L24192):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_mix_block_up(input__q input__x input__y input__n)
  ```

  **C implementation:** [synth.proto.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-204)

  Source: [liquid.h:10072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10072) · [LMX adapter: audio.lm2:24169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24169) · [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24169)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c40e3abe15a5c743).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10099 (liquid_dsp: synth_crcf_mix_block_up)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24169)

- [`audio\dsp\synth_crcf_mix_down`](../../docs/core_catalog/bindings/audio.lm2#L24115)

  Rotate input sample down by SYNTH angle (no stepping)

  **Call shape [`synth_crcf_mix_down`](../../docs/core_catalog/bindings/audio.lm2#L24115):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_mix_down(input__q input__x input__y)
  ```

  **C implementation:** [synth.proto.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-199)

  Source: [liquid.h:10069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10069) · [LMX adapter: audio.lm2:24104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24104) · [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24104)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4f807c8ebab2f204).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10099 (liquid_dsp: synth_crcf_mix_down)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24104)

- [`audio\dsp\synth_crcf_mix_up`](../../docs/core_catalog/bindings/audio.lm2#L24125)

  Rotate input sample up by SYNTH angle (no stepping)

  **Call shape [`synth_crcf_mix_up`](../../docs/core_catalog/bindings/audio.lm2#L24125):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_mix_up(input__q input__x input__y)
  ```

  **C implementation:** [synth.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-194)

  Source: [liquid.h:10066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10066) · [LMX adapter: audio.lm2:24104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24104) · [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24104)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_225c0c535132791e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10099 (liquid_dsp: synth_crcf_mix_up)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24104)

- [`audio\dsp\synth_crcf_pll_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L24048)

  pll : phase-locked loop

  **Call shape [`synth_crcf_pll_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L24048):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_pll_set_bandwidth(input__q input__bandwidth)
  ```

  **C implementation:** [synth.proto.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-166)

  Source: [liquid.h:10062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10062) · [LMX adapter: audio.lm2:24039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24039) · [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24039)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_be396e3e48fa6905).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10099 (liquid_dsp: synth_crcf_pll_set_bandwidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24039)

- [`audio\dsp\synth_crcf_pll_step`](../../docs/core_catalog/bindings/audio.lm2#L24077)

  **Call shape [`synth_crcf_pll_step`](../../docs/core_catalog/bindings/audio.lm2#L24077):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_pll_step(input__q input__dphi)
  ```

  **C implementation:** [synth.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-178)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24063) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_991e2bef8720deb6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10099 (liquid_dsp: synth_crcf_pll_step)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24063)

- [`audio\dsp\synth_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30302)

  **Call shape [`synth_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L30302):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_reset(input__q)
  ```

  **C implementation:** [synth.proto.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-84)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:30291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30291) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_139857a04cf68e35).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10099 (liquid_dsp: synth_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:30291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30291)

- [`audio\dsp\synth_crcf_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L24088)

  **Call shape [`synth_crcf_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L24088):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_set_frequency(input__q input__f)
  ```

  **C implementation:** [synth.proto.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-96)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24081) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c79a49a7eeadea24).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10099 (liquid_dsp: synth_crcf_set_frequency)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24081)

- [`audio\dsp\synth_crcf_set_phase`](../../docs/core_catalog/bindings/audio.lm2#L24099)

  **Call shape [`synth_crcf_set_phase`](../../docs/core_catalog/bindings/audio.lm2#L24099):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_set_phase(input__q input__phi)
  ```

  **C implementation:** [synth.proto.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-106)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24092) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_162f982009e03459).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10099 (liquid_dsp: synth_crcf_set_phase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24092)

- [`audio\dsp\synth_crcf_spread`](../../docs/core_catalog/bindings/audio.lm2#L24133)

  **Call shape [`synth_crcf_spread`](../../docs/core_catalog/bindings/audio.lm2#L24133):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_spread(input__q input__x input__y)
  ```

  **C implementation:** [synth.proto.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-228)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24104) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5971fa78604f2cf1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10099 (liquid_dsp: synth_crcf_spread)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:24104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24104)

- [`audio\dsp\synth_crcf_step`](../../docs/core_catalog/bindings/audio.lm2#L30308)

  **Call shape [`synth_crcf_step`](../../docs/core_catalog/bindings/audio.lm2#L30308):**

  ```lm2
  audio\dsp\liquid_dsp\synth_crcf_step(input__q)
  ```

  **C implementation:** [synth.proto.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-119)

  Source: [liquid.h:10099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:30291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30291) · [synth.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fsynth.proto.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c8affb4340ba1f03).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10099 (liquid_dsp: synth_crcf_step)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10099) · [LMX adapter: audio.lm2:30291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30291)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
