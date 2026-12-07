# Spectral transforms

Spectral transforms — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

FFT converts a block between time and frequency representations. Spectrum analyzers accumulate estimates across successive blocks; spectrogram and waterfall operations also relate the spectrum to time.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L3835) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-transforms"></a>
## Spectral transforms

Transform signals and estimate their spectral characteristics.


<a id="family-dsp-asgram"></a>
### Text spectrum display

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_nfft` | Number of spectral bins and width of the ASCII line. |
| `_x`, `_n` | Input `_x` and output `_y` samples; block forms process `_n` elements. |
| `_ascii`, `_peakval`, `_peakfreq` | Output line and peak values: level in dB and normalized frequency. |
| `_ref`, `_div` | ASCII reference level and scale step in dB. |

- [`audio\dsp\asgramcf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L4155)

  Disable automatic display scaling based on noise floor estimation

  **Call shape [`asgramcf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L4155):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_autoscale_disable(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2377](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2377) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_428ca2c7d43b819d).

- [`audio\dsp\asgramcf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L4161)

  Enable automatic display scaling based on noise floor estimation

  **Call shape [`asgramcf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L4161):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_autoscale_enable(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2374](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2374) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e87d8b230d85c91d).

- [`audio\dsp\asgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L4145)

  Copy object including all internal objects and state

  **Call shape [`asgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L4145):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2365](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2365) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b753a3c055cb6de2).

- [`audio\dsp\asgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L30491)

  Create asgram object with size _nfft

  **Call shape [`asgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L30491):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_create(input__nfft)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2361](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2361) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f08c4af111f090c8).

- [`audio\dsp\asgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4167)

  Destroy asgram object, freeing all internally-allocated memory

  **Call shape [`asgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4167):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2368](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2368) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e80207c2cf98e1d9).

- [`audio\dsp\asgramcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12413)

  Compute spectral periodogram output from current buffer contents and return the ascii character string to display along with the peak value and its frequency location

  **Call shape [`asgramcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12413):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_execute(input__q input__ascii input__peakval input__peakfreq)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2412](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2412) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7fb065d737ce9a81).

- [`audio\dsp\asgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L4173)

  Compute spectral periodogram output from current buffer contents and print standard format to stdout

  **Call shape [`asgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L4173):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2424](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2424) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3eefc1b52e9dd21d).

- [`audio\dsp\asgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L12352)

  Push a single sample into the asgram object, executing internal transform as necessary.

  **Call shape [`asgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L12352):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_push(input__q input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2396](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2396) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5d98526aa7228682).

- [`audio\dsp\asgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L4179)

  Reset the internal state of the asgram object

  **Call shape [`asgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L4179):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2371](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2371) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b7304ebb311c7b6).

- [`audio\dsp\asgramcf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L12365)

  Set the display's 10 characters for output string starting from the weakest and ending with the strongest

  **Call shape [`asgramcf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L12365):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_set_display(input__q input__ascii)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2389](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2389) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c5ea3bd5455f81e3).

- [`audio\dsp\asgramcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12380)

  Set the scale and offset for spectrogram in terms of dB for display purposes

  **Call shape [`asgramcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12380):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_set_scale(input__q input__ref input__div)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2380](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2380) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8fa44d6ad9781d3).

- [`audio\dsp\asgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L12395)

  Write a block of samples to the asgram object, executing internal transforms as necessary.

  **Call shape [`asgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L12395):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_write(input__q input__x input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2403](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2403) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0d6c880f55645ce2).

- [`audio\dsp\asgramf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L4200)

  Disable automatic display scaling based on noise floor estimation

  **Call shape [`asgramf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L4200):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_autoscale_disable(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2377](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2377) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1dbb708d3c61d4ad).

- [`audio\dsp\asgramf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L4206)

  Enable automatic display scaling based on noise floor estimation

  **Call shape [`asgramf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L4206):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_autoscale_enable(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2374](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2374) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aa0ea775c6fbf8b8).

- [`audio\dsp\asgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L4190)

  Copy object including all internal objects and state

  **Call shape [`asgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L4190):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2365](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2365) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e7d30974669dabfa).

- [`audio\dsp\asgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L30501)

  Create asgram object with size _nfft

  **Call shape [`asgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L30501):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_create(input__nfft)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2361](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2361) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_41d6a48860aaa795).

- [`audio\dsp\asgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4212)

  Destroy asgram object, freeing all internally-allocated memory

  **Call shape [`asgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4212):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2368](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2368) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_33693d269813584e).

- [`audio\dsp\asgramf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12472)

  Compute spectral periodogram output from current buffer contents and return the ascii character string to display along with the peak value and its frequency location

  **Call shape [`asgramf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12472):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_execute(input__q input__ascii input__peakval input__peakfreq)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2412](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2412) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_71b362e6ab8bc7bf).

- [`audio\dsp\asgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L4218)

  Compute spectral periodogram output from current buffer contents and print standard format to stdout

  **Call shape [`asgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L4218):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2424](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2424) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_55d8a1a693c52e28).

- [`audio\dsp\asgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L12439)

  Push a single sample into the asgram object, executing internal transform as necessary.

  **Call shape [`asgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L12439):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_push(input__q input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2396](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2396) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ac7ae770b40a648c).

- [`audio\dsp\asgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L4224)

  Reset the internal state of the asgram object

  **Call shape [`asgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L4224):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2371](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2371) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9a0b89ff3962357b).

- [`audio\dsp\asgramf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L12426)

  Set the display's 10 characters for output string starting from the weakest and ending with the strongest

  **Call shape [`asgramf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L12426):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_set_display(input__q input__ascii)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2389](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2389) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_105a320a62faabf4).

- [`audio\dsp\asgramf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12454)

  Set the scale and offset for spectrogram in terms of dB for display purposes

  **Call shape [`asgramf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L12454):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_set_scale(input__q input__ref input__div)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2380](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2380) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7b565ca63f1608c0).

- [`audio\dsp\asgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L12487)

  Write a block of samples to the asgram object, executing internal transforms as necessary.

  **Call shape [`asgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L12487):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_write(input__q input__x input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2403](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2403) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_50bb99f50c28e0e2).

<a id="family-dsp-fft"></a>
### Fourier transforms

| Arguments | Meaning and use |
| --- | --- |
| `_p` | Prepared FFT plan retained between executions. |
| `_n`, `_x`, `_y` | Transform length and input/output arrays of the appropriate type. |
| `_dir`, `_type`, `_flags` | FFT direction or real-transform type, and planning flags. |

- [`audio\dsp\fft_create_plan`](../../docs/core_catalog/bindings/audio.lm2#L28129)

  **Call shape [`fft_create_plan`](../../docs/core_catalog/bindings/audio.lm2#L28129):**

  ```lm2
  audio\dsp\liquid_dsp\fft_create_plan(input__n input__x input__y input__dir input__flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2513b37350325117).

- [`audio\dsp\fft_create_plan_r2r_1d`](../../docs/core_catalog/bindings/audio.lm2#L28323)

  **Call shape [`fft_create_plan_r2r_1d`](../../docs/core_catalog/bindings/audio.lm2#L28323):**

  ```lm2
  audio\dsp\liquid_dsp\fft_create_plan_r2r_1d(input__n input__x input__y input__type input__flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_422888000bf8748f).

- [`audio\dsp\fft_destroy_plan`](../../docs/core_catalog/bindings/audio.lm2#L5799)

  Destroy transform and free all internally-allocated memory

  **Call shape [`fft_destroy_plan`](../../docs/core_catalog/bindings/audio.lm2#L5799):**

  ```lm2
  audio\dsp\liquid_dsp\fft_destroy_plan(input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2112](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2112) · [liquid.h:2155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5bee5b53a0ec3e23).

- [`audio\dsp\fft_execute`](../../docs/core_catalog/bindings/audio.lm2#L5805)

  Run the transform on the assigned input buffer and write the result to the assigned output buffer.

  **Call shape [`fft_execute`](../../docs/core_catalog/bindings/audio.lm2#L5805):**

  ```lm2
  audio\dsp\liquid_dsp\fft_execute(input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2120](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2120) · [liquid.h:2155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7f706b2572b7504a).

- [`audio\dsp\fft_free`](../../docs/core_catalog/bindings/audio.lm2#L29640)

  Free the one-dimensional array allocated by fft_malloc.

  **Call shape [`fft_free`](../../docs/core_catalog/bindings/audio.lm2#L29640):**

  ```lm2
  audio\dsp\liquid_dsp\fft_free(input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2084](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2084) · [liquid.h:2155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d0d630a56837f614).

- [`audio\dsp\fft_malloc`](../../docs/core_catalog/bindings/audio.lm2#L30457)

  Allocate a one-dimensional array similar to the ordinary malloc. The implementation may internally align the allocated memory to support some optimizations. Use the result as the input or output array argument to one of the fft_create* methods. As with the ordinary malloc, the result must be typecast to the proper type. Memory allocated by this function must be deallocated by fft_free and not by the ordinary free.

  **Call shape [`fft_malloc`](../../docs/core_catalog/bindings/audio.lm2#L30457):**

  ```lm2
  audio\dsp\liquid_dsp\fft_malloc(input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2074](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2074) · [liquid.h:2155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5f7374fe37ea5957).

- [`audio\dsp\fft_print_plan`](../../docs/core_catalog/bindings/audio.lm2#L5812)

  Print transform plan and internal strategy to stdout. This includes information on the strategy for computing large transforms with many prime factors or with large prime factors.

  **Call shape [`fft_print_plan`](../../docs/core_catalog/bindings/audio.lm2#L5812):**

  ```lm2
  audio\dsp\liquid_dsp\fft_print_plan(input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2115](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2115) · [liquid.h:2155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0035b709d6aa36fb).

- [`audio\dsp\fft_r2r_1d_run`](../../docs/core_catalog/bindings/audio.lm2#L28341)

  Perform n-point real one-dimensional FFT allocating plan internally _nfft : fft size

  **Call shape [`fft_r2r_1d_run`](../../docs/core_catalog/bindings/audio.lm2#L28341):**

  ```lm2
  audio\dsp\liquid_dsp\fft_r2r_1d_run(input__n input__x input__y input__type input__flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2136](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2136) · [liquid.h:2155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d72c5790164a3ce9).

- [`audio\dsp\fft_run`](../../docs/core_catalog/bindings/audio.lm2#L28147)

  Perform n-point FFT allocating plan internally _nfft : fft size

  **Call shape [`fft_run`](../../docs/core_catalog/bindings/audio.lm2#L28147):**

  ```lm2
  audio\dsp\liquid_dsp\fft_run(input__n input__x input__y input__dir input__flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2124](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2124) · [liquid.h:2155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_50517e5f08d2ce7b).

- [`audio\dsp\fft_shift`](../../docs/core_catalog/bindings/audio.lm2#L24661)

  Perform _n-point FFT shift in O(n) time and O(1) memory

  **Call shape [`fft_shift`](../../docs/core_catalog/bindings/audio.lm2#L24661):**

  ```lm2
  audio\dsp\liquid_dsp\fft_shift(input__x input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2148](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2148) · [liquid.h:2155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_03287751a1c2f0f6).

- [`audio\dsp\liquid_fftwf_cleanup_wrapper`](../../docs/core_catalog/bindings/audio.lm2#L29615)

  If using fftw library (and not overridden with configuration), clean up planner's persistent data. This must be done outside any methods as fftw uses *static memory* in its planner which cannot be cleaned up if any other function or method in the calling process creates or uses an fftw plan.

  **Call shape [`liquid_fftwf_cleanup_wrapper`](../../docs/core_catalog/bindings/audio.lm2#L29615):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_fftwf_cleanup_wrapper()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [fft_utilities.c:33](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fft/src/fft_utilities.c#L33) · [liquid.h:2157](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2157)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7068feb76556d86d).

<a id="family-dsp-fftfilt"></a>
### FFT block filtering

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_h`, `_h_len` | Filter coefficients and their count. |
| `_x`, `_y`, `_n` | Input/output blocks of `_n` samples; `_n` is selected when creating the FFT filter. |
| `_scale` | Output-sample scale: a value for `set_scale`, a result location for `get_scale`. |

- [`audio\dsp\fftfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5670)

  Copy object including all internal objects and state

  **Call shape [`fftfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5670):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3830](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3830) · [liquid.h:3873](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0e693d1b0bd2e33e).

- [`audio\dsp\fftfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25056)

  Create FFT-based FIR filter using external coefficients

  **Call shape [`fftfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25056):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_create(input__h input__h_len input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3822](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3822) · [liquid.h:3873](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1ff90db47df193bc).

- [`audio\dsp\fftfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5680)

  Destroy filter object and free all internal memory

  **Call shape [`fftfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5680):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3833](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3833) · [liquid.h:3873](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_22adffb204c33061).

- [`audio\dsp\fftfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14562)

  Execute the filter on internal buffer and coefficients given a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`fftfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14562):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_execute(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3850](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3850) · [liquid.h:3873](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d748158db96e3c69).

- [`audio\dsp\fftfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L5702)

  Get length of filter object's internal coefficients

  **Call shape [`fftfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L5702):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_get_length(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3860](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3860) · [liquid.h:3873](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e3b5ffac48ce8642).

- [`audio\dsp\fftfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14546)

  Get output scaling for filter

  **Call shape [`fftfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14546):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_get_scale(input__q input__scale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3846](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3846) · [liquid.h:3873](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_02c6d247dd9c2064).

- [`audio\dsp\fftfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5686)

  Print filter object information to stdout

  **Call shape [`fftfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L5686):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3839](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3839) · [liquid.h:3873](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bb0c7d6ffa5bad38).

- [`audio\dsp\fftfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5692)

  Reset filter object's internal buffer

  **Call shape [`fftfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5692):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3836](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3836) · [liquid.h:3873](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f22d6884c775a3f3).

- [`audio\dsp\fftfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14533)

  Set output scaling for filter

  **Call shape [`fftfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14533):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_set_scale(input__q input__scale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3842](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3842) · [liquid.h:3873](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f4edc6f91eeb8cc7).

- [`audio\dsp\fftfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5713)

  Copy object including all internal objects and state

  **Call shape [`fftfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5713):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3830](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3830) · [liquid.h:3868](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_191644aafb0dd948).

- [`audio\dsp\fftfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26793)

  Create FFT-based FIR filter using external coefficients

  **Call shape [`fftfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26793):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_create(input__h input__h_len input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3822](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3822) · [liquid.h:3868](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_38c0ac07bf77ac4c).

- [`audio\dsp\fftfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5723)

  Destroy filter object and free all internal memory

  **Call shape [`fftfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5723):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3833](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3833) · [liquid.h:3868](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5c6f76b87cf4c0f5).

- [`audio\dsp\fftfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14591)

  Execute the filter on internal buffer and coefficients given a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`fftfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14591):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_execute(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3850](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3850) · [liquid.h:3868](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_29e05594493185c1).

- [`audio\dsp\fftfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L5745)

  Get length of filter object's internal coefficients

  **Call shape [`fftfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L5745):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_get_length(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3860](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3860) · [liquid.h:3868](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8cf413be09735cc9).

- [`audio\dsp\fftfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14604)

  Get output scaling for filter

  **Call shape [`fftfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14604):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_get_scale(input__q input__scale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3846](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3846) · [liquid.h:3868](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e480641e0979e526).

- [`audio\dsp\fftfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5729)

  Print filter object information to stdout

  **Call shape [`fftfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5729):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3839](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3839) · [liquid.h:3868](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e05f5eaf7360bc8b).

- [`audio\dsp\fftfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5735)

  Reset filter object's internal buffer

  **Call shape [`fftfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5735):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3836](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3836) · [liquid.h:3868](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_52218d85651defdb).

- [`audio\dsp\fftfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14575)

  Set output scaling for filter

  **Call shape [`fftfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14575):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_set_scale(input__q input__scale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3842](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3842) · [liquid.h:3868](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5b20502e0dca4f85).

- [`audio\dsp\fftfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5756)

  Copy object including all internal objects and state

  **Call shape [`fftfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5756):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3830](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3830) · [liquid.h:3863](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7f6b286de282662a).

- [`audio\dsp\fftfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26807)

  Create FFT-based FIR filter using external coefficients

  **Call shape [`fftfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26807):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_create(input__h input__h_len input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3822](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3822) · [liquid.h:3863](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b1a715e55c4b3205).

- [`audio\dsp\fftfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5766)

  Destroy filter object and free all internal memory

  **Call shape [`fftfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5766):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3833](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3833) · [liquid.h:3863](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9ff0d2e679deab40).

- [`audio\dsp\fftfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14646)

  Execute the filter on internal buffer and coefficients given a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`fftfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14646):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_execute(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3850](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3850) · [liquid.h:3863](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d7c095d63f01d121).

- [`audio\dsp\fftfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L5788)

  Get length of filter object's internal coefficients

  **Call shape [`fftfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L5788):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_get_length(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3860](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3860) · [liquid.h:3863](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_46dfce3a324c4bdc).

- [`audio\dsp\fftfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14630)

  Get output scaling for filter

  **Call shape [`fftfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14630):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_get_scale(input__q input__scale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3846](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3846) · [liquid.h:3863](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d78d57271357559d).

- [`audio\dsp\fftfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5772)

  Print filter object information to stdout

  **Call shape [`fftfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5772):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3839](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3839) · [liquid.h:3863](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_87d0d504389c96c5).

- [`audio\dsp\fftfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5778)

  Reset filter object's internal buffer

  **Call shape [`fftfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5778):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3836](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3836) · [liquid.h:3863](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cc2ca9a46b1c7709).

- [`audio\dsp\fftfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14617)

  Set output scaling for filter

  **Call shape [`fftfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14617):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_set_scale(input__q input__scale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3842](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3842) · [liquid.h:3863](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c19a843cd2173d8f).

<a id="family-dsp-spgram"></a>
### Spectrum estimation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_nfft`, `_window_len`, `_delay`, `_wtype` | FFT size, window length, sample hop between spectra and window type. |
| `_x`, `_n` | Input samples and block sample count. |
| `_psd` | Array of `_nfft` spectral-density values; `get_psd` returns dB and `get_psd_mag` linear values. |
| `_alpha` | Spectral-estimate accumulation/smoothing coefficient. |
| `_freq`, `_rate` | Center frequency and sample rate used to label the scale. |
| `_filename` | Spectrogram-output settings: filename, formatting commands, image size and number of retained time slices. |

- [`audio\dsp\spgramcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L10359)

  Clears the internal state of the object, but not the internal buffer

  **Call shape [`spgramcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L10359):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_clear(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2215](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2215) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_01d57ca092fc6f0e).

- [`audio\dsp\spgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10311)

  Copy object including all internal objects and state

  **Call shape [`spgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10311):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2209](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2209) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c3db74b34e02afc3).

- [`audio\dsp\spgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L27986)

  Create spgram object, fully defined

  **Call shape [`spgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L27986):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_create(input__nfft input__wtype input__window_len input__delay)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2193](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2193) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dea34966cf4c1cf8).

- [`audio\dsp\spgramcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30512)

  Create default spgram object of a particular transform size using the Kaiser-Bessel window (LIQUID_WINDOW_KAISER), a window length equal to _nfft/2, and a delay of _nfft/4

  **Call shape [`spgramcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30512):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_create_default(input__nfft)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2203](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2203) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ce1b2f962390313e).

- [`audio\dsp\spgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10365)

  Destroy spgram object, freeing all internally-allocated memory

  **Call shape [`spgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10365):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2212](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2212) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8532e3db225085b8).

- [`audio\dsp\spgramcf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L28253)

  Estimate spectrum on input signal (create temporary object for convenience

  **Call shape [`spgramcf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L28253):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_estimate_psd(input__nfft input__x input__n input__psd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2322](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2322) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d980392f7cd8ddf1).

- [`audio\dsp\spgramcf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L21588)

  Export stand-alone gnuplot file for plotting output spectrum, returning 0 on success, anything other than 0 for failure

  **Call shape [`spgramcf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L21588):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_export_gnuplot(input__q input__filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2315](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2315) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_72dc37234e9c51ce).

- [`audio\dsp\spgramcf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L10349)

  Get the filter bandwidth for accumulating independent transform squared magnitude outputs.

  **Call shape [`spgramcf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L10349):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_alpha(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2243](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2243) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_71e4e72d4346e5a4).

- [`audio\dsp\spgramcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L10394)

  Get delay between transforms

  **Call shape [`spgramcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L10394):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_delay(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2267](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2267) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_105a9e4bfe694543).

- [`audio\dsp\spgramcf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L10400)

  Get transform (FFT) size

  **Call shape [`spgramcf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L10400):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_nfft(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2261](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2261) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ac8b3f0fbd33c658).

- [`audio\dsp\spgramcf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L10321)

  Get number of samples processed since reset

  **Call shape [`spgramcf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L10321):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_num_samples(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2273](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2273) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c3ca41acb082e711).

- [`audio\dsp\spgramcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L10327)

  Get number of samples processed since object was created

  **Call shape [`spgramcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L10327):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_num_samples_total(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2276](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2276) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d2bfac8ac4004515).

- [`audio\dsp\spgramcf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L10333)

  Get number of transforms processed since reset

  **Call shape [`spgramcf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L10333):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_num_transforms(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2279](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2279) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_738742fffe75dc10).

- [`audio\dsp\spgramcf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L10339)

  Get number of transforms processed since object was created

  **Call shape [`spgramcf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L10339):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_num_transforms_total(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2282](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2282) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_06d58b8ae5e4f00c).

- [`audio\dsp\spgramcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L21658)

  Compute spectral periodogram output (fft-shifted values in dB) from current buffer contents

  **Call shape [`spgramcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L21658):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_psd(input__q input__psd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2308](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2308) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ebf4d6bb821cb066).

- [`audio\dsp\spgramcf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L21665)

  Compute spectral periodogram output (fft-shifted values, linear) from current buffer contents

  **Call shape [`spgramcf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L21665):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_psd_mag(input__q input__psd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2301](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2301) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_21e764c6d4d6474c).

- [`audio\dsp\spgramcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L10406)

  Get length of input tapering window

  **Call shape [`spgramcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L10406):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_window_len(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2264](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2264) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c61636140911f9d2).

- [`audio\dsp\spgramcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L10371)

  Get window type used for spectral estimation

  **Call shape [`spgramcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L10371):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_wtype(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2270) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5d232447288faaee).

- [`audio\dsp\spgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L10377)

  Print internal state of the object to stdout

  **Call shape [`spgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L10377):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2222](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2222) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8e77db3457087312).

- [`audio\dsp\spgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L21574)

  Push a single sample into the object, executing internal transform as necessary.

  **Call shape [`spgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L21574):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_push(input__q input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2285](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2285) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_70773bad459c7c97).

- [`audio\dsp\spgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10384)

  Reset the object to its original state completely. This effectively executes the clear() method and then resets the internal buffer

  **Call shape [`spgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10384):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2218](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2218) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d3c15f587737a1bb).

- [`audio\dsp\spgramcf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L21604)

  Set the filter bandwidth for accumulating independent transform squared magnitude outputs. This is used to compute a running time-average power spectral density output. The value of _alpha determines how the power spectral estimate is accumulated across transforms and can range from 0 to 1 with a special case of -1 to accumulate infinitely. Setting _alpha to 0 minimizes the bandwidth and the PSD estimate will never update. Setting _alpha to 1 forces the object to always use the most recent spectral estimate. Setting _alpha to -1 is a special case to enable infinite spectral accumulation.

  **Call shape [`spgramcf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L21604):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_set_alpha(input__q input__alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2225](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2225) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c3a778247cd285bf).

- [`audio\dsp\spgramcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L21617)

  Set the center frequency of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spgramcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L21617):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_set_freq(input__q input__freq)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2247](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2247) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c365f3b5274c71ef).

- [`audio\dsp\spgramcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L21630)

  Set the sample rate (frequency) of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spgramcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L21630):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_set_rate(input__q input__rate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2254](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2254) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eefc709c9c0c327a).

- [`audio\dsp\spgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L21645)

  Write a block of samples to the object, executing internal transform as necessary.

  **Call shape [`spgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L21645):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_write(input__q input__x input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2292](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2292) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_66e9ab499b3a4d64).

- [`audio\dsp\spgramf_clear`](../../docs/core_catalog/bindings/audio.lm2#L10465)

  Clears the internal state of the object, but not the internal buffer

  **Call shape [`spgramf_clear`](../../docs/core_catalog/bindings/audio.lm2#L10465):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_clear(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2215](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2215) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_53d1cdeaef07da21).

- [`audio\dsp\spgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10417)

  Copy object including all internal objects and state

  **Call shape [`spgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10417):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2209](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2209) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1b1256c0474952b6).

- [`audio\dsp\spgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L28002)

  Create spgram object, fully defined

  **Call shape [`spgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L28002):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_create(input__nfft input__wtype input__window_len input__delay)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2193](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2193) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6acc08ab12bbddf9).

- [`audio\dsp\spgramf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30523)

  Create default spgram object of a particular transform size using the Kaiser-Bessel window (LIQUID_WINDOW_KAISER), a window length equal to _nfft/2, and a delay of _nfft/4

  **Call shape [`spgramf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30523):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_create_default(input__nfft)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2203](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2203) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a684c954ce9e4092).

- [`audio\dsp\spgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10471)

  Destroy spgram object, freeing all internally-allocated memory

  **Call shape [`spgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10471):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2212](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2212) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cb214a5523814c2b).

- [`audio\dsp\spgramf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L28449)

  Estimate spectrum on input signal (create temporary object for convenience

  **Call shape [`spgramf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L28449):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_estimate_psd(input__nfft input__x input__n input__psd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2322](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2322) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_91f2271cdd6c93ce).

- [`audio\dsp\spgramf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L21679)

  Export stand-alone gnuplot file for plotting output spectrum, returning 0 on success, anything other than 0 for failure

  **Call shape [`spgramf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L21679):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_export_gnuplot(input__q input__filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2315](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2315) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_459277fc7615c63f).

- [`audio\dsp\spgramf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L10455)

  Get the filter bandwidth for accumulating independent transform squared magnitude outputs.

  **Call shape [`spgramf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L10455):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_alpha(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2243](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2243) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9283bb64ec8399eb).

- [`audio\dsp\spgramf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L10500)

  Get delay between transforms

  **Call shape [`spgramf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L10500):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_delay(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2267](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2267) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c6d9e893d51a0dd5).

- [`audio\dsp\spgramf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L10506)

  Get transform (FFT) size

  **Call shape [`spgramf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L10506):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_nfft(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2261](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2261) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5814761dd73f879d).

- [`audio\dsp\spgramf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L10427)

  Get number of samples processed since reset

  **Call shape [`spgramf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L10427):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_num_samples(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2273](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2273) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_294db714bd6a5ab8).

- [`audio\dsp\spgramf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L10433)

  Get number of samples processed since object was created

  **Call shape [`spgramf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L10433):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_num_samples_total(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2276](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2276) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3f8918569d6a5d42).

- [`audio\dsp\spgramf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L10439)

  Get number of transforms processed since reset

  **Call shape [`spgramf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L10439):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_num_transforms(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2279](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2279) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_336cdba750ba0491).

- [`audio\dsp\spgramf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L10445)

  Get number of transforms processed since object was created

  **Call shape [`spgramf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L10445):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_num_transforms_total(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2282](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2282) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bf5488adb2045ef0).

- [`audio\dsp\spgramf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L21746)

  Compute spectral periodogram output (fft-shifted values in dB) from current buffer contents

  **Call shape [`spgramf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L21746):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_psd(input__q input__psd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2308](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2308) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_da20570aab48b5b7).

- [`audio\dsp\spgramf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L21753)

  Compute spectral periodogram output (fft-shifted values, linear) from current buffer contents

  **Call shape [`spgramf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L21753):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_psd_mag(input__q input__psd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2301](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2301) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a255ad34aef6236b).

- [`audio\dsp\spgramf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L10512)

  Get length of input tapering window

  **Call shape [`spgramf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L10512):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_window_len(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2264](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2264) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_38f904b866f1a039).

- [`audio\dsp\spgramf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L10477)

  Get window type used for spectral estimation

  **Call shape [`spgramf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L10477):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_wtype(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2270) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a2cc43138e901210).

- [`audio\dsp\spgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L10483)

  Print internal state of the object to stdout

  **Call shape [`spgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L10483):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2222](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2222) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d811b1361521ba0b).

- [`audio\dsp\spgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L21733)

  Push a single sample into the object, executing internal transform as necessary.

  **Call shape [`spgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L21733):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_push(input__q input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2285](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2285) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_404d8977051f863e).

- [`audio\dsp\spgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10490)

  Reset the object to its original state completely. This effectively executes the clear() method and then resets the internal buffer

  **Call shape [`spgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10490):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2218](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2218) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f38accd45df14b92).

- [`audio\dsp\spgramf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L21695)

  Set the filter bandwidth for accumulating independent transform squared magnitude outputs. This is used to compute a running time-average power spectral density output. The value of _alpha determines how the power spectral estimate is accumulated across transforms and can range from 0 to 1 with a special case of -1 to accumulate infinitely. Setting _alpha to 0 minimizes the bandwidth and the PSD estimate will never update. Setting _alpha to 1 forces the object to always use the most recent spectral estimate. Setting _alpha to -1 is a special case to enable infinite spectral accumulation.

  **Call shape [`spgramf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L21695):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_set_alpha(input__q input__alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2225](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2225) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_72c7d99a481faf59).

- [`audio\dsp\spgramf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L21708)

  Set the center frequency of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spgramf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L21708):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_set_freq(input__q input__freq)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2247](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2247) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ff9e4e38d4ea72a1).

- [`audio\dsp\spgramf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L21721)

  Set the sample rate (frequency) of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spgramf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L21721):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_set_rate(input__q input__rate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2254](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2254) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3b8a2ca2345f2cf1).

- [`audio\dsp\spgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L21768)

  Write a block of samples to the object, executing internal transform as necessary.

  **Call shape [`spgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L21768):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_write(input__q input__x input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2292](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2292) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_00b87f64af54de08).

<a id="family-dsp-spwaterfall"></a>
### Spectrum over time

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_nfft`, `_window_len`, `_delay`, `_wtype` | FFT size, window length, sample hop between spectra and window type. |
| `_x`, `_n` | Input samples and block sample count. |
| `_freq`, `_rate` | Center frequency and sample rate used to label the scale. |
| `_base`, `_commands`, `_width`, `_height`, `_time` | Spectrogram-output settings: filename, formatting commands, image size and number of retained time slices. |

- [`audio\dsp\spwaterfallcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L10553)

  Clears the internal state of the object, but not the internal buffer

  **Call shape [`spwaterfallcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L10553):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_clear(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2480](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2480) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aa695aa70faf842e).

- [`audio\dsp\spwaterfallcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10523)

  Copy object including all internal objects and state

  **Call shape [`spwaterfallcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10523):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2474](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2474) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_db966a30738ee074).

- [`audio\dsp\spwaterfallcf_create`](../../docs/core_catalog/bindings/audio.lm2#L28021)

  Create spwaterfall object, fully defined

  **Call shape [`spwaterfallcf_create`](../../docs/core_catalog/bindings/audio.lm2#L28021):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_create(input__nfft input__wtype input__window_len input__delay input__time)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2456](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2456) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fe1ba1d2fa0d30f1).

- [`audio\dsp\spwaterfallcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30469)

  Create default spwaterfall object (Kaiser-Bessel window)

  **Call shape [`spwaterfallcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30469):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_create_default(input__nfft input__time)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2468](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2468) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0a9451a6cc887e07).

- [`audio\dsp\spwaterfallcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10559)

  Destroy spwaterfall object, freeing all internally-allocated memory

  **Call shape [`spwaterfallcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10559):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2477](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2477) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_df5458cd22320585).

- [`audio\dsp\spwaterfallcf_export`](../../docs/core_catalog/bindings/audio.lm2#L21794)

  Export set of files for plotting

  **Call shape [`spwaterfallcf_export`](../../docs/core_catalog/bindings/audio.lm2#L21794):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_export(input__q input__base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2556](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2556) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8302632e9739349).

- [`audio\dsp\spwaterfallcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L10588)

  Get delay between transforms used in spectral estimation

  **Call shape [`spwaterfallcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L10588):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_get_delay(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2502](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2502) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5bccf116635d7b23).

- [`audio\dsp\spwaterfallcf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L10594)

  Get FFT size (columns in PSD output)

  **Call shape [`spwaterfallcf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L10594):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_get_num_freq(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2493](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2493) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_214b82c6796f8fc6).

- [`audio\dsp\spwaterfallcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L10543)

  Get number of samples processed since object was created

  **Call shape [`spwaterfallcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L10543):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_get_num_samples_total(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2490](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2490) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_45f4c7fb46b5b621).

- [`audio\dsp\spwaterfallcf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L10600)

  Get number of accumulated FFTs (rows in PSD output)

  **Call shape [`spwaterfallcf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L10600):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_get_num_time(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2496](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2496) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2ff4b52f349bbe3f).

- [`audio\dsp\spwaterfallcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L10533)

  Get power spectral density (PSD), size: nfft x time

  **Call shape [`spwaterfallcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L10533):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_get_psd(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2508](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2508) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_25b128b1b174af49).

- [`audio\dsp\spwaterfallcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L10606)

  Get window length used in spectral estimation

  **Call shape [`spwaterfallcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L10606):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_get_window_len(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2499](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2499) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a23fc6ae1c0ed948).

- [`audio\dsp\spwaterfallcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L10565)

  Get window type used in spectral estimation

  **Call shape [`spwaterfallcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L10565):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_get_wtype(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2505](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2505) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bfb3946a6e919f71).

- [`audio\dsp\spwaterfallcf_print`](../../docs/core_catalog/bindings/audio.lm2#L10571)

  Print internal state of the object to stdout

  **Call shape [`spwaterfallcf_print`](../../docs/core_catalog/bindings/audio.lm2#L10571):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2487](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2487) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ab556dbfac7d0e64).

- [`audio\dsp\spwaterfallcf_push`](../../docs/core_catalog/bindings/audio.lm2#L21781)

  Push a single sample into the object, executing internal transform as necessary.

  **Call shape [`spwaterfallcf_push`](../../docs/core_catalog/bindings/audio.lm2#L21781):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_push(input__q input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2540](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2540) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_597a80c52dbf4348).

- [`audio\dsp\spwaterfallcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10578)

  Reset the object to its original state completely. This effectively executes the clear() method and then resets the internal buffer

  **Call shape [`spwaterfallcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10578):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2483](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2483) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a702741dc04d2a8a).

- [`audio\dsp\spwaterfallcf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L21806)

  Set commands for executing directly before 'plot' statement.

  **Call shape [`spwaterfallcf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L21806):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_set_commands(input__q input__commands)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2534](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2534) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d5bd0548b7b31bd3).

- [`audio\dsp\spwaterfallcf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L21863)

  Set the canvas size. This is for display purposes only when generating the output image.

  **Call shape [`spwaterfallcf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L21863):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_set_dims(input__q input__width input__height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2525](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2525) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3184edecb43f0192).

- [`audio\dsp\spwaterfallcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L21820)

  Set the center frequency of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spwaterfallcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L21820):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_set_freq(input__q input__freq)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2511](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2511) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1418d7612d579519).

- [`audio\dsp\spwaterfallcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L21833)

  Set the sample rate (frequency) of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spwaterfallcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L21833):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_set_rate(input__q input__rate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2518](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2518) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c3d035ff1c452fab).

- [`audio\dsp\spwaterfallcf_write`](../../docs/core_catalog/bindings/audio.lm2#L21848)

  Write a block of samples to the object, executing internal transform as necessary.

  **Call shape [`spwaterfallcf_write`](../../docs/core_catalog/bindings/audio.lm2#L21848):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_write(input__q input__x input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2547](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2547) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_90c997c5d9dc5835).

- [`audio\dsp\spwaterfallf_clear`](../../docs/core_catalog/bindings/audio.lm2#L10647)

  Clears the internal state of the object, but not the internal buffer

  **Call shape [`spwaterfallf_clear`](../../docs/core_catalog/bindings/audio.lm2#L10647):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_clear(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2480](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2480) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eaf57cd9984a5bd7).

- [`audio\dsp\spwaterfallf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10617)

  Copy object including all internal objects and state

  **Call shape [`spwaterfallf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10617):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2474](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2474) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_07e32b6cd61376d8).

- [`audio\dsp\spwaterfallf_create`](../../docs/core_catalog/bindings/audio.lm2#L28039)

  Create spwaterfall object, fully defined

  **Call shape [`spwaterfallf_create`](../../docs/core_catalog/bindings/audio.lm2#L28039):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_create(input__nfft input__wtype input__window_len input__delay input__time)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2456](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2456) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_65971249dcc76731).

- [`audio\dsp\spwaterfallf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30481)

  Create default spwaterfall object (Kaiser-Bessel window)

  **Call shape [`spwaterfallf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30481):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_create_default(input__nfft input__time)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2468](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2468) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_354a93103c6175f2).

- [`audio\dsp\spwaterfallf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10653)

  Destroy spwaterfall object, freeing all internally-allocated memory

  **Call shape [`spwaterfallf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10653):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2477](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2477) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c45ca892b61a4c38).

- [`audio\dsp\spwaterfallf_export`](../../docs/core_catalog/bindings/audio.lm2#L21876)

  Export set of files for plotting

  **Call shape [`spwaterfallf_export`](../../docs/core_catalog/bindings/audio.lm2#L21876):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_export(input__q input__base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2556](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2556) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d1826826a9e04553).

- [`audio\dsp\spwaterfallf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L10682)

  Get delay between transforms used in spectral estimation

  **Call shape [`spwaterfallf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L10682):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_get_delay(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2502](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2502) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2ad83922a0057e6d).

- [`audio\dsp\spwaterfallf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L10688)

  Get FFT size (columns in PSD output)

  **Call shape [`spwaterfallf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L10688):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_get_num_freq(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2493](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2493) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b0db5670f139b53f).

- [`audio\dsp\spwaterfallf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L10637)

  Get number of samples processed since object was created

  **Call shape [`spwaterfallf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L10637):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_get_num_samples_total(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2490](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2490) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_09bce4a3982425ab).

- [`audio\dsp\spwaterfallf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L10694)

  Get number of accumulated FFTs (rows in PSD output)

  **Call shape [`spwaterfallf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L10694):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_get_num_time(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2496](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2496) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6da609505bda31e1).

- [`audio\dsp\spwaterfallf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L10627)

  Get power spectral density (PSD), size: nfft x time

  **Call shape [`spwaterfallf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L10627):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_get_psd(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2508](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2508) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2cdf5b58ceaea65d).

- [`audio\dsp\spwaterfallf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L10700)

  Get window length used in spectral estimation

  **Call shape [`spwaterfallf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L10700):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_get_window_len(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2499](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2499) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6ab6cd14982b15cd).

- [`audio\dsp\spwaterfallf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L10659)

  Get window type used in spectral estimation

  **Call shape [`spwaterfallf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L10659):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_get_wtype(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2505](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2505) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f2f5c75a3f6bc867).

- [`audio\dsp\spwaterfallf_print`](../../docs/core_catalog/bindings/audio.lm2#L10665)

  Print internal state of the object to stdout

  **Call shape [`spwaterfallf_print`](../../docs/core_catalog/bindings/audio.lm2#L10665):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2487](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2487) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2067373f1d8bf1ba).

- [`audio\dsp\spwaterfallf_push`](../../docs/core_catalog/bindings/audio.lm2#L21927)

  Push a single sample into the object, executing internal transform as necessary.

  **Call shape [`spwaterfallf_push`](../../docs/core_catalog/bindings/audio.lm2#L21927):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_push(input__q input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2540](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2540) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_94193981ade9ddcf).

- [`audio\dsp\spwaterfallf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10672)

  Reset the object to its original state completely. This effectively executes the clear() method and then resets the internal buffer

  **Call shape [`spwaterfallf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10672):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2483](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2483) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_992f9b298fbb7144).

- [`audio\dsp\spwaterfallf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L21888)

  Set commands for executing directly before 'plot' statement.

  **Call shape [`spwaterfallf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L21888):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_set_commands(input__q input__commands)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2534](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2534) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ac940a2fcb0c658c).

- [`audio\dsp\spwaterfallf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L21957)

  Set the canvas size. This is for display purposes only when generating the output image.

  **Call shape [`spwaterfallf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L21957):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_set_dims(input__q input__width input__height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2525](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2525) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_849244f5dd243a73).

- [`audio\dsp\spwaterfallf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L21902)

  Set the center frequency of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spwaterfallf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L21902):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_set_freq(input__q input__freq)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2511](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2511) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e29a38e6b1fefab0).

- [`audio\dsp\spwaterfallf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L21915)

  Set the sample rate (frequency) of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spwaterfallf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L21915):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_set_rate(input__q input__rate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2518](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2518) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5c632846911db041).

- [`audio\dsp\spwaterfallf_write`](../../docs/core_catalog/bindings/audio.lm2#L21942)

  Write a block of samples to the object, executing internal transform as necessary.

  **Call shape [`spwaterfallf_write`](../../docs/core_catalog/bindings/audio.lm2#L21942):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_write(input__q input__x input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2547](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2547) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_44c9f9f77d924e18).

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
