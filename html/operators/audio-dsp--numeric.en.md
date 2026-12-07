# Numeric and special functions

Numeric and special functions — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

Numeric methods evaluate special functions, polynomials and supporting quantities for signal processing. Arguments are explicit; coefficients and valid domains belong to each particular function.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L3835) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio\dsp\liquid_lnbesselif`](../../docs/core_catalog/bindings/audio.lm2#L11605)

  log Modified Bessel function of the first kind

  **Call shape [`liquid_lnbesselif`](../../docs/core_catalog/bindings/audio.lm2#L11605):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lnbesselif(input__nu input__z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [math.bessel.c:40](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.bessel.c#L40) · [liquid.h:7827](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7827)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7366c55eda5af87c).

- [`audio\dsp\liquid_besseljf`](../../docs/core_catalog/bindings/audio.lm2#L11598)

  Bessel function of the first kind

  **Call shape [`liquid_besseljf`](../../docs/core_catalog/bindings/audio.lm2#L11598):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_besseljf(input__nu input__z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [math.bessel.c:122](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.bessel.c#L122) · [liquid.h:7836](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7836)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a92a735acc89eea7).

- [`audio\dsp\liquid_besselj0f`](../../docs/core_catalog/bindings/audio.lm2#L11945)

  Bessel function of the first kind (order zero)

  **Call shape [`liquid_besselj0f`](../../docs/core_catalog/bindings/audio.lm2#L11945):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_besselj0f(input__z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [math.bessel.c:168](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.bessel.c#L168) · [liquid.h:7839](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7839)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_da908e6db2bc586e).

- [`audio\dsp\liquid_besselif`](../../docs/core_catalog/bindings/audio.lm2#L11591)

  Modified Bessel function of the first kind

  **Call shape [`liquid_besselif`](../../docs/core_catalog/bindings/audio.lm2#L11591):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_besselif(input__nu input__z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [math.bessel.c:93](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.bessel.c#L93) · [liquid.h:7830](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7830)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1e9fbb5bda1c8fc6).

- [`audio\dsp\liquid_besseli0f`](../../docs/core_catalog/bindings/audio.lm2#L11939)

  Modified Bessel function of the first kind (order zero)

  **Call shape [`liquid_besseli0f`](../../docs/core_catalog/bindings/audio.lm2#L11939):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_besseli0f(input__z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [math.bessel.c:116](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.bessel.c#L116) · [liquid.h:7833](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7833)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_94f3d58dbc1a8d14).

- [`audio\dsp\liquid_MarcumQ1f`](../../docs/core_catalog/bindings/audio.lm2#L11458)

  Marcum Q-function (M=1)

  **Call shape [`liquid_MarcumQ1f`](../../docs/core_catalog/bindings/audio.lm2#L11458):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_MarcumQ1f(input__alpha input__beta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [math.c:83](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.c#L83) · [liquid.h:7851](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7851)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cb809efabb8a2181).

- [`audio\dsp\liquid_MarcumQf`](../../docs/core_catalog/bindings/audio.lm2#L22882)

  Marcum Q-function

  **Call shape [`liquid_MarcumQf`](../../docs/core_catalog/bindings/audio.lm2#L22882):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_MarcumQf(input__M input__alpha input__beta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [math.c:51](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.c#L51) · [liquid.h:7846](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7846)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1f3e410cce269081).

- [`audio\dsp\liquid_Qf`](../../docs/core_catalog/bindings/audio.lm2#L11933)

  Q function

  **Call shape [`liquid_Qf`](../../docs/core_catalog/bindings/audio.lm2#L11933):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_Qf(input__z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [math.c:41](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.c#L41) · [liquid.h:7843](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7843)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6032ae63b353e2cf).

- [`audio\dsp\liquid_gammaf`](../../docs/core_catalog/bindings/audio.lm2#L11951)

  Gamma(z)

  **Call shape [`liquid_gammaf`](../../docs/core_catalog/bindings/audio.lm2#L11951):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_gammaf(input__z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:7807](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7807) · [liquid.h:7808](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7808)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_658da9d4e126f5d0).

- [`audio\dsp\liquid_invgauss`](../../docs/core_catalog/bindings/audio.lm2#L23550)

  n-dimensional inverse Gauss utility function (minimum at _v = {0,0,0...}

  **Call shape [`liquid_invgauss`](../../docs/core_catalog/bindings/audio.lm2#L23550):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_invgauss(input__userdata input__v input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utilities.c:51](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/optim/src/utilities.c#L51) · [liquid.h:10146](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10146)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bda28eaafb09468e).

- [`audio\dsp\liquid_lngammaf`](../../docs/core_catalog/bindings/audio.lm2#L11957)

  MODULE : math

  **Call shape [`liquid_lngammaf`](../../docs/core_catalog/bindings/audio.lm2#L11957):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lngammaf(input__z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [math.gamma.c:23](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.gamma.c#L23) · [liquid.h:7800](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7800)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_126a499af3c84399).

- [`audio\dsp\liquid_lnlowergammaf`](../../docs/core_catalog/bindings/audio.lm2#L11969)

  lower incomplete gamma function

  **Call shape [`liquid_lnlowergammaf`](../../docs/core_catalog/bindings/audio.lm2#L11969):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lnlowergammaf(input__z input__alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [math.gamma.c:93](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.gamma.c#L93) · [liquid.h:7810](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7810)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5398e66ac671db7b).

- [`audio\dsp\liquid_lnuppergammaf`](../../docs/core_catalog/bindings/audio.lm2#L11976)

  upper incomplete gamma function

  **Call shape [`liquid_lnuppergammaf`](../../docs/core_catalog/bindings/audio.lm2#L11976):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lnuppergammaf(input__z input__alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [math.gamma.c:135](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.gamma.c#L135) · [liquid.h:7813](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7813)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3f30b7f30f24d4e).

- [`audio\dsp\liquid_log`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_028aff9a92fc9a9b)

  append a log message to the logger

  **Call form `liquid_log`:** variadic arguments require a finite typed specialization

  Source: [liquid.h:498](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L498) · [liquid.h:504](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L504)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_028aff9a92fc9a9b).

- [`audio\dsp\liquid_logger_add_callback`](../../docs/core_catalog/bindings/audio.lm2#L18162)

  add callback with context

  **Call shape [`liquid_logger_add_callback`](../../docs/core_catalog/bindings/audio.lm2#L18162):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_add_callback(input__q input__callback input__context input__level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [logging.c:731](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/logging.c#L731) · [liquid.h:431](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L431)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cd0c12c009d1cd5f).

- [`audio\dsp\liquid_logger_add_file`](../../docs/core_catalog/bindings/audio.lm2#L18267)

  add file pointer for which to append logs; use :api:`liquid_logger_close_file` to cease appending to the file

  **Call shape [`liquid_logger_add_file`](../../docs/core_catalog/bindings/audio.lm2#L18267):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_add_file(input__q input__fid input__level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [logging.c:738](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/logging.c#L738) · [liquid.h:441](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L441)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_38d0f7fd4dd6071a).

- [`audio\dsp\liquid_logger_add_filename`](../../docs/core_catalog/bindings/audio.lm2#L18193)

  open file for appending logs, returning pointer to file handle (or NULL upon error); use :api:`liquid_logger_close_file` to cease appending to the file _fid : file handle _return : FILE pointer if file was successfully opened for writing, otherwise NULL

  **Call shape [`liquid_logger_add_filename`](../../docs/core_catalog/bindings/audio.lm2#L18193):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_add_filename(input__q input__filename input__level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [logging.c:744](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/logging.c#L744) · [liquid.h:450](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L450)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fba2cd031025364d).

- [`audio\dsp\liquid_logger_close_file`](../../docs/core_catalog/bindings/audio.lm2#L18252)

  close file and remove from callback list

  **Call shape [`liquid_logger_close_file`](../../docs/core_catalog/bindings/audio.lm2#L18252):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_close_file(input__q input__fid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [logging.c:511](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/logging.c#L511) · [liquid.h:460](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L460)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fdc47baacf678fe3).

- [`audio\dsp\liquid_logger_create`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_32a3f9c0da9f80a6)

  create logger object with default parameters

  **Call form `liquid_logger_create`:** C99 f() does not establish the argument contract

  Source: [liquid.h:394](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L394) · [liquid.h:395](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L395)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_32a3f9c0da9f80a6).

- [`audio\dsp\liquid_logger_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7770)

  destroy logger object, freeing all internal memory

  **Call shape [`liquid_logger_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7770):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [logging.c:705](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/logging.c#L705) · [liquid.h:397](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L397)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5f229153547284a0).

- [`audio\dsp\liquid_logger_get_config`](../../docs/core_catalog/bindings/audio.lm2#L7792)

  get output configuration

  **Call shape [`liquid_logger_get_config`](../../docs/core_catalog/bindings/audio.lm2#L7792):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_config(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [logging.c:364](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/logging.c#L364) · [liquid.h:415](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L415)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_125a2bb08e851ddc).

- [`audio\dsp\liquid_logger_get_level`](../../docs/core_catalog/bindings/audio.lm2#L7798)

  get logging level for main display

  **Call shape [`liquid_logger_get_level`](../../docs/core_catalog/bindings/audio.lm2#L7798):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_level(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:409](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L409) · [liquid.h:410](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L410)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9f7a2691415b5a88).

- [`audio\dsp\liquid_logger_get_num_callbacks`](../../docs/core_catalog/bindings/audio.lm2#L7808)

  get the number of callbacks currently used _return : the number of callbacks currently used

  **Call shape [`liquid_logger_get_num_callbacks`](../../docs/core_catalog/bindings/audio.lm2#L7808):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_callbacks(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [logging.c:759](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/logging.c#L759) · [liquid.h:466](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L466)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_847ba0c6da7ad4fc).

- [`audio\dsp\liquid_logger_get_num_debug`](../../docs/core_catalog/bindings/audio.lm2#L7814)

  get the number of "debug" log events _return : the number of "debug" events logged

  **Call shape [`liquid_logger_get_num_debug`](../../docs/core_catalog/bindings/audio.lm2#L7814):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_debug(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:478](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L478) · [liquid.h:480](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L480)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ecedc556b816912a).

- [`audio\dsp\liquid_logger_get_num_error`](../../docs/core_catalog/bindings/audio.lm2#L7820)

  get the number of "error" log events _return : the number of "error" events logged

  **Call shape [`liquid_logger_get_num_error`](../../docs/core_catalog/bindings/audio.lm2#L7820):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_error(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:490](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L490) · [liquid.h:492](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L492)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b0defe42f87a078).

- [`audio\dsp\liquid_logger_get_num_events`](../../docs/core_catalog/bindings/audio.lm2#L7826)

  get the total number of log events _return : the total number of log events

  **Call shape [`liquid_logger_get_num_events`](../../docs/core_catalog/bindings/audio.lm2#L7826):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_events(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:470](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L470) · [liquid.h:472](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L472)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6974ef998c9d0b09).

- [`audio\dsp\liquid_logger_get_num_fatal`](../../docs/core_catalog/bindings/audio.lm2#L7832)

  get the number of "fatal" log events _return : the number of "fatal" events logged

  **Call shape [`liquid_logger_get_num_fatal`](../../docs/core_catalog/bindings/audio.lm2#L7832):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_fatal(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:494](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L494) · [liquid.h:496](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L496)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_249661479478034b).

- [`audio\dsp\liquid_logger_get_num_info`](../../docs/core_catalog/bindings/audio.lm2#L7838)

  get the number of "info" log events _return : the number of "info" events logged

  **Call shape [`liquid_logger_get_num_info`](../../docs/core_catalog/bindings/audio.lm2#L7838):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_info(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:482](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L482) · [liquid.h:484](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L484)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a829a7ad4a11e996).

- [`audio\dsp\liquid_logger_get_num_trace`](../../docs/core_catalog/bindings/audio.lm2#L7844)

  get the number of "trace" log events _return : the number of "trace" events logged

  **Call shape [`liquid_logger_get_num_trace`](../../docs/core_catalog/bindings/audio.lm2#L7844):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_trace(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:474](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L474) · [liquid.h:476](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L476)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9f38fcd6afdb1aba).

- [`audio\dsp\liquid_logger_get_num_warn`](../../docs/core_catalog/bindings/audio.lm2#L7850)

  get the number of "warning" log events _return : the number of "warning" events logged

  **Call shape [`liquid_logger_get_num_warn`](../../docs/core_catalog/bindings/audio.lm2#L7850):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_warn(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:486](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L486) · [liquid.h:488](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L488)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_07a649b84593c87e).

- [`audio\dsp\liquid_logger_print`](../../docs/core_catalog/bindings/audio.lm2#L7776)

  print logger information to stdout

  **Call shape [`liquid_logger_print`](../../docs/core_catalog/bindings/audio.lm2#L7776):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [logging.c:713](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/logging.c#L713) · [liquid.h:403](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L403)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_98062ca87ea320db).

- [`audio\dsp\liquid_logger_reset`](../../docs/core_catalog/bindings/audio.lm2#L7782)

  reset internal logger object counters, reset level, clear callbacks

  **Call shape [`liquid_logger_reset`](../../docs/core_catalog/bindings/audio.lm2#L7782):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [logging.c:709](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/logging.c#L709) · [liquid.h:400](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L400)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b3a2c271af32cd27).

- [`audio\dsp\liquid_logger_set_config`](../../docs/core_catalog/bindings/audio.lm2#L18206)

  set output display configuration

  **Call shape [`liquid_logger_set_config`](../../docs/core_catalog/bindings/audio.lm2#L18206):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_set_config(input_q input__config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [logging.c:355](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/logging.c#L355) · [liquid.h:412](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L412)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6c897ab084f60e18).

- [`audio\dsp\liquid_logger_set_config_str`](../../docs/core_catalog/bindings/audio.lm2#L18176)

  Configure the logging object based on string. This sets both the output display as well as the level to allow for easy command-line parsing.

  **Call shape [`liquid_logger_set_config_str`](../../docs/core_catalog/bindings/audio.lm2#L18176):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_set_config_str(input_q input__config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [logging.c:371](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/logging.c#L371) · [liquid.h:418](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L418)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7f02f4f86cb41ea9).

- [`audio\dsp\liquid_logger_set_level`](../../docs/core_catalog/bindings/audio.lm2#L18218)

  set log level; any value below this will not be logged

  **Call shape [`liquid_logger_set_level`](../../docs/core_catalog/bindings/audio.lm2#L18218):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_set_level(input_q input__level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [logging.c:717](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/logging.c#L717) · [liquid.h:406](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L406)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6743c215415dce50).

- [`audio\dsp\liquid_logger_set_lock`](../../docs/core_catalog/bindings/audio.lm2#L18145)

  add lock function with context

  **Call shape [`liquid_logger_set_lock`](../../docs/core_catalog/bindings/audio.lm2#L18145):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_set_lock(input__q input__callback input__context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:423](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L423) · [liquid.h:427](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L427)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dfae10e75f76c60d).

- [`audio\dsp\liquid_lowergammaf`](../../docs/core_catalog/bindings/audio.lm2#L11983)

  lower incomplete gamma function

  **Call shape [`liquid_lowergammaf`](../../docs/core_catalog/bindings/audio.lm2#L11983):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lowergammaf(input__z input__alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [math.gamma.c:142](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.gamma.c#L142) · [liquid.h:7816](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7816)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c4989803c910f167).

- [`audio\dsp\liquid_triangular`](../../docs/core_catalog/bindings/audio.lm2#L29961)

  Triangular window

  **Call shape [`liquid_triangular`](../../docs/core_catalog/bindings/audio.lm2#L29961):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_triangular(input__i input__wlen input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [windows.c:325](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/windows.c#L325) · [liquid.h:7943](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7943)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e114ae788987a8b2).

- [`audio\dsp\liquid_uppergammaf`](../../docs/core_catalog/bindings/audio.lm2#L11990)

  upper incomplete gamma function

  **Call shape [`liquid_uppergammaf`](../../docs/core_catalog/bindings/audio.lm2#L11990):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_uppergammaf(input__z input__alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [math.gamma.c:148](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.gamma.c#L148) · [liquid.h:7819](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7819)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fec19d525eeb5749).

- [`audio\dsp\sincf`](../../docs/core_catalog/bindings/audio.lm2#L11744)

  sin(pi x) / (pi x)

  **Call shape [`sincf`](../../docs/core_catalog/bindings/audio.lm2#L11744):**

  ```lm2
  audio\dsp\liquid_dsp\sincf(input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [math.c:126](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.c#L126) · [liquid.h:7855](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7855)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_460fee59c444a0ba).

- [`audio\dsp\triangular`](../../docs/core_catalog/bindings/audio.lm2#L29968)

  **Call shape [`triangular`](../../docs/core_catalog/bindings/audio.lm2#L29968):**

  ```lm2
  audio\dsp\liquid_dsp\triangular(input__i input__wlen input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:7982](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7982) · [windows.c:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liquid_dsp/src/math/src/windows.c#L392)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_07c890a0dfb9ccd0).

<a id="family-dsp-phase"></a>
### Phase, scale and units

| Arguments | Meaning and use |
| --- | --- |
| `_theta`, `_n` | Array of `_n` phases in radians; `unwrap` modifies it in place to remove 2π jumps. |
| `_v`, `_val`, `_unit`, `_scale` | Value to express with a scale factor; `_unit`/`_scale` receive the selected unit and scale. |

- [`audio\dsp\liquid_convert_units`](../../docs/core_catalog/bindings/audio.lm2#L29771)

  convert a raw value into a metric-scaled magnitude and return the unit prefix, example: 0.01397 -> 13.97 with unit 'm'

  **Call shape [`liquid_convert_units`](../../docs/core_catalog/bindings/audio.lm2#L29771):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_convert_units(input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utility.c:58](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/utility.c#L58) · [liquid.h:11001](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11001)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_915e5fd82b4d51c5).

- [`audio\dsp\liquid_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22775)

  get scale for constant, particularly for plotting purposes

  **Call shape [`liquid_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L22775):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_get_scale(input__val input__unit input__scale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [utility.c:36](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/utility.c#L36) · [liquid.h:10993](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10993)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0ea7408261cf456).

- [`audio\dsp\liquid_unwrap_phase`](../../docs/core_catalog/bindings/audio.lm2#L26330)

  nco utilities

  **Call shape [`liquid_unwrap_phase`](../../docs/core_catalog/bindings/audio.lm2#L26330):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_unwrap_phase(input__theta input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [nco.utilities.c:37](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/nco/src/nco.utilities.c#L37) · [liquid.h:10022](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10022)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fa32ce0658e16203).

- [`audio\dsp\liquid_unwrap_phase2`](../../docs/core_catalog/bindings/audio.lm2#L26337)

  unwrap phase of array (advanced)

  **Call shape [`liquid_unwrap_phase2`](../../docs/core_catalog/bindings/audio.lm2#L26337):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_unwrap_phase2(input__theta input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [nco.utilities.c:48](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/nco/src/nco.utilities.c#L48) · [liquid.h:10027](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10027)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ff73819188aed6a9).

<a id="family-dsp-integer"></a>
### Integer supporting operations

| Arguments | Meaning and use |
| --- | --- |
| `_n`, `_p`, `_q`, `_base`, `_exp`, `_k`, `_x` | Integer arguments for factorization, modular exponentiation, primality or bit operations. |
| `_factors`, `_num_factors` | Array of factors found and destination for their count. |

- [`audio\dsp\liquid_factor`](../../docs/core_catalog/bindings/audio.lm2#L27345)

  compute number's prime factors

  **Call shape [`liquid_factor`](../../docs/core_catalog/bindings/audio.lm2#L27345):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_factor(input__n input__factors input__num_factors)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [modular_arithmetic.c:51](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/modular_arithmetic.c#L51) · [liquid.h:8192](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8192)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cddd8eb24e4207c8).

- [`audio\dsp\liquid_factorialf`](../../docs/core_catalog/bindings/audio.lm2#L30435)

  n!

  **Call shape [`liquid_factorialf`](../../docs/core_catalog/bindings/audio.lm2#L30435):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_factorialf(input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [math.gamma.c:154](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.gamma.c#L154) · [liquid.h:7822](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7822)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f5e4b56cb9479d02).

- [`audio\dsp\liquid_gcd`](../../docs/core_catalog/bindings/audio.lm2#L30637)

  compute greatest common divisor between to integers \(p\) and \(q\)

  **Call shape [`liquid_gcd`](../../docs/core_catalog/bindings/audio.lm2#L30637):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_gcd(input__p input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [modular_arithmetic.c:115](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/modular_arithmetic.c#L115) · [liquid.h:8208](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8208)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a0e85fa013befd5a).

- [`audio\dsp\liquid_is_prime`](../../docs/core_catalog/bindings/audio.lm2#L30445)

  is number prime?

  **Call shape [`liquid_is_prime`](../../docs/core_catalog/bindings/audio.lm2#L30445):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_is_prime(input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [modular_arithmetic.c:31](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/modular_arithmetic.c#L31) · [liquid.h:8189](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8189)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a5f1c9643ff35e5f).

- [`audio\dsp\liquid_modpow`](../../docs/core_catalog/bindings/audio.lm2#L29871)

  compute c = base^exp (mod n)

  **Call shape [`liquid_modpow`](../../docs/core_catalog/bindings/audio.lm2#L29871):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_modpow(input__base input__exp input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [modular_arithmetic.c:146](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/modular_arithmetic.c#L146) · [liquid.h:8212](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8212)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d915f05bf47dfe11).

- [`audio\dsp\liquid_nchoosek`](../../docs/core_catalog/bindings/audio.lm2#L30353)

  (n choose k) = n! / ( k! (n-k)! )

  **Call shape [`liquid_nchoosek`](../../docs/core_catalog/bindings/audio.lm2#L30353):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_nchoosek(input__n input__k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [math.c:158](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.c#L158) · [liquid.h:7861](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7861)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3565e3717a48edd3).

- [`audio\dsp\liquid_nextpow2`](../../docs/core_catalog/bindings/audio.lm2#L30761)

  next power of 2 : y = ceil(log2(_x))

  **Call shape [`liquid_nextpow2`](../../docs/core_catalog/bindings/audio.lm2#L30761):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_nextpow2(input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [math.c:141](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/math.c#L141) · [liquid.h:7858](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L7858)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_12e5c14ec04c7a52).

- [`audio\dsp\liquid_primitive_root`](../../docs/core_catalog/bindings/audio.lm2#L30316)

  find smallest primitive root of _n

  **Call shape [`liquid_primitive_root`](../../docs/core_catalog/bindings/audio.lm2#L30316):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_primitive_root(input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [modular_arithmetic.c:159](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/modular_arithmetic.c#L159) · [liquid.h:8217](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8217)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d5dfefec3fae9ef3).

- [`audio\dsp\liquid_primitive_root_prime`](../../docs/core_catalog/bindings/audio.lm2#L30322)

  find smallest primitive root of _n, assuming _n is prime

  **Call shape [`liquid_primitive_root_prime`](../../docs/core_catalog/bindings/audio.lm2#L30322):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_primitive_root_prime(input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [modular_arithmetic.c:166](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/modular_arithmetic.c#L166) · [liquid.h:8220](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8220)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_24ed94b6a4e1b95c).

- [`audio\dsp\liquid_totient`](../../docs/core_catalog/bindings/audio.lm2#L30328)

  Euler's totient function

  **Call shape [`liquid_totient`](../../docs/core_catalog/bindings/audio.lm2#L30328):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_totient(input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [modular_arithmetic.c:224](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/modular_arithmetic.c#L224) · [liquid.h:8223](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8223)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aa8317deb66ea162).

- [`audio\dsp\liquid_unique_factor`](../../docs/core_catalog/bindings/audio.lm2#L27353)

  compute number's unique prime factors

  **Call shape [`liquid_unique_factor`](../../docs/core_catalog/bindings/audio.lm2#L27353):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_unique_factor(input__n input__factors input__num_factors)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [modular_arithmetic.c:80](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/math/src/modular_arithmetic.c#L80) · [liquid.h:8200](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8200)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_df25ac6d1b21dc00).

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
