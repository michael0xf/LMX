# Numeric and special functions

Numeric and special functions — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio.dsp`.

Numeric methods evaluate special functions, polynomials and supporting quantities for signal processing. Arguments are explicit; coefficients and valid domains belong to each particular function.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4719) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-numeric"></a>
## Numeric and special functions


<a id="family-dsp-special"></a>
### Special functions

| Arguments | Meaning and use |
| --- | --- |
| `_z`, `_alpha`, `_beta`, `_nu`, `_n` | Argument and order parameters of special functions: Gamma, Bessel and related functions. |
| `_q`, `q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_level`, `_callback`, `_context`, `_config`, `_fid` | Log settings: message threshold, callback with user data, configuration or output stream. |
| `_i`, `_wlen` | Index and window length for auxiliary window functions. |

- [`audio.dsp\liquid_lnbesselif`](../../docs/core_catalog/bindings/audio.lm2#L8092)

  log Modified Bessel function of the first kind

  **Call shape [`liquid_lnbesselif`](../../docs/core_catalog/bindings/audio.lm2#L8092):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_lnbesselif(input__nu input__z)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  log(I_v(z)) : log Modified Bessel function of the first kind

  </details>

  **C implementation:** [math.bessel.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=en#line-42)

  Source: [math.bessel.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=en#line-40) · [liquid.h:7827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7827) · [LMX adapter: audio.lm2:8071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8071)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7366c55eda5af87c).

  <a id="reading-method-capi_7366c55eda5af87c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_besseljf`](../../docs/core_catalog/bindings/audio.lm2#L8085)

  Bessel function of the first kind

  **Call shape [`liquid_besseljf`](../../docs/core_catalog/bindings/audio.lm2#L8085):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_besseljf(input__nu input__z)
  ```

  **C implementation:** [math.bessel.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=en#line-124)

  Source: [math.bessel.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=en#line-122) · [liquid.h:7836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7836) · [LMX adapter: audio.lm2:8071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8071)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a92a735acc89eea7).

  <a id="reading-method-capi_a92a735acc89eea7"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_besselj0f`](../../docs/core_catalog/bindings/audio.lm2#L8408)

  Bessel function of the first kind (order zero)

  **Call shape [`liquid_besselj0f`](../../docs/core_catalog/bindings/audio.lm2#L8408):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_besselj0f(input__z)
  ```

  **C implementation:** [math.bessel.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=en#line-170)

  Source: [math.bessel.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=en#line-168) · [liquid.h:7839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7839) · [LMX adapter: audio.lm2:8390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8390)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_da908e6db2bc586e).

  <a id="reading-method-capi_da908e6db2bc586e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_besselif`](../../docs/core_catalog/bindings/audio.lm2#L8078)

  Modified Bessel function of the first kind

  **Call shape [`liquid_besselif`](../../docs/core_catalog/bindings/audio.lm2#L8078):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_besselif(input__nu input__z)
  ```

  **C implementation:** [math.bessel.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=en#line-94)

  Source: [math.bessel.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=en#line-93) · [liquid.h:7830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7830) · [LMX adapter: audio.lm2:8071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8071)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1e9fbb5bda1c8fc6).

  <a id="reading-method-capi_1e9fbb5bda1c8fc6"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_besseli0f`](../../docs/core_catalog/bindings/audio.lm2#L8402)

  Modified Bessel function of the first kind (order zero)

  **Call shape [`liquid_besseli0f`](../../docs/core_catalog/bindings/audio.lm2#L8402):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_besseli0f(input__z)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  I_0(z) : Modified bessel function of the first kind (order zero)

  </details>

  **C implementation:** [math.bessel.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=en#line-117)

  Source: [math.bessel.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=en#line-116) · [liquid.h:7833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7833) · [LMX adapter: audio.lm2:8390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8390)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_94f3d58dbc1a8d14).

  <a id="reading-method-capi_94f3d58dbc1a8d14"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_MarcumQ1f`](../../docs/core_catalog/bindings/audio.lm2#L7950)

  Marcum Q-function (M=1)

  **Call shape [`liquid_MarcumQ1f`](../../docs/core_catalog/bindings/audio.lm2#L7950):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_MarcumQ1f(input__alpha input__beta)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Marcum Q-function (M=1)
  TODO : check this computation
  [Helstrom:1960], [Proakis:2001]

  </details>

  **C implementation:** [math.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=en#line-87)

  Source: [math.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=en#line-83) · [liquid.h:7851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7851) · [LMX adapter: audio.lm2:7943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7943)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cb809efabb8a2181).

  <a id="reading-method-capi_cb809efabb8a2181"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_MarcumQf`](../../docs/core_catalog/bindings/audio.lm2#L15652)

  Marcum Q-function

  **Call shape [`liquid_MarcumQf`](../../docs/core_catalog/bindings/audio.lm2#L15652):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_MarcumQf(input__M input__alpha input__beta)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Marcum Q-function
  TODO : check this computation
  [Helstrom:1960], [Proakis:2001], [Helstrom:1992]

  </details>

  **C implementation:** [math.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=en#line-55)

  Source: [math.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=en#line-51) · [liquid.h:7846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7846) · [LMX adapter: audio.lm2:15643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15643)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1f3e410cce269081).

  <a id="reading-method-capi_1f3e410cce269081"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_Qf`](../../docs/core_catalog/bindings/audio.lm2#L8396)

  Q function

  **Call shape [`liquid_Qf`](../../docs/core_catalog/bindings/audio.lm2#L8396):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_Qf(input__z)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  infty
  Q(z) = 1/sqrt(2 pi) int { exp(-u^2/2) du }
  z

  Q(z) = (1/2)*(1 - erf(z/sqrt(2)))

  </details>

  **C implementation:** [math.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=en#line-46)

  Source: [math.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=en#line-41) · [liquid.h:7843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7843) · [LMX adapter: audio.lm2:8390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8390)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6032ae63b353e2cf).

  <a id="reading-method-capi_6032ae63b353e2cf"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_gammaf`](../../docs/core_catalog/bindings/audio.lm2#L8414)

  Gamma(z)

  **Call shape [`liquid_gammaf`](../../docs/core_catalog/bindings/audio.lm2#L8414):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_gammaf(input__z)
  ```

  **C implementation:** [math.gamma.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=en#line-74)

  Source: [liquid.h:7807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7807) · [LMX adapter: audio.lm2:8390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8390) · [liquid.h:7808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7808) · [LMX adapter: audio.lm2:8390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8390)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_658da9d4e126f5d0).

  <a id="reading-method-capi_658da9d4e126f5d0"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_invgauss`](../../docs/core_catalog/bindings/audio.lm2#L18309)

  n-dimensional inverse Gauss utility function (minimum at _v = {0,0,0...}

  **Call shape [`liquid_invgauss`](../../docs/core_catalog/bindings/audio.lm2#L18309):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_invgauss(input__userdata input__v input__n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  n-dimensional inverse Gauss utility function (minimum at _v = {1,1,1...}

  </details>

  **C implementation:** [utilities.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=en#line-55)

  Source: [utilities.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=en#line-51) · [liquid.h:10146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10146) · [LMX adapter: audio.lm2:18299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18299)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bda28eaafb09468e).

  <a id="reading-method-capi_bda28eaafb09468e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_lngammaf`](../../docs/core_catalog/bindings/audio.lm2#L8420)

  MODULE : math

  **Call shape [`liquid_lngammaf`](../../docs/core_catalog/bindings/audio.lm2#L8420):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_lngammaf(input__z)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ln( Gamma(z) )

  gamma functions

  liquid_lngammaf()        :   log( Gamma(z) )
  liquid_gammaf()          :   Gamma(z)
  liquid_lnlowergammaf()   :   log( gamma(z,a) ), lower incomplete
  liquid_lnuppergammaf()   :   log( Gamma(z,a) ), upper incomplete
  liquid_lowergammaf()     :   gamma(z,a), lower incomplete
  liquid_uppergammaf()     :   Gamma(z,a), upper incomplete
  liquid_factorialf()      :   z!

  </details>

  **C implementation:** [math.gamma.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=en#line-43)

  Source: [math.gamma.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=en#line-23) · [liquid.h:7800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7800) · [LMX adapter: audio.lm2:8390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8390)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_126a499af3c84399).

  <a id="reading-method-capi_126a499af3c84399"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_lnlowergammaf`](../../docs/core_catalog/bindings/audio.lm2#L8432)

  lower incomplete gamma function

  **Call shape [`liquid_lnlowergammaf`](../../docs/core_catalog/bindings/audio.lm2#L8432):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_lnlowergammaf(input__z input__alpha)
  ```

  **C implementation:** [math.gamma.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=en#line-96)

  Source: [math.gamma.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=en#line-93) · [liquid.h:7810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7810) · [LMX adapter: audio.lm2:8424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8424)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5398e66ac671db7b).

  <a id="reading-method-capi_5398e66ac671db7b"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_lnuppergammaf`](../../docs/core_catalog/bindings/audio.lm2#L8440)

  upper incomplete gamma function

  **Call shape [`liquid_lnuppergammaf`](../../docs/core_catalog/bindings/audio.lm2#L8440):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_lnuppergammaf(input__z input__alpha)
  ```

  **C implementation:** [math.gamma.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=en#line-136)

  Source: [math.gamma.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=en#line-135) · [liquid.h:7813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7813) · [LMX adapter: audio.lm2:8424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8424)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3f30b7f30f24d4e).

  <a id="reading-method-capi_f3f30b7f30f24d4e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_log`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_028aff9a92fc9a9b)

  append a log message to the logger

  **Call form `liquid_log`:** variadic arguments require a finite typed specialization

  **C implementation — source variants:** [logging.c:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-621) · [logging.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-767)

  Source: [liquid.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-498) · [LMX description: acoustic_liquid_dsp.lmx:1692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1692) · [liquid.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-504) · [LMX description: acoustic_liquid_dsp.lmx:1692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1692)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_028aff9a92fc9a9b).

  <a id="reading-method-capi_028aff9a92fc9a9b"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_logger_add_callback`](../../docs/core_catalog/bindings/audio.lm2#L16613)

  add callback with context

  **Call shape [`liquid_logger_add_callback`](../../docs/core_catalog/bindings/audio.lm2#L16613):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_add_callback(input__q input__callback input__context input__level)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  add callback with context

  </details>

  **C implementation — source variants:** [logging.c:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-461) · [logging.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-732)

  Source: [logging.c:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-731) · [liquid.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-431) · [LMX adapter: audio.lm2:16601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16601)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cd0c12c009d1cd5f).

  <a id="reading-method-capi_cd0c12c009d1cd5f"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_logger_add_file`](../../docs/core_catalog/bindings/audio.lm2#L16641)

  add file pointer for which to append logs; use :api:`liquid_logger_close_file` to cease appending to the file

  **Call shape [`liquid_logger_add_file`](../../docs/core_catalog/bindings/audio.lm2#L16641):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_add_file(input__q input__fid input__level)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  add file pointer for which to append logs; when file is closed, the callback

  </details>

  **C implementation — source variants:** [logging.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-488) · [logging.c:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-739)

  Source: [logging.c:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-738) · [liquid.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-441) · [LMX adapter: audio.lm2:16631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16631)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_38d0f7fd4dd6071a).

  <a id="reading-method-capi_38d0f7fd4dd6071a"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_logger_add_filename`](../../docs/core_catalog/bindings/audio.lm2#L16534)

  open file for appending logs, returning pointer to file handle (or NULL upon error); use :api:`liquid_logger_close_file` to cease appending to the file _fid : file handle _return : FILE pointer if file was successfully opened for writing, otherwise NULL

  **Call shape [`liquid_logger_add_filename`](../../docs/core_catalog/bindings/audio.lm2#L16534):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_add_filename(input__q input__filename input__level)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  open file for appending logs, returning pointer to file handle (or NULL upon
  error); when file is closed, the callback will cease appending to the file

  </details>

  **C implementation — source variants:** [logging.c:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-496) · [logging.c:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-746)

  Source: [logging.c:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-744) · [liquid.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-450) · [LMX adapter: audio.lm2:16522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16522)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fba2cd031025364d).

  <a id="reading-method-capi_fba2cd031025364d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_logger_close_file`](../../docs/core_catalog/bindings/audio.lm2#L16626)

  close file and remove from callback list

  **Call shape [`liquid_logger_close_file`](../../docs/core_catalog/bindings/audio.lm2#L16626):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_close_file(input__q input__fid)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  close file and remove from callback list

  </details>

  **C implementation — source variants:** [logging.c:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-512) · [logging.c:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-755)

  Source: [logging.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-511) · [liquid.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-460) · [LMX adapter: audio.lm2:16618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16618)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fdc47baacf678fe3).

  <a id="reading-method-capi_fdc47baacf678fe3"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_logger_create`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_32a3f9c0da9f80a6)

  create logger object with default parameters

  **Call form `liquid_logger_create`:** C99 f() does not establish the argument contract

  **C implementation — source variants:** [logging.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-286) · [logging.c:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-699)

  Source: [liquid.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-394) · [LMX description: acoustic_liquid_dsp.lmx:1704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1704) · [liquid.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-395) · [LMX description: acoustic_liquid_dsp.lmx:1704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1704)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_32a3f9c0da9f80a6).

  <a id="reading-method-capi_32a3f9c0da9f80a6"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_logger_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9535)

  destroy logger object, freeing all internal memory

  **Call shape [`liquid_logger_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9535):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_destroy(input__q)
  ```

  **C implementation — source variants:** [logging.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-293) · [logging.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-706)

  Source: [logging.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-705) · [liquid.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-397) · [LMX adapter: audio.lm2:9529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9529)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5f229153547284a0).

  <a id="reading-method-capi_5f229153547284a0"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_logger_get_config`](../../docs/core_catalog/bindings/audio.lm2#L9557)

  get output configuration

  **Call shape [`liquid_logger_get_config`](../../docs/core_catalog/bindings/audio.lm2#L9557):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_get_config(input_q)
  ```

  **C implementation:** [logging.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-365)

  Source: [logging.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-364) · [liquid.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-415) · [LMX adapter: audio.lm2:9551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9551)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_125a2bb08e851ddc).

  <a id="reading-method-capi_125a2bb08e851ddc"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_logger_get_level`](../../docs/core_catalog/bindings/audio.lm2#L9563)

  get logging level for main display

  **Call shape [`liquid_logger_get_level`](../../docs/core_catalog/bindings/audio.lm2#L9563):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_get_level(input_q)
  ```

  **C implementation:** [logging.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-349)

  Source: [liquid.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-409) · [LMX adapter: audio.lm2:9551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9551) · [liquid.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-410) · [LMX adapter: audio.lm2:9551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9551)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9f7a2691415b5a88).

  <a id="reading-method-capi_9f7a2691415b5a88"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_logger_get_num_callbacks`](../../docs/core_catalog/bindings/audio.lm2#L9573)

  get the number of callbacks currently used _return : the number of callbacks currently used

  **Call shape [`liquid_logger_get_num_callbacks`](../../docs/core_catalog/bindings/audio.lm2#L9573):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_get_num_callbacks(input_q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  get the number of callbacks currently used

  </details>

  **C implementation — source variants:** [logging.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-571) · [logging.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-760)

  Source: [logging.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-759) · [liquid.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-466) · [LMX adapter: audio.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9567)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_847ba0c6da7ad4fc).

  <a id="reading-method-capi_847ba0c6da7ad4fc"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_logger_get_num_debug`](../../docs/core_catalog/bindings/audio.lm2#L9579)

  get the number of "debug" log events _return : the number of "debug" events logged

  **Call shape [`liquid_logger_get_num_debug`](../../docs/core_catalog/bindings/audio.lm2#L9579):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_get_num_debug(input_q)
  ```

  **C implementation:** [logging.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-596)

  Source: [liquid.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-478) · [LMX adapter: audio.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9567) · [liquid.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-480) · [LMX adapter: audio.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9567)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ecedc556b816912a).

  <a id="reading-method-capi_ecedc556b816912a"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_logger_get_num_error`](../../docs/core_catalog/bindings/audio.lm2#L9585)

  get the number of "error" log events _return : the number of "error" events logged

  **Call shape [`liquid_logger_get_num_error`](../../docs/core_catalog/bindings/audio.lm2#L9585):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_get_num_error(input_q)
  ```

  **C implementation:** [logging.c:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-611)

  Source: [liquid.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-490) · [LMX adapter: audio.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9567) · [liquid.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-492) · [LMX adapter: audio.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9567)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b0defe42f87a078).

  <a id="reading-method-capi_2b0defe42f87a078"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_logger_get_num_events`](../../docs/core_catalog/bindings/audio.lm2#L9591)

  get the total number of log events _return : the total number of log events

  **Call shape [`liquid_logger_get_num_events`](../../docs/core_catalog/bindings/audio.lm2#L9591):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_get_num_events(input_q)
  ```

  **C implementation:** [logging.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-583)

  Source: [liquid.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-470) · [LMX adapter: audio.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9567) · [liquid.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-472) · [LMX adapter: audio.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9567)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6974ef998c9d0b09).

  <a id="reading-method-capi_6974ef998c9d0b09"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_logger_get_num_fatal`](../../docs/core_catalog/bindings/audio.lm2#L9597)

  get the number of "fatal" log events _return : the number of "fatal" events logged

  **Call shape [`liquid_logger_get_num_fatal`](../../docs/core_catalog/bindings/audio.lm2#L9597):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_get_num_fatal(input_q)
  ```

  **C implementation:** [logging.c:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-616)

  Source: [liquid.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-494) · [LMX adapter: audio.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9567) · [liquid.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-496) · [LMX adapter: audio.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9567)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_249661479478034b).

  <a id="reading-method-capi_249661479478034b"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_logger_get_num_info`](../../docs/core_catalog/bindings/audio.lm2#L9603)

  get the number of "info" log events _return : the number of "info" events logged

  **Call shape [`liquid_logger_get_num_info`](../../docs/core_catalog/bindings/audio.lm2#L9603):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_get_num_info(input_q)
  ```

  **C implementation:** [logging.c:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-601)

  Source: [liquid.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-482) · [LMX adapter: audio.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9567) · [liquid.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-484) · [LMX adapter: audio.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9567)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a829a7ad4a11e996).

  <a id="reading-method-capi_a829a7ad4a11e996"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_logger_get_num_trace`](../../docs/core_catalog/bindings/audio.lm2#L9609)

  get the number of "trace" log events _return : the number of "trace" events logged

  **Call shape [`liquid_logger_get_num_trace`](../../docs/core_catalog/bindings/audio.lm2#L9609):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_get_num_trace(input_q)
  ```

  **C implementation:** [logging.c:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-591)

  Source: [liquid.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-474) · [LMX adapter: audio.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9567) · [liquid.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-476) · [LMX adapter: audio.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9567)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9f38fcd6afdb1aba).

  <a id="reading-method-capi_9f38fcd6afdb1aba"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_logger_get_num_warn`](../../docs/core_catalog/bindings/audio.lm2#L9615)

  get the number of "warning" log events _return : the number of "warning" events logged

  **Call shape [`liquid_logger_get_num_warn`](../../docs/core_catalog/bindings/audio.lm2#L9615):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_get_num_warn(input_q)
  ```

  **C implementation:** [logging.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-606)

  Source: [liquid.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-486) · [LMX adapter: audio.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9567) · [liquid.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-488) · [LMX adapter: audio.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9567)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_07a649b84593c87e).

  <a id="reading-method-capi_07a649b84593c87e"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_logger_print`](../../docs/core_catalog/bindings/audio.lm2#L9541)

  print logger information to stdout

  **Call shape [`liquid_logger_print`](../../docs/core_catalog/bindings/audio.lm2#L9541):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_print(input__q)
  ```

  **C implementation — source variants:** [logging.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-318) · [logging.c:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-714)

  Source: [logging.c:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-713) · [liquid.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-403) · [LMX adapter: audio.lm2:9529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9529)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_98062ca87ea320db).

  <a id="reading-method-capi_98062ca87ea320db"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_logger_reset`](../../docs/core_catalog/bindings/audio.lm2#L9547)

  reset internal logger object counters, reset level, clear callbacks

  **Call shape [`liquid_logger_reset`](../../docs/core_catalog/bindings/audio.lm2#L9547):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_reset(input__q)
  ```

  **C implementation — source variants:** [logging.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-299) · [logging.c:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-710)

  Source: [logging.c:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-709) · [liquid.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-400) · [LMX adapter: audio.lm2:9529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9529)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b3a2c271af32cd27).

  <a id="reading-method-capi_b3a2c271af32cd27"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_logger_set_config`](../../docs/core_catalog/bindings/audio.lm2#L16548)

  set output display configuration

  **Call shape [`liquid_logger_set_config`](../../docs/core_catalog/bindings/audio.lm2#L16548):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_set_config(input_q input__config)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  set output configuration

  </details>

  **C implementation — source variants:** [logging.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-356) · [logging.c:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-722)

  Source: [logging.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-355) · [liquid.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-412) · [LMX adapter: audio.lm2:16539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16539)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6c897ab084f60e18).

  <a id="reading-method-capi_6c897ab084f60e18"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_logger_set_config_str`](../../docs/core_catalog/bindings/audio.lm2#L16517)

  Configure the logging object based on string. This sets both the output display as well as the level to allow for easy command-line parsing.

  **Call shape [`liquid_logger_set_config_str`](../../docs/core_catalog/bindings/audio.lm2#L16517):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_set_config_str(input_q input__config)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  configure object based on string formatting

  </details>

  **C implementation:** [logging.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-372)

  Source: [logging.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-371) · [liquid.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-418) · [LMX adapter: audio.lm2:16507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16507)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7f02f4f86cb41ea9).

  <a id="reading-method-capi_7f02f4f86cb41ea9"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_logger_set_level`](../../docs/core_catalog/bindings/audio.lm2#L16560)

  set log level; any value below this will not be logged

  **Call shape [`liquid_logger_set_level`](../../docs/core_catalog/bindings/audio.lm2#L16560):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_set_level(input_q input__level)
  ```

  **C implementation — source variants:** [logging.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-335) · [logging.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-718)

  Source: [logging.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-717) · [liquid.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-406) · [LMX adapter: audio.lm2:16552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16552)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6743c215415dce50).

  <a id="reading-method-capi_6743c215415dce50"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_logger_set_lock`](../../docs/core_catalog/bindings/audio.lm2#L16596)

  add lock function with context

  **Call shape [`liquid_logger_set_lock`](../../docs/core_catalog/bindings/audio.lm2#L16596):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_set_lock(input__q input__callback input__context)
  ```

  **C implementation — source variants:** [logging.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-451) · [logging.c:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-726)

  Source: [liquid.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-423) · [LMX adapter: audio.lm2:16586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16586) · [liquid.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-427) · [LMX adapter: audio.lm2:16586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16586)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dfae10e75f76c60d).

  <a id="reading-method-capi_dfae10e75f76c60d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_lowergammaf`](../../docs/core_catalog/bindings/audio.lm2#L8448)

  lower incomplete gamma function

  **Call shape [`liquid_lowergammaf`](../../docs/core_catalog/bindings/audio.lm2#L8448):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_lowergammaf(input__z input__alpha)
  ```

  **C implementation:** [math.gamma.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=en#line-143)

  Source: [math.gamma.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=en#line-142) · [liquid.h:7816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7816) · [LMX adapter: audio.lm2:8424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8424)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c4989803c910f167).

  <a id="reading-method-capi_c4989803c910f167"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_triangular`](../../docs/core_catalog/bindings/audio.lm2#L30515)

  Triangular window

  **Call shape [`liquid_triangular`](../../docs/core_catalog/bindings/audio.lm2#L30515):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_triangular(input__i input__wlen input__n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Triangular window

  </details>

  **C implementation:** [windows.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-326)

  Source: [windows.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-325) · [liquid.h:7943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7943) · [LMX adapter: audio.lm2:30507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30507)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e114ae788987a8b2).

  <a id="reading-method-capi_e114ae788987a8b2"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_uppergammaf`](../../docs/core_catalog/bindings/audio.lm2#L8456)

  upper incomplete gamma function

  **Call shape [`liquid_uppergammaf`](../../docs/core_catalog/bindings/audio.lm2#L8456):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_uppergammaf(input__z input__alpha)
  ```

  **C implementation:** [math.gamma.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=en#line-149)

  Source: [math.gamma.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=en#line-148) · [liquid.h:7819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7819) · [LMX adapter: audio.lm2:8424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8424)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fec19d525eeb5749).

  <a id="reading-method-capi_fec19d525eeb5749"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\sincf`](../../docs/core_catalog/bindings/audio.lm2#L8222)

  sin(pi x) / (pi x)

  **Call shape [`sincf`](../../docs/core_catalog/bindings/audio.lm2#L8222):**

  ```lm2
  audio.dsp\liquid_dsp\sincf(input__x)
  ```

  <a id="worked-capi_460fee59c444a0ba"></a>
  **LMX example · `sincf`**

  Measure how far the result of `sincf` lies from `reference`.

  ```lm2
  float:
      observed := audio.dsp\liquid_dsp\sincf(_x), difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  <details>
  <summary>Details from the library documentation</summary>

  compute sinc(x) = sin(pi*x) / (pi*x)

  </details>

  **C implementation:** [math.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=en#line-127)

  Source: [math.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=en#line-126) · [liquid.h:7855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7855) · [LMX adapter: audio.lm2:8204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8204)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_460fee59c444a0ba).

  <a id="reading-method-capi_460fee59c444a0ba"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\triangular`](../../docs/core_catalog/bindings/audio.lm2#L30522)

  **Call shape [`triangular`](../../docs/core_catalog/bindings/audio.lm2#L30522):**

  ```lm2
  audio.dsp\liquid_dsp\triangular(input__i input__wlen input__n)
  ```

  **C implementation:** [windows.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-392)

  Source: [liquid.h:7982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7982) · [LMX adapter: audio.lm2:30507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30507) · [windows.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-392)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_07c890a0dfb9ccd0).

  <a id="reading-method-capi_07c890a0dfb9ccd0"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

<a id="family-dsp-phase"></a>
### Phase, scale and units

| Arguments | Meaning and use |
| --- | --- |
| `_theta`, `_n` | Array of `_n` phases in radians; `unwrap` modifies it in place to remove 2π jumps. |
| `_v`, `_val`, `_unit`, `_scale` | Value to express with a scale factor; `_unit`/`_scale` receive the selected unit and scale. |

- [`audio.dsp\liquid_convert_units`](../../docs/core_catalog/bindings/audio.lm2#L28520)

  convert a raw value into a metric-scaled magnitude and return the unit prefix, example: 0.01397 -> 13.97 with unit 'm'

  **Call shape [`liquid_convert_units`](../../docs/core_catalog/bindings/audio.lm2#L28520):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_convert_units(input__v)
  ```

  <a id="worked-capi_915e5fd82b4d51c5"></a>
  **LMX example · `liquid_convert_units`**

  Collect the inputs of `liquid_convert_units` in one method description.

  ```lm2
  ReadLiquidConvertUnits:
      _v :@float
      return: char
      run:
          return: audio.dsp\liquid_dsp\liquid_convert_units(_v)
  ```

  Calling `run` yields a `char` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  convert a raw value into a metric-scaled magnitude and return the unit prefix
  example: 0.01397 -> 13.97 with unit 'm'

  </details>

  **C implementation:** [utility.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Futility.c&lang=en#line-60)

  Source: [utility.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Futility.c&lang=en#line-58) · [liquid.h:11001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11001) · [LMX adapter: audio.lm2:28513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28513)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_915e5fd82b4d51c5).

  <a id="reading-method-capi_915e5fd82b4d51c5"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14097)

  get scale for constant, particularly for plotting purposes

  **Call shape [`liquid_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14097):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_get_scale(input__val input__unit input__scale)
  ```

  **C implementation:** [utility.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Futility.c&lang=en#line-40)

  Source: [utility.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Futility.c&lang=en#line-36) · [liquid.h:10993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10993) · [LMX adapter: audio.lm2:14087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14087)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0ea7408261cf456).

  <a id="reading-method-capi_f0ea7408261cf456"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_unwrap_phase`](../../docs/core_catalog/bindings/audio.lm2#L19333)

  nco utilities

  **Call shape [`liquid_unwrap_phase`](../../docs/core_catalog/bindings/audio.lm2#L19333):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_unwrap_phase(input__theta input__n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  unwrap phase of array (basic)

  unwrap phase of array (basic)

  </details>

  **C implementation:** [nco.utilities.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.utilities.c&lang=en#line-38)

  Source: [nco.utilities.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.utilities.c&lang=en#line-37) · [liquid.h:10022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10022) · [LMX adapter: audio.lm2:19326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19326)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fa32ce0658e16203).

  <a id="reading-method-capi_fa32ce0658e16203"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_unwrap_phase2`](../../docs/core_catalog/bindings/audio.lm2#L19340)

  unwrap phase of array (advanced)

  **Call shape [`liquid_unwrap_phase2`](../../docs/core_catalog/bindings/audio.lm2#L19340):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_unwrap_phase2(input__theta input__n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  unwrap phase of array (advanced)
  TODO: verify this method

  </details>

  **C implementation:** [nco.utilities.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.utilities.c&lang=en#line-50)

  Source: [nco.utilities.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.utilities.c&lang=en#line-48) · [liquid.h:10027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10027) · [LMX adapter: audio.lm2:19326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19326)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ff73819188aed6a9).

  <a id="reading-method-capi_ff73819188aed6a9"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

<a id="family-dsp-integer"></a>
### Integer supporting operations

| Arguments | Meaning and use |
| --- | --- |
| `_n`, `_p`, `_q`, `_base`, `_exp`, `_k`, `_x` | Integer arguments for factorization, modular exponentiation, primality or bit operations. |
| `_factors`, `_num_factors` | Array of factors found and destination for their count. |

- [`audio.dsp\liquid_factor`](../../docs/core_catalog/bindings/audio.lm2#L25556)

  compute number's prime factors

  **Call shape [`liquid_factor`](../../docs/core_catalog/bindings/audio.lm2#L25556):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_factor(input__n input__factors input__num_factors)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  compute number's prime factors

  </details>

  **C implementation:** [modular_arithmetic.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-55)

  Source: [modular_arithmetic.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-51) · [liquid.h:8192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8192) · [LMX adapter: audio.lm2:25547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25547)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cddd8eb24e4207c8).

  <a id="reading-method-capi_cddd8eb24e4207c8"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_factorialf`](../../docs/core_catalog/bindings/audio.lm2#L30930)

  n!

  **Call shape [`liquid_factorialf`](../../docs/core_catalog/bindings/audio.lm2#L30930):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_factorialf(input__n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  compute _n!

  </details>

  **C implementation:** [math.gamma.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=en#line-155)

  Source: [math.gamma.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=en#line-154) · [liquid.h:7822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7822) · [LMX adapter: audio.lm2:30924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30924)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f5e4b56cb9479d02).

  <a id="reading-method-capi_f5e4b56cb9479d02"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_gcd`](../../docs/core_catalog/bindings/audio.lm2#L31163)

  compute greatest common divisor between to integers \(p\) and \(q\)

  **Call shape [`liquid_gcd`](../../docs/core_catalog/bindings/audio.lm2#L31163):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_gcd(input__p input__q)
  ```

  **C implementation:** [modular_arithmetic.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-116)

  Source: [modular_arithmetic.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-115) · [liquid.h:8208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8208) · [LMX adapter: audio.lm2:31156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31156)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a0e85fa013befd5a).

  <a id="reading-method-capi_a0e85fa013befd5a"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_is_prime`](../../docs/core_catalog/bindings/audio.lm2#L30950)

  is number prime?

  **Call shape [`liquid_is_prime`](../../docs/core_catalog/bindings/audio.lm2#L30950):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_is_prime(input__n)
  ```

  <a id="worked-capi_a5f1c9643ff35e5f"></a>
  **LMX example · `liquid_is_prime`**

  Test 17 for primality.

  ```lm2
  candidate :uint 17
  prime :int audio.dsp\liquid_dsp\liquid_is_prime(candidate)
  ```

  Its only positive divisors are 1 and 17.

  <details>
  <summary>Details from the library documentation</summary>

  determine if number is prime (slow, simple method)
  https://en.ikipedia.org/wiki/Primality_test#Pseudocode
  (thanks to K. Rosenberg for the tip)

  </details>

  **C implementation:** [modular_arithmetic.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-34)

  Source: [modular_arithmetic.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-31) · [liquid.h:8189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8189) · [LMX adapter: audio.lm2:30944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30944)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a5f1c9643ff35e5f).

  <a id="reading-method-capi_a5f1c9643ff35e5f"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_modpow`](../../docs/core_catalog/bindings/audio.lm2#L30430)

  compute c = base^exp (mod n)

  **Call shape [`liquid_modpow`](../../docs/core_catalog/bindings/audio.lm2#L30430):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_modpow(input__base input__exp input__n)
  ```

  **C implementation:** [modular_arithmetic.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-147)

  Source: [modular_arithmetic.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-146) · [liquid.h:8212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8212) · [LMX adapter: audio.lm2:30422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30422)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d915f05bf47dfe11).

  <a id="reading-method-capi_d915f05bf47dfe11"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_nchoosek`](../../docs/core_catalog/bindings/audio.lm2#L30878)

  (n choose k) = n! / ( k! (n-k)! )

  **Call shape [`liquid_nchoosek`](../../docs/core_catalog/bindings/audio.lm2#L30878):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_nchoosek(input__n input__k)
  ```

  **C implementation:** [math.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=en#line-159)

  Source: [math.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=en#line-158) · [liquid.h:7861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7861) · [LMX adapter: audio.lm2:30871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30871)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3565e3717a48edd3).

  <a id="reading-method-capi_3565e3717a48edd3"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_nextpow2`](../../docs/core_catalog/bindings/audio.lm2#L31285)

  next power of 2 : y = ceil(log2(_x))

  **Call shape [`liquid_nextpow2`](../../docs/core_catalog/bindings/audio.lm2#L31285):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_nextpow2(input__x)
  ```

  **C implementation:** [math.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=en#line-142)

  Source: [math.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=en#line-141) · [liquid.h:7858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7858) · [LMX adapter: audio.lm2:31254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31254)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_12e5c14ec04c7a52).

  <a id="reading-method-capi_12e5c14ec04c7a52"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_primitive_root`](../../docs/core_catalog/bindings/audio.lm2#L30855)

  find smallest primitive root of _n

  **Call shape [`liquid_primitive_root`](../../docs/core_catalog/bindings/audio.lm2#L30855):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_primitive_root(input__n)
  ```

  **C implementation:** [modular_arithmetic.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-160)

  Source: [modular_arithmetic.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-159) · [liquid.h:8217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8217) · [LMX adapter: audio.lm2:30849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30849)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d5dfefec3fae9ef3).

  <a id="reading-method-capi_d5dfefec3fae9ef3"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_primitive_root_prime`](../../docs/core_catalog/bindings/audio.lm2#L30861)

  find smallest primitive root of _n, assuming _n is prime

  **Call shape [`liquid_primitive_root_prime`](../../docs/core_catalog/bindings/audio.lm2#L30861):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_primitive_root_prime(input__n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  find smallest primitive root of _n (assuming _n is prime)

  </details>

  **C implementation:** [modular_arithmetic.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-167)

  Source: [modular_arithmetic.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-166) · [liquid.h:8220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8220) · [LMX adapter: audio.lm2:30849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30849)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_24ed94b6a4e1b95c).

  <a id="reading-method-capi_24ed94b6a4e1b95c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_totient`](../../docs/core_catalog/bindings/audio.lm2#L30867)

  Euler's totient function

  **Call shape [`liquid_totient`](../../docs/core_catalog/bindings/audio.lm2#L30867):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_totient(input__n)
  ```

  **C implementation:** [modular_arithmetic.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-225)

  Source: [modular_arithmetic.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-224) · [liquid.h:8223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8223) · [LMX adapter: audio.lm2:30849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30849)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aa8317deb66ea162).

  <a id="reading-method-capi_aa8317deb66ea162"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_unique_factor`](../../docs/core_catalog/bindings/audio.lm2#L25564)

  compute number's unique prime factors

  **Call shape [`liquid_unique_factor`](../../docs/core_catalog/bindings/audio.lm2#L25564):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_unique_factor(input__n input__factors input__num_factors)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  compute number's unique prime factors

  </details>

  **C implementation:** [modular_arithmetic.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-84)

  Source: [modular_arithmetic.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-80) · [liquid.h:8200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8200) · [LMX adapter: audio.lm2:25547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25547)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_df25ac6d1b21dc00).

  <a id="reading-method-capi_df25ac6d1b21dc00"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
