# Numeric and special functions

Numeric and special functions — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

Numeric methods evaluate special functions, polynomials and supporting quantities for signal processing. Arguments are explicit; coefficients and valid domains belong to each particular function.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4873) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio\dsp\liquid_lnbesselif`](../../docs/core_catalog/bindings/audio.lm2#L8923)

  log Modified Bessel function of the first kind

  **Call shape [`liquid_lnbesselif`](../../docs/core_catalog/bindings/audio.lm2#L8923):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lnbesselif(input__nu input__z)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  log(I_v(z)) : log Modified Bessel function of the first kind

  </details>

  **C implementation:** [math.bessel.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=en#line-42)

  Source: [math.bessel.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=en#line-40) · [liquid.h:7827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7827) · [LMX adapter: audio.lm2:8902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8902)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7366c55eda5af87c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7828 (liquid_dsp: liquid_lnbesselif)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7828) · [LMX adapter: audio.lm2:8902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8902)

- [`audio\dsp\liquid_besseljf`](../../docs/core_catalog/bindings/audio.lm2#L8916)

  Bessel function of the first kind

  **Call shape [`liquid_besseljf`](../../docs/core_catalog/bindings/audio.lm2#L8916):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_besseljf(input__nu input__z)
  ```

  **C implementation:** [math.bessel.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=en#line-124)

  Source: [math.bessel.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=en#line-122) · [liquid.h:7836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7836) · [LMX adapter: audio.lm2:8902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8902)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a92a735acc89eea7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7837 (liquid_dsp: liquid_besseljf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7837) · [LMX adapter: audio.lm2:8902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8902)

- [`audio\dsp\liquid_besselj0f`](../../docs/core_catalog/bindings/audio.lm2#L9239)

  Bessel function of the first kind (order zero)

  **Call shape [`liquid_besselj0f`](../../docs/core_catalog/bindings/audio.lm2#L9239):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_besselj0f(input__z)
  ```

  **C implementation:** [math.bessel.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=en#line-170)

  Source: [math.bessel.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=en#line-168) · [liquid.h:7839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7839) · [LMX adapter: audio.lm2:9221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9221)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_da908e6db2bc586e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7840 (liquid_dsp: liquid_besselj0f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7840) · [LMX adapter: audio.lm2:9221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9221)

- [`audio\dsp\liquid_besselif`](../../docs/core_catalog/bindings/audio.lm2#L8909)

  Modified Bessel function of the first kind

  **Call shape [`liquid_besselif`](../../docs/core_catalog/bindings/audio.lm2#L8909):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_besselif(input__nu input__z)
  ```

  **C implementation:** [math.bessel.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=en#line-94)

  Source: [math.bessel.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=en#line-93) · [liquid.h:7830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7830) · [LMX adapter: audio.lm2:8902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8902)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1e9fbb5bda1c8fc6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7831 (liquid_dsp: liquid_besselif)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7831) · [LMX adapter: audio.lm2:8902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8902)

- [`audio\dsp\liquid_besseli0f`](../../docs/core_catalog/bindings/audio.lm2#L9233)

  Modified Bessel function of the first kind (order zero)

  **Call shape [`liquid_besseli0f`](../../docs/core_catalog/bindings/audio.lm2#L9233):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_besseli0f(input__z)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  I_0(z) : Modified bessel function of the first kind (order zero)

  </details>

  **C implementation:** [math.bessel.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=en#line-117)

  Source: [math.bessel.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=en#line-116) · [liquid.h:7833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7833) · [LMX adapter: audio.lm2:9221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9221)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_94f3d58dbc1a8d14).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7834 (liquid_dsp: liquid_besseli0f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7834) · [LMX adapter: audio.lm2:9221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9221)

- [`audio\dsp\liquid_MarcumQ1f`](../../docs/core_catalog/bindings/audio.lm2#L8781)

  Marcum Q-function (M=1)

  **Call shape [`liquid_MarcumQ1f`](../../docs/core_catalog/bindings/audio.lm2#L8781):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_MarcumQ1f(input__alpha input__beta)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Marcum Q-function (M=1)
  TODO : check this computation
  [Helstrom:1960], [Proakis:2001]

  </details>

  **C implementation:** [math.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=en#line-87)

  Source: [math.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=en#line-83) · [liquid.h:7851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7851) · [LMX adapter: audio.lm2:8774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8774)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cb809efabb8a2181).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7852 (liquid_dsp: liquid_MarcumQ1f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7852) · [LMX adapter: audio.lm2:8774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8774)

- [`audio\dsp\liquid_MarcumQf`](../../docs/core_catalog/bindings/audio.lm2#L17119)

  Marcum Q-function

  **Call shape [`liquid_MarcumQf`](../../docs/core_catalog/bindings/audio.lm2#L17119):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_MarcumQf(input__M input__alpha input__beta)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Marcum Q-function
  TODO : check this computation
  [Helstrom:1960], [Proakis:2001], [Helstrom:1992]

  </details>

  **C implementation:** [math.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=en#line-55)

  Source: [math.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=en#line-51) · [liquid.h:7846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7846) · [LMX adapter: audio.lm2:17110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17110)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1f3e410cce269081).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7847 (liquid_dsp: liquid_MarcumQf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7847) · [LMX adapter: audio.lm2:17110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17110)

- [`audio\dsp\liquid_Qf`](../../docs/core_catalog/bindings/audio.lm2#L9227)

  Q function

  **Call shape [`liquid_Qf`](../../docs/core_catalog/bindings/audio.lm2#L9227):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_Qf(input__z)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  infty
  Q(z) = 1/sqrt(2 pi) int { exp(-u^2/2) du }
  z

  Q(z) = (1/2)*(1 - erf(z/sqrt(2)))

  </details>

  **C implementation:** [math.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=en#line-46)

  Source: [math.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=en#line-41) · [liquid.h:7843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7843) · [LMX adapter: audio.lm2:9221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9221)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6032ae63b353e2cf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7844 (liquid_dsp: liquid_Qf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7844) · [LMX adapter: audio.lm2:9221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9221)

- [`audio\dsp\liquid_gammaf`](../../docs/core_catalog/bindings/audio.lm2#L9245)

  Gamma(z)

  **Call shape [`liquid_gammaf`](../../docs/core_catalog/bindings/audio.lm2#L9245):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_gammaf(input__z)
  ```

  **C implementation:** [math.gamma.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=en#line-74)

  Source: [liquid.h:7807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7807) · [LMX adapter: audio.lm2:9221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9221) · [liquid.h:7808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7808) · [LMX adapter: audio.lm2:9221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9221)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_658da9d4e126f5d0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7808 (liquid_dsp: liquid_gammaf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7808) · [LMX adapter: audio.lm2:9221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9221)

- [`audio\dsp\liquid_invgauss`](../../docs/core_catalog/bindings/audio.lm2#L19776)

  n-dimensional inverse Gauss utility function (minimum at _v = {0,0,0...}

  **Call shape [`liquid_invgauss`](../../docs/core_catalog/bindings/audio.lm2#L19776):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_invgauss(input__userdata input__v input__n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  n-dimensional inverse Gauss utility function (minimum at _v = {1,1,1...}

  </details>

  **C implementation:** [utilities.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=en#line-55)

  Source: [utilities.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=en#line-51) · [liquid.h:10146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10146) · [LMX adapter: audio.lm2:19766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19766)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bda28eaafb09468e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10150 (liquid_dsp: liquid_invgauss)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10150) · [LMX adapter: audio.lm2:19766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19766)

- [`audio\dsp\liquid_lngammaf`](../../docs/core_catalog/bindings/audio.lm2#L9251)

  MODULE : math

  **Call shape [`liquid_lngammaf`](../../docs/core_catalog/bindings/audio.lm2#L9251):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lngammaf(input__z)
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

  Source: [math.gamma.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=en#line-23) · [liquid.h:7800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7800) · [LMX adapter: audio.lm2:9221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9221)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_126a499af3c84399).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7805 (liquid_dsp: liquid_lngammaf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7805) · [LMX adapter: audio.lm2:9221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9221)

- [`audio\dsp\liquid_lnlowergammaf`](../../docs/core_catalog/bindings/audio.lm2#L9263)

  lower incomplete gamma function

  **Call shape [`liquid_lnlowergammaf`](../../docs/core_catalog/bindings/audio.lm2#L9263):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lnlowergammaf(input__z input__alpha)
  ```

  **C implementation:** [math.gamma.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=en#line-96)

  Source: [math.gamma.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=en#line-93) · [liquid.h:7810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7810) · [LMX adapter: audio.lm2:9255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9255)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5398e66ac671db7b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7811 (liquid_dsp: liquid_lnlowergammaf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7811) · [LMX adapter: audio.lm2:9255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9255)

- [`audio\dsp\liquid_lnuppergammaf`](../../docs/core_catalog/bindings/audio.lm2#L9271)

  upper incomplete gamma function

  **Call shape [`liquid_lnuppergammaf`](../../docs/core_catalog/bindings/audio.lm2#L9271):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lnuppergammaf(input__z input__alpha)
  ```

  **C implementation:** [math.gamma.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=en#line-136)

  Source: [math.gamma.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=en#line-135) · [liquid.h:7813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7813) · [LMX adapter: audio.lm2:9255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9255)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3f30b7f30f24d4e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7814 (liquid_dsp: liquid_lnuppergammaf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7814) · [LMX adapter: audio.lm2:9255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9255)

- [`audio\dsp\liquid_log`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_028aff9a92fc9a9b)

  append a log message to the logger

  **Call form `liquid_log`:** variadic arguments require a finite typed specialization

  **C implementation — source variants:** [logging.c:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-621) · [logging.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-767)

  Source: [liquid.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-498) · [LMX description: acoustic_liquid_dsp.lmx:1692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1692) · [liquid.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-504) · [LMX description: acoustic_liquid_dsp.lmx:1692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1692)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_028aff9a92fc9a9b).

  **Further reading:** [DevDocs: log (related C operation)](https://devdocs.io/c/numeric/math/log) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:504 (liquid_dsp: liquid_log)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-504) · [LMX description: acoustic_liquid_dsp.lmx:1692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1692)

- [`audio\dsp\liquid_logger_add_callback`](../../docs/core_catalog/bindings/audio.lm2#L18080)

  add callback with context

  **Call shape [`liquid_logger_add_callback`](../../docs/core_catalog/bindings/audio.lm2#L18080):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_add_callback(input__q input__callback input__context input__level)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  add callback with context

  </details>

  **C implementation — source variants:** [logging.c:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-461) · [logging.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-732)

  Source: [logging.c:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-731) · [liquid.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-431) · [LMX adapter: audio.lm2:18068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18068)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cd0c12c009d1cd5f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:436 (liquid_dsp: liquid_logger_add_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-436) · [LMX adapter: audio.lm2:18068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18068)

- [`audio\dsp\liquid_logger_add_file`](../../docs/core_catalog/bindings/audio.lm2#L18108)

  add file pointer for which to append logs; use :api:`liquid_logger_close_file` to cease appending to the file

  **Call shape [`liquid_logger_add_file`](../../docs/core_catalog/bindings/audio.lm2#L18108):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_add_file(input__q input__fid input__level)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  add file pointer for which to append logs; when file is closed, the callback

  </details>

  **C implementation — source variants:** [logging.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-488) · [logging.c:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-739)

  Source: [logging.c:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-738) · [liquid.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-441) · [LMX adapter: audio.lm2:18098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18098)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_38d0f7fd4dd6071a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:446 (liquid_dsp: liquid_logger_add_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-446) · [LMX adapter: audio.lm2:18098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18098)

- [`audio\dsp\liquid_logger_add_filename`](../../docs/core_catalog/bindings/audio.lm2#L18001)

  open file for appending logs, returning pointer to file handle (or NULL upon error); use :api:`liquid_logger_close_file` to cease appending to the file _fid : file handle _return : FILE pointer if file was successfully opened for writing, otherwise NULL

  **Call shape [`liquid_logger_add_filename`](../../docs/core_catalog/bindings/audio.lm2#L18001):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_add_filename(input__q input__filename input__level)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  open file for appending logs, returning pointer to file handle (or NULL upon
  error); when file is closed, the callback will cease appending to the file

  </details>

  **C implementation — source variants:** [logging.c:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-496) · [logging.c:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-746)

  Source: [logging.c:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-744) · [liquid.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-450) · [LMX adapter: audio.lm2:17989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17989)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fba2cd031025364d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:456 (liquid_dsp: liquid_logger_add_filename)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-456) · [LMX adapter: audio.lm2:17989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17989)

- [`audio\dsp\liquid_logger_close_file`](../../docs/core_catalog/bindings/audio.lm2#L18093)

  close file and remove from callback list

  **Call shape [`liquid_logger_close_file`](../../docs/core_catalog/bindings/audio.lm2#L18093):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_close_file(input__q input__fid)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  close file and remove from callback list

  </details>

  **C implementation — source variants:** [logging.c:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-512) · [logging.c:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-755)

  Source: [logging.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-511) · [liquid.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-460) · [LMX adapter: audio.lm2:18085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18085)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fdc47baacf678fe3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:463 (liquid_dsp: liquid_logger_close_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-463) · [LMX adapter: audio.lm2:18085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18085)

- [`audio\dsp\liquid_logger_create`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_32a3f9c0da9f80a6)

  create logger object with default parameters

  **Call form `liquid_logger_create`:** C99 f() does not establish the argument contract

  **C implementation — source variants:** [logging.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-286) · [logging.c:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-699)

  Source: [liquid.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-394) · [LMX description: acoustic_liquid_dsp.lmx:1704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1704) · [liquid.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-395) · [LMX description: acoustic_liquid_dsp.lmx:1704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1704)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_32a3f9c0da9f80a6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:395 (liquid_dsp: liquid_logger_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-395) · [LMX description: acoustic_liquid_dsp.lmx:1704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1704)

- [`audio\dsp\liquid_logger_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10930)

  destroy logger object, freeing all internal memory

  **Call shape [`liquid_logger_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10930):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_destroy(input__q)
  ```

  **C implementation — source variants:** [logging.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-293) · [logging.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-706)

  Source: [logging.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-705) · [liquid.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-397) · [LMX adapter: audio.lm2:10924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10924)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5f229153547284a0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:398 (liquid_dsp: liquid_logger_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-398) · [LMX adapter: audio.lm2:10924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10924)

- [`audio\dsp\liquid_logger_get_config`](../../docs/core_catalog/bindings/audio.lm2#L10952)

  get output configuration

  **Call shape [`liquid_logger_get_config`](../../docs/core_catalog/bindings/audio.lm2#L10952):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_config(input_q)
  ```

  **C implementation:** [logging.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-365)

  Source: [logging.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-364) · [liquid.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-415) · [LMX adapter: audio.lm2:10946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10946)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_125a2bb08e851ddc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:416 (liquid_dsp: liquid_logger_get_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-416) · [LMX adapter: audio.lm2:10946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10946)

- [`audio\dsp\liquid_logger_get_level`](../../docs/core_catalog/bindings/audio.lm2#L10958)

  get logging level for main display

  **Call shape [`liquid_logger_get_level`](../../docs/core_catalog/bindings/audio.lm2#L10958):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_level(input_q)
  ```

  **C implementation:** [logging.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-349)

  Source: [liquid.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-409) · [LMX adapter: audio.lm2:10946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10946) · [liquid.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-410) · [LMX adapter: audio.lm2:10946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10946)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9f7a2691415b5a88).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:410 (liquid_dsp: liquid_logger_get_level)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-410) · [LMX adapter: audio.lm2:10946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10946)

- [`audio\dsp\liquid_logger_get_num_callbacks`](../../docs/core_catalog/bindings/audio.lm2#L10968)

  get the number of callbacks currently used _return : the number of callbacks currently used

  **Call shape [`liquid_logger_get_num_callbacks`](../../docs/core_catalog/bindings/audio.lm2#L10968):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_callbacks(input_q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  get the number of callbacks currently used

  </details>

  **C implementation — source variants:** [logging.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-571) · [logging.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-760)

  Source: [logging.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-759) · [liquid.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-466) · [LMX adapter: audio.lm2:10962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10962)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_847ba0c6da7ad4fc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:468 (liquid_dsp: liquid_logger_get_num_callbacks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-468) · [LMX adapter: audio.lm2:10962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10962)

- [`audio\dsp\liquid_logger_get_num_debug`](../../docs/core_catalog/bindings/audio.lm2#L10974)

  get the number of "debug" log events _return : the number of "debug" events logged

  **Call shape [`liquid_logger_get_num_debug`](../../docs/core_catalog/bindings/audio.lm2#L10974):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_debug(input_q)
  ```

  **C implementation:** [logging.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-596)

  Source: [liquid.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-478) · [LMX adapter: audio.lm2:10962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10962) · [liquid.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-480) · [LMX adapter: audio.lm2:10962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10962)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ecedc556b816912a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:480 (liquid_dsp: liquid_logger_get_num_debug)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-480) · [LMX adapter: audio.lm2:10962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10962)

- [`audio\dsp\liquid_logger_get_num_error`](../../docs/core_catalog/bindings/audio.lm2#L10980)

  get the number of "error" log events _return : the number of "error" events logged

  **Call shape [`liquid_logger_get_num_error`](../../docs/core_catalog/bindings/audio.lm2#L10980):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_error(input_q)
  ```

  **C implementation:** [logging.c:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-611)

  Source: [liquid.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-490) · [LMX adapter: audio.lm2:10962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10962) · [liquid.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-492) · [LMX adapter: audio.lm2:10962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10962)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b0defe42f87a078).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:492 (liquid_dsp: liquid_logger_get_num_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-492) · [LMX adapter: audio.lm2:10962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10962)

- [`audio\dsp\liquid_logger_get_num_events`](../../docs/core_catalog/bindings/audio.lm2#L10986)

  get the total number of log events _return : the total number of log events

  **Call shape [`liquid_logger_get_num_events`](../../docs/core_catalog/bindings/audio.lm2#L10986):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_events(input_q)
  ```

  **C implementation:** [logging.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-583)

  Source: [liquid.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-470) · [LMX adapter: audio.lm2:10962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10962) · [liquid.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-472) · [LMX adapter: audio.lm2:10962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10962)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6974ef998c9d0b09).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:472 (liquid_dsp: liquid_logger_get_num_events)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-472) · [LMX adapter: audio.lm2:10962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10962)

- [`audio\dsp\liquid_logger_get_num_fatal`](../../docs/core_catalog/bindings/audio.lm2#L10992)

  get the number of "fatal" log events _return : the number of "fatal" events logged

  **Call shape [`liquid_logger_get_num_fatal`](../../docs/core_catalog/bindings/audio.lm2#L10992):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_fatal(input_q)
  ```

  **C implementation:** [logging.c:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-616)

  Source: [liquid.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-494) · [LMX adapter: audio.lm2:10962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10962) · [liquid.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-496) · [LMX adapter: audio.lm2:10962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10962)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_249661479478034b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:496 (liquid_dsp: liquid_logger_get_num_fatal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-496) · [LMX adapter: audio.lm2:10962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10962)

- [`audio\dsp\liquid_logger_get_num_info`](../../docs/core_catalog/bindings/audio.lm2#L10998)

  get the number of "info" log events _return : the number of "info" events logged

  **Call shape [`liquid_logger_get_num_info`](../../docs/core_catalog/bindings/audio.lm2#L10998):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_info(input_q)
  ```

  **C implementation:** [logging.c:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-601)

  Source: [liquid.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-482) · [LMX adapter: audio.lm2:10962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10962) · [liquid.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-484) · [LMX adapter: audio.lm2:10962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10962)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a829a7ad4a11e996).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:484 (liquid_dsp: liquid_logger_get_num_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-484) · [LMX adapter: audio.lm2:10962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10962)

- [`audio\dsp\liquid_logger_get_num_trace`](../../docs/core_catalog/bindings/audio.lm2#L11004)

  get the number of "trace" log events _return : the number of "trace" events logged

  **Call shape [`liquid_logger_get_num_trace`](../../docs/core_catalog/bindings/audio.lm2#L11004):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_trace(input_q)
  ```

  **C implementation:** [logging.c:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-591)

  Source: [liquid.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-474) · [LMX adapter: audio.lm2:10962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10962) · [liquid.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-476) · [LMX adapter: audio.lm2:10962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10962)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9f38fcd6afdb1aba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:476 (liquid_dsp: liquid_logger_get_num_trace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-476) · [LMX adapter: audio.lm2:10962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10962)

- [`audio\dsp\liquid_logger_get_num_warn`](../../docs/core_catalog/bindings/audio.lm2#L11010)

  get the number of "warning" log events _return : the number of "warning" events logged

  **Call shape [`liquid_logger_get_num_warn`](../../docs/core_catalog/bindings/audio.lm2#L11010):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_warn(input_q)
  ```

  **C implementation:** [logging.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-606)

  Source: [liquid.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-486) · [LMX adapter: audio.lm2:10962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10962) · [liquid.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-488) · [LMX adapter: audio.lm2:10962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10962)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_07a649b84593c87e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:488 (liquid_dsp: liquid_logger_get_num_warn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-488) · [LMX adapter: audio.lm2:10962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10962)

- [`audio\dsp\liquid_logger_print`](../../docs/core_catalog/bindings/audio.lm2#L10936)

  print logger information to stdout

  **Call shape [`liquid_logger_print`](../../docs/core_catalog/bindings/audio.lm2#L10936):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_print(input__q)
  ```

  **C implementation — source variants:** [logging.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-318) · [logging.c:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-714)

  Source: [logging.c:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-713) · [liquid.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-403) · [LMX adapter: audio.lm2:10924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10924)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_98062ca87ea320db).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:404 (liquid_dsp: liquid_logger_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-404) · [LMX adapter: audio.lm2:10924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10924)

- [`audio\dsp\liquid_logger_reset`](../../docs/core_catalog/bindings/audio.lm2#L10942)

  reset internal logger object counters, reset level, clear callbacks

  **Call shape [`liquid_logger_reset`](../../docs/core_catalog/bindings/audio.lm2#L10942):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_reset(input__q)
  ```

  **C implementation — source variants:** [logging.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-299) · [logging.c:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-710)

  Source: [logging.c:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-709) · [liquid.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-400) · [LMX adapter: audio.lm2:10924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10924)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b3a2c271af32cd27).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:401 (liquid_dsp: liquid_logger_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-401) · [LMX adapter: audio.lm2:10924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10924)

- [`audio\dsp\liquid_logger_set_config`](../../docs/core_catalog/bindings/audio.lm2#L18015)

  set output display configuration

  **Call shape [`liquid_logger_set_config`](../../docs/core_catalog/bindings/audio.lm2#L18015):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_set_config(input_q input__config)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  set output configuration

  </details>

  **C implementation — source variants:** [logging.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-356) · [logging.c:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-722)

  Source: [logging.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-355) · [liquid.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-412) · [LMX adapter: audio.lm2:18006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18006)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6c897ab084f60e18).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:413 (liquid_dsp: liquid_logger_set_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-413) · [LMX adapter: audio.lm2:18006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18006)

- [`audio\dsp\liquid_logger_set_config_str`](../../docs/core_catalog/bindings/audio.lm2#L17984)

  Configure the logging object based on string. This sets both the output display as well as the level to allow for easy command-line parsing.

  **Call shape [`liquid_logger_set_config_str`](../../docs/core_catalog/bindings/audio.lm2#L17984):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_set_config_str(input_q input__config)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  configure object based on string formatting

  </details>

  **C implementation:** [logging.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-372)

  Source: [logging.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-371) · [liquid.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-418) · [LMX adapter: audio.lm2:17974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17974)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7f02f4f86cb41ea9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:421 (liquid_dsp: liquid_logger_set_config_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-421) · [LMX adapter: audio.lm2:17974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17974)

- [`audio\dsp\liquid_logger_set_level`](../../docs/core_catalog/bindings/audio.lm2#L18027)

  set log level; any value below this will not be logged

  **Call shape [`liquid_logger_set_level`](../../docs/core_catalog/bindings/audio.lm2#L18027):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_set_level(input_q input__level)
  ```

  **C implementation — source variants:** [logging.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-335) · [logging.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-718)

  Source: [logging.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-717) · [liquid.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-406) · [LMX adapter: audio.lm2:18019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18019)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6743c215415dce50).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:407 (liquid_dsp: liquid_logger_set_level)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-407) · [LMX adapter: audio.lm2:18019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18019)

- [`audio\dsp\liquid_logger_set_lock`](../../docs/core_catalog/bindings/audio.lm2#L18063)

  add lock function with context

  **Call shape [`liquid_logger_set_lock`](../../docs/core_catalog/bindings/audio.lm2#L18063):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_set_lock(input__q input__callback input__context)
  ```

  **C implementation — source variants:** [logging.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-451) · [logging.c:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-726)

  Source: [liquid.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-423) · [LMX adapter: audio.lm2:18053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18053) · [liquid.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-427) · [LMX adapter: audio.lm2:18053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18053)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dfae10e75f76c60d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:427 (liquid_dsp: liquid_logger_set_lock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-427) · [LMX adapter: audio.lm2:18053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18053)

- [`audio\dsp\liquid_lowergammaf`](../../docs/core_catalog/bindings/audio.lm2#L9279)

  lower incomplete gamma function

  **Call shape [`liquid_lowergammaf`](../../docs/core_catalog/bindings/audio.lm2#L9279):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lowergammaf(input__z input__alpha)
  ```

  **C implementation:** [math.gamma.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=en#line-143)

  Source: [math.gamma.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=en#line-142) · [liquid.h:7816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7816) · [LMX adapter: audio.lm2:9255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9255)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c4989803c910f167).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7817 (liquid_dsp: liquid_lowergammaf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7817) · [LMX adapter: audio.lm2:9255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9255)

- [`audio\dsp\liquid_triangular`](../../docs/core_catalog/bindings/audio.lm2#L32666)

  Triangular window

  **Call shape [`liquid_triangular`](../../docs/core_catalog/bindings/audio.lm2#L32666):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_triangular(input__i input__wlen input__n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Triangular window

  </details>

  **C implementation:** [windows.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-326)

  Source: [windows.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-325) · [liquid.h:7943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7943) · [LMX adapter: audio.lm2:32658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32658)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e114ae788987a8b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7947 (liquid_dsp: liquid_triangular)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7947) · [LMX adapter: audio.lm2:32658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32658)

- [`audio\dsp\liquid_uppergammaf`](../../docs/core_catalog/bindings/audio.lm2#L9287)

  upper incomplete gamma function

  **Call shape [`liquid_uppergammaf`](../../docs/core_catalog/bindings/audio.lm2#L9287):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_uppergammaf(input__z input__alpha)
  ```

  **C implementation:** [math.gamma.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=en#line-149)

  Source: [math.gamma.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=en#line-148) · [liquid.h:7819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7819) · [LMX adapter: audio.lm2:9255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9255)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fec19d525eeb5749).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7820 (liquid_dsp: liquid_uppergammaf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7820) · [LMX adapter: audio.lm2:9255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9255)

- [`audio\dsp\sincf`](../../docs/core_catalog/bindings/audio.lm2#L9053)

  sin(pi x) / (pi x)

  **Call shape [`sincf`](../../docs/core_catalog/bindings/audio.lm2#L9053):**

  ```lm2
  audio\dsp\liquid_dsp\sincf(input__x)
  ```

  <a id="worked-capi_460fee59c444a0ba"></a>
  **LMX example · `sincf`**

  Measure how far the result of `sincf` lies from `reference`.

  ```lm2
  float: observed := audio\dsp\liquid_dsp\sincf(_x), difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  <details>
  <summary>Details from the library documentation</summary>

  compute sinc(x) = sin(pi*x) / (pi*x)

  </details>

  **C implementation:** [math.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=en#line-127)

  Source: [math.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=en#line-126) · [liquid.h:7855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7855) · [LMX adapter: audio.lm2:9035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9035)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_460fee59c444a0ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7856 (liquid_dsp: sincf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7856) · [LMX adapter: audio.lm2:9035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9035)

- [`audio\dsp\triangular`](../../docs/core_catalog/bindings/audio.lm2#L32673)

  **Call shape [`triangular`](../../docs/core_catalog/bindings/audio.lm2#L32673):**

  ```lm2
  audio\dsp\liquid_dsp\triangular(input__i input__wlen input__n)
  ```

  **C implementation:** [windows.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-392)

  Source: [liquid.h:7982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7982) · [LMX adapter: audio.lm2:32658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32658) · [windows.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=en#line-392)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_07c890a0dfb9ccd0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7982 (liquid_dsp: triangular)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7982) · [LMX adapter: audio.lm2:32658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32658)

<a id="family-dsp-phase"></a>
### Phase, scale and units

| Arguments | Meaning and use |
| --- | --- |
| `_theta`, `_n` | Array of `_n` phases in radians; `unwrap` modifies it in place to remove 2π jumps. |
| `_v`, `_val`, `_unit`, `_scale` | Value to express with a scale factor; `_unit`/`_scale` receive the selected unit and scale. |

- [`audio\dsp\liquid_convert_units`](../../docs/core_catalog/bindings/audio.lm2#L30371)

  convert a raw value into a metric-scaled magnitude and return the unit prefix, example: 0.01397 -> 13.97 with unit 'm'

  **Call shape [`liquid_convert_units`](../../docs/core_catalog/bindings/audio.lm2#L30371):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_convert_units(input__v)
  ```

  <a id="worked-capi_915e5fd82b4d51c5"></a>
  **LMX example · `liquid_convert_units`**

  Collect the inputs of `liquid_convert_units` in one method description.

  ```lm2
  ReadLiquidConvertUnits:
      @float: _v
      return: char
      run:
          return: audio\dsp\liquid_dsp\liquid_convert_units(_v)
  ```

  Calling `run` yields a `char` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  convert a raw value into a metric-scaled magnitude and return the unit prefix
  example: 0.01397 -> 13.97 with unit 'm'

  </details>

  **C implementation:** [utility.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Futility.c&lang=en#line-60)

  Source: [utility.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Futility.c&lang=en#line-58) · [liquid.h:11001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11001) · [LMX adapter: audio.lm2:30364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30364)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_915e5fd82b4d51c5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:11003 (liquid_dsp: liquid_convert_units)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11003) · [LMX adapter: audio.lm2:30364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30364)

- [`audio\dsp\liquid_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15564)

  get scale for constant, particularly for plotting purposes

  **Call shape [`liquid_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15564):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_get_scale(input__val input__unit input__scale)
  ```

  **C implementation:** [utility.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Futility.c&lang=en#line-40)

  Source: [utility.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Futility.c&lang=en#line-36) · [liquid.h:10993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10993) · [LMX adapter: audio.lm2:15554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15554)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0ea7408261cf456).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10997 (liquid_dsp: liquid_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10997) · [LMX adapter: audio.lm2:15554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15554)

- [`audio\dsp\liquid_unwrap_phase`](../../docs/core_catalog/bindings/audio.lm2#L20800)

  nco utilities

  **Call shape [`liquid_unwrap_phase`](../../docs/core_catalog/bindings/audio.lm2#L20800):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_unwrap_phase(input__theta input__n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  unwrap phase of array (basic)

  unwrap phase of array (basic)

  </details>

  **C implementation:** [nco.utilities.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.utilities.c&lang=en#line-38)

  Source: [nco.utilities.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.utilities.c&lang=en#line-37) · [liquid.h:10022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10022) · [LMX adapter: audio.lm2:20793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20793)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fa32ce0658e16203).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10025 (liquid_dsp: liquid_unwrap_phase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10025) · [LMX adapter: audio.lm2:20793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20793)

- [`audio\dsp\liquid_unwrap_phase2`](../../docs/core_catalog/bindings/audio.lm2#L20807)

  unwrap phase of array (advanced)

  **Call shape [`liquid_unwrap_phase2`](../../docs/core_catalog/bindings/audio.lm2#L20807):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_unwrap_phase2(input__theta input__n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  unwrap phase of array (advanced)
  TODO: verify this method

  </details>

  **C implementation:** [nco.utilities.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.utilities.c&lang=en#line-50)

  Source: [nco.utilities.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.utilities.c&lang=en#line-48) · [liquid.h:10027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10027) · [LMX adapter: audio.lm2:20793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20793)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ff73819188aed6a9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10028 (liquid_dsp: liquid_unwrap_phase2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10028) · [LMX adapter: audio.lm2:20793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20793)

<a id="family-dsp-integer"></a>
### Integer supporting operations

| Arguments | Meaning and use |
| --- | --- |
| `_n`, `_p`, `_q`, `_base`, `_exp`, `_k`, `_x` | Integer arguments for factorization, modular exponentiation, primality or bit operations. |
| `_factors`, `_num_factors` | Array of factors found and destination for their count. |

- [`audio\dsp\liquid_factor`](../../docs/core_catalog/bindings/audio.lm2#L27023)

  compute number's prime factors

  **Call shape [`liquid_factor`](../../docs/core_catalog/bindings/audio.lm2#L27023):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_factor(input__n input__factors input__num_factors)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  compute number's prime factors

  </details>

  **C implementation:** [modular_arithmetic.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-55)

  Source: [modular_arithmetic.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-51) · [liquid.h:8192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8192) · [LMX adapter: audio.lm2:27014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27014)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cddd8eb24e4207c8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8196 (liquid_dsp: liquid_factor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8196) · [LMX adapter: audio.lm2:27014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27014)

- [`audio\dsp\liquid_factorialf`](../../docs/core_catalog/bindings/audio.lm2#L33081)

  n!

  **Call shape [`liquid_factorialf`](../../docs/core_catalog/bindings/audio.lm2#L33081):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_factorialf(input__n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  compute _n!

  </details>

  **C implementation:** [math.gamma.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=en#line-155)

  Source: [math.gamma.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=en#line-154) · [liquid.h:7822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7822) · [LMX adapter: audio.lm2:33075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33075)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f5e4b56cb9479d02).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7823 (liquid_dsp: liquid_factorialf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7823) · [LMX adapter: audio.lm2:33075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33075)

- [`audio\dsp\liquid_gcd`](../../docs/core_catalog/bindings/audio.lm2#L33314)

  compute greatest common divisor between to integers \(p\) and \(q\)

  **Call shape [`liquid_gcd`](../../docs/core_catalog/bindings/audio.lm2#L33314):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_gcd(input__p input__q)
  ```

  **C implementation:** [modular_arithmetic.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-116)

  Source: [modular_arithmetic.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-115) · [liquid.h:8208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8208) · [LMX adapter: audio.lm2:33307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33307)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a0e85fa013befd5a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8209 (liquid_dsp: liquid_gcd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8209) · [LMX adapter: audio.lm2:33307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33307)

- [`audio\dsp\liquid_is_prime`](../../docs/core_catalog/bindings/audio.lm2#L33101)

  is number prime?

  **Call shape [`liquid_is_prime`](../../docs/core_catalog/bindings/audio.lm2#L33101):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_is_prime(input__n)
  ```

  <a id="worked-capi_a5f1c9643ff35e5f"></a>
  **LMX example · `liquid_is_prime`**

  Test 17 for primality.

  ```lm2
  uint: candidate := 17
  int: prime := audio\dsp\liquid_dsp\liquid_is_prime(candidate)
  ```

  Its only positive divisors are 1 and 17.

  <details>
  <summary>Details from the library documentation</summary>

  determine if number is prime (slow, simple method)
  https://en.ikipedia.org/wiki/Primality_test#Pseudocode
  (thanks to K. Rosenberg for the tip)

  </details>

  **C implementation:** [modular_arithmetic.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-34)

  Source: [modular_arithmetic.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-31) · [liquid.h:8189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8189) · [LMX adapter: audio.lm2:33095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33095)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a5f1c9643ff35e5f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8190 (liquid_dsp: liquid_is_prime)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8190) · [LMX adapter: audio.lm2:33095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33095)

- [`audio\dsp\liquid_modpow`](../../docs/core_catalog/bindings/audio.lm2#L32581)

  compute c = base^exp (mod n)

  **Call shape [`liquid_modpow`](../../docs/core_catalog/bindings/audio.lm2#L32581):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_modpow(input__base input__exp input__n)
  ```

  **C implementation:** [modular_arithmetic.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-147)

  Source: [modular_arithmetic.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-146) · [liquid.h:8212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8212) · [LMX adapter: audio.lm2:32573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32573)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d915f05bf47dfe11).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8213 (liquid_dsp: liquid_modpow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8213) · [LMX adapter: audio.lm2:32573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32573)

- [`audio\dsp\liquid_nchoosek`](../../docs/core_catalog/bindings/audio.lm2#L33029)

  (n choose k) = n! / ( k! (n-k)! )

  **Call shape [`liquid_nchoosek`](../../docs/core_catalog/bindings/audio.lm2#L33029):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_nchoosek(input__n input__k)
  ```

  **C implementation:** [math.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=en#line-159)

  Source: [math.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=en#line-158) · [liquid.h:7861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7861) · [LMX adapter: audio.lm2:33022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33022)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3565e3717a48edd3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7862 (liquid_dsp: liquid_nchoosek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7862) · [LMX adapter: audio.lm2:33022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33022)

- [`audio\dsp\liquid_nextpow2`](../../docs/core_catalog/bindings/audio.lm2#L33436)

  next power of 2 : y = ceil(log2(_x))

  **Call shape [`liquid_nextpow2`](../../docs/core_catalog/bindings/audio.lm2#L33436):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_nextpow2(input__x)
  ```

  **C implementation:** [math.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=en#line-142)

  Source: [math.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=en#line-141) · [liquid.h:7858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7858) · [LMX adapter: audio.lm2:33405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33405)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_12e5c14ec04c7a52).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:7859 (liquid_dsp: liquid_nextpow2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-7859) · [LMX adapter: audio.lm2:33405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33405)

- [`audio\dsp\liquid_primitive_root`](../../docs/core_catalog/bindings/audio.lm2#L33006)

  find smallest primitive root of _n

  **Call shape [`liquid_primitive_root`](../../docs/core_catalog/bindings/audio.lm2#L33006):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_primitive_root(input__n)
  ```

  **C implementation:** [modular_arithmetic.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-160)

  Source: [modular_arithmetic.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-159) · [liquid.h:8217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8217) · [LMX adapter: audio.lm2:33000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33000)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d5dfefec3fae9ef3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8218 (liquid_dsp: liquid_primitive_root)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8218) · [LMX adapter: audio.lm2:33000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33000)

- [`audio\dsp\liquid_primitive_root_prime`](../../docs/core_catalog/bindings/audio.lm2#L33012)

  find smallest primitive root of _n, assuming _n is prime

  **Call shape [`liquid_primitive_root_prime`](../../docs/core_catalog/bindings/audio.lm2#L33012):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_primitive_root_prime(input__n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  find smallest primitive root of _n (assuming _n is prime)

  </details>

  **C implementation:** [modular_arithmetic.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-167)

  Source: [modular_arithmetic.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-166) · [liquid.h:8220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8220) · [LMX adapter: audio.lm2:33000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33000)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_24ed94b6a4e1b95c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8221 (liquid_dsp: liquid_primitive_root_prime)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8221) · [LMX adapter: audio.lm2:33000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33000)

- [`audio\dsp\liquid_totient`](../../docs/core_catalog/bindings/audio.lm2#L33018)

  Euler's totient function

  **Call shape [`liquid_totient`](../../docs/core_catalog/bindings/audio.lm2#L33018):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_totient(input__n)
  ```

  **C implementation:** [modular_arithmetic.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-225)

  Source: [modular_arithmetic.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-224) · [liquid.h:8223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8223) · [LMX adapter: audio.lm2:33000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33000)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aa8317deb66ea162).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8224 (liquid_dsp: liquid_totient)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8224) · [LMX adapter: audio.lm2:33000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33000)

- [`audio\dsp\liquid_unique_factor`](../../docs/core_catalog/bindings/audio.lm2#L27031)

  compute number's unique prime factors

  **Call shape [`liquid_unique_factor`](../../docs/core_catalog/bindings/audio.lm2#L27031):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_unique_factor(input__n input__factors input__num_factors)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  compute number's unique prime factors

  </details>

  **C implementation:** [modular_arithmetic.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-84)

  Source: [modular_arithmetic.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=en#line-80) · [liquid.h:8200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8200) · [LMX adapter: audio.lm2:27014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27014)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_df25ac6d1b21dc00).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8204 (liquid_dsp: liquid_unique_factor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8204) · [LMX adapter: audio.lm2:27014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27014)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
