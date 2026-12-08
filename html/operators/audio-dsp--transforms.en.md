# Spectral transforms

Spectral transforms — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

FFT converts a block between time and frequency representations. Spectrum analyzers accumulate estimates across successive blocks; spectrogram and waterfall operations also relate the spectrum to time.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4616) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio\dsp\asgramcf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L5012)

  Disable automatic display scaling based on noise floor estimation

  **Call shape [`asgramcf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L5012):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_autoscale_disable(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asgram.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-137)

  Source: [liquid.h:2377](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2377) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_428ca2c7d43b819d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: asgramcf_autoscale_disable](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

- [`audio\dsp\asgramcf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L5018)

  Enable automatic display scaling based on noise floor estimation

  **Call shape [`asgramcf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L5018):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_autoscale_enable(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asgram.proto.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-130)

  Source: [liquid.h:2374](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2374) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e87d8b230d85c91d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: asgramcf_autoscale_enable](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

- [`audio\dsp\asgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5002)

  Copy object including all internal objects and state

  **Call shape [`asgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5002):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asgram.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-85)

  Source: [liquid.h:2365](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2365) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b753a3c055cb6de2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: asgramcf_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

- [`audio\dsp\asgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L33154)

  Create asgram object with size _nfft

  **Call shape [`asgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L33154):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_create(input__nfft)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asgram.proto.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-54)

  Source: [liquid.h:2361](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2361) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f08c4af111f090c8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: asgramcf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

- [`audio\dsp\asgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5024)

  Destroy asgram object, freeing all internally-allocated memory

  **Call shape [`asgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5024):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asgram.proto.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-109)

  Source: [liquid.h:2368](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2368) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e80207c2cf98e1d9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: asgramcf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

- [`audio\dsp\asgramcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11078)

  Compute spectral periodogram output from current buffer contents and return the ascii character string to display along with the peak value and its frequency location

  **Call shape [`asgramcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11078):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_execute(input__q input__ascii input__peakval input__peakfreq)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asgram.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-209)

  Source: [liquid.h:2412](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2412) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7fb065d737ce9a81).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: asgramcf_execute](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

- [`audio\dsp\asgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5030)

  Compute spectral periodogram output from current buffer contents and print standard format to stdout

  **Call shape [`asgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5030):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asgram.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-279)

  Source: [liquid.h:2424](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2424) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3eefc1b52e9dd21d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: asgramcf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

- [`audio\dsp\asgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L11060)

  Push a single sample into the asgram object, executing internal transform as necessary.

  **Call shape [`asgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L11060):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_push(input__q input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asgram.proto.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-185)

  Source: [liquid.h:2396](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2396) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5d98526aa7228682).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: asgramcf_push](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

- [`audio\dsp\asgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5036)

  Reset the internal state of the asgram object

  **Call shape [`asgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5036):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asgram.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-124)

  Source: [liquid.h:2371](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2371) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b7304ebb311c7b6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: asgramcf_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

- [`audio\dsp\asgramcf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L11032)

  Set the display's 10 characters for output string starting from the weakest and ending with the strongest

  **Call shape [`asgramcf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L11032):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_set_display(input__q input__ascii)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asgram.proto.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-166)

  Source: [liquid.h:2389](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2389) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c5ea3bd5455f81e3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: asgramcf_set_display](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

- [`audio\dsp\asgramcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L11047)

  Set the scale and offset for spectrogram in terms of dB for display purposes

  **Call shape [`asgramcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L11047):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_set_scale(input__q input__ref input__div)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asgram.proto.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-147)

  Source: [liquid.h:2380](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2380) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8fa44d6ad9781d3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: asgramcf_set_scale](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

- [`audio\dsp\asgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L11093)

  Write a block of samples to the asgram object, executing internal transforms as necessary.

  **Call shape [`asgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L11093):**

  ```lm2
  audio\dsp\liquid_dsp\asgramcf_write(input__q input__x input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asgram.proto.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-196)

  Source: [liquid.h:2403](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2403) · [liquid.h:2428](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0d6c880f55645ce2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: asgramcf_write](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2428)

- [`audio\dsp\asgramf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L5067)

  Disable automatic display scaling based on noise floor estimation

  **Call shape [`asgramf_autoscale_disable`](../../docs/core_catalog/bindings/audio.lm2#L5067):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_autoscale_disable(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asgram.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-137)

  Source: [liquid.h:2377](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2377) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1dbb708d3c61d4ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: asgramf_autoscale_disable](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

- [`audio\dsp\asgramf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L5073)

  Enable automatic display scaling based on noise floor estimation

  **Call shape [`asgramf_autoscale_enable`](../../docs/core_catalog/bindings/audio.lm2#L5073):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_autoscale_enable(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asgram.proto.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-130)

  Source: [liquid.h:2374](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2374) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aa0ea775c6fbf8b8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: asgramf_autoscale_enable](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

- [`audio\dsp\asgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5057)

  Copy object including all internal objects and state

  **Call shape [`asgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5057):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asgram.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-85)

  Source: [liquid.h:2365](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2365) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e7d30974669dabfa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: asgramf_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

- [`audio\dsp\asgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L33164)

  Create asgram object with size _nfft

  **Call shape [`asgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L33164):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_create(input__nfft)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asgram.proto.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-54)

  Source: [liquid.h:2361](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2361) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_41d6a48860aaa795).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: asgramf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

- [`audio\dsp\asgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5079)

  Destroy asgram object, freeing all internally-allocated memory

  **Call shape [`asgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5079):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asgram.proto.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-109)

  Source: [liquid.h:2368](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2368) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_33693d269813584e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: asgramf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

- [`audio\dsp\asgramf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11152)

  Compute spectral periodogram output from current buffer contents and return the ascii character string to display along with the peak value and its frequency location

  **Call shape [`asgramf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11152):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_execute(input__q input__ascii input__peakval input__peakfreq)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asgram.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-209)

  Source: [liquid.h:2412](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2412) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_71b362e6ab8bc7bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: asgramf_execute](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

- [`audio\dsp\asgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L5085)

  Compute spectral periodogram output from current buffer contents and print standard format to stdout

  **Call shape [`asgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L5085):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asgram.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-279)

  Source: [liquid.h:2424](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2424) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_55d8a1a693c52e28).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: asgramf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

- [`audio\dsp\asgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L11119)

  Push a single sample into the asgram object, executing internal transform as necessary.

  **Call shape [`asgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L11119):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_push(input__q input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asgram.proto.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-185)

  Source: [liquid.h:2396](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2396) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ac7ae770b40a648c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: asgramf_push](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

- [`audio\dsp\asgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5091)

  Reset the internal state of the asgram object

  **Call shape [`asgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5091):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asgram.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-124)

  Source: [liquid.h:2371](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2371) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9a0b89ff3962357b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: asgramf_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

- [`audio\dsp\asgramf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L11106)

  Set the display's 10 characters for output string starting from the weakest and ending with the strongest

  **Call shape [`asgramf_set_display`](../../docs/core_catalog/bindings/audio.lm2#L11106):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_set_display(input__q input__ascii)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asgram.proto.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-166)

  Source: [liquid.h:2389](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2389) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_105a320a62faabf4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: asgramf_set_display](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

- [`audio\dsp\asgramf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L11134)

  Set the scale and offset for spectrogram in terms of dB for display purposes

  **Call shape [`asgramf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L11134):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_set_scale(input__q input__ref input__div)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asgram.proto.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-147)

  Source: [liquid.h:2380](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2380) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7b565ca63f1608c0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: asgramf_set_scale](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

- [`audio\dsp\asgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L11167)

  Write a block of samples to the asgram object, executing internal transforms as necessary.

  **Call shape [`asgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L11167):**

  ```lm2
  audio\dsp\liquid_dsp\asgramf_write(input__q input__x input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asgram.proto.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fasgram.proto.c&lang=en#line-196)

  Source: [liquid.h:2403](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2403) · [liquid.h:2433](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_50bb99f50c28e0e2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: asgramf_write](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2433)

<a id="family-dsp-fft"></a>
### Fourier transforms

| Arguments | Meaning and use |
| --- | --- |
| `_p` | Prepared FFT plan retained between executions. |
| `_n`, `_x`, `_y` | Transform length and input/output arrays of the appropriate type. |
| `_dir`, `_type`, `_flags` | FFT direction or real-transform type, and planning flags. |

- [`audio\dsp\fft_create_plan`](../../docs/core_catalog/bindings/audio.lm2#L26816)

  **Call shape [`fft_create_plan`](../../docs/core_catalog/bindings/audio.lm2#L26816):**

  ```lm2
  audio\dsp\liquid_dsp\fft_create_plan(input__n input__x input__y input__dir input__flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fft_common.proto.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=en#line-123)

  Source: [liquid.h:2155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2513b37350325117).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fft_create_plan](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

- [`audio\dsp\fft_create_plan_r2r_1d`](../../docs/core_catalog/bindings/audio.lm2#L26547)

  **Call shape [`fft_create_plan_r2r_1d`](../../docs/core_catalog/bindings/audio.lm2#L26547):**

  ```lm2
  audio\dsp\liquid_dsp\fft_create_plan_r2r_1d(input__n input__x input__y input__type input__flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fft_r2r_1d.proto.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_r2r_1d.proto.c&lang=en#line-38)

  Source: [liquid.h:2155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_422888000bf8748f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fft_create_plan_r2r_1d](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

- [`audio\dsp\fft_destroy_plan`](../../docs/core_catalog/bindings/audio.lm2#L7184)

  Destroy transform and free all internally-allocated memory

  **Call shape [`fft_destroy_plan`](../../docs/core_catalog/bindings/audio.lm2#L7184):**

  ```lm2
  audio\dsp\liquid_dsp\fft_destroy_plan(input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fft_common.proto.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=en#line-162)

  Source: [liquid.h:2112](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2112) · [liquid.h:2155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5bee5b53a0ec3e23).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fft_destroy_plan](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

- [`audio\dsp\fft_execute`](../../docs/core_catalog/bindings/audio.lm2#L7190)

  Run the transform on the assigned input buffer and write the result to the assigned output buffer.

  **Call shape [`fft_execute`](../../docs/core_catalog/bindings/audio.lm2#L7190):**

  ```lm2
  audio\dsp\liquid_dsp\fft_execute(input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fft_common.proto.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=en#line-291)

  Source: [liquid.h:2120](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2120) · [liquid.h:2155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7f706b2572b7504a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fft_execute](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

- [`audio\dsp\fft_free`](../../docs/core_catalog/bindings/audio.lm2#L30295)

  Free the one-dimensional array allocated by fft_malloc.

  **Call shape [`fft_free`](../../docs/core_catalog/bindings/audio.lm2#L30295):**

  ```lm2
  audio\dsp\liquid_dsp\fft_free(input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fft_common.proto.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=en#line-112)

  Source: [liquid.h:2084](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2084) · [liquid.h:2155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d0d630a56837f614).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fft_free](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

- [`audio\dsp\fft_malloc`](../../docs/core_catalog/bindings/audio.lm2#L33098)

  Allocate a one-dimensional array similar to the ordinary malloc. The implementation may internally align the allocated memory to support some optimizations. Use the result as the input or output array argument to one of the fft_create* methods. As with the ordinary malloc, the result must be typecast to the proper type. Memory allocated by this function must be deallocated by fft_free and not by the ordinary free.

  **Call shape [`fft_malloc`](../../docs/core_catalog/bindings/audio.lm2#L33098):**

  ```lm2
  audio\dsp\liquid_dsp\fft_malloc(input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fft_common.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=en#line-105)

  Source: [liquid.h:2074](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2074) · [liquid.h:2155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5f7374fe37ea5957).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fft_malloc](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

- [`audio\dsp\fft_print_plan`](../../docs/core_catalog/bindings/audio.lm2#L7197)

  Print transform plan and internal strategy to stdout. This includes information on the strategy for computing large transforms with many prime factors or with large prime factors.

  **Call shape [`fft_print_plan`](../../docs/core_catalog/bindings/audio.lm2#L7197):**

  ```lm2
  audio\dsp\liquid_dsp\fft_print_plan(input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fft_common.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=en#line-203)

  Source: [liquid.h:2115](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2115) · [liquid.h:2155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0035b709d6aa36fb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fft_print_plan](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

- [`audio\dsp\fft_r2r_1d_run`](../../docs/core_catalog/bindings/audio.lm2#L26565)

  Perform n-point real one-dimensional FFT allocating plan internally _nfft : fft size

  **Call shape [`fft_r2r_1d_run`](../../docs/core_catalog/bindings/audio.lm2#L26565):**

  ```lm2
  audio\dsp\liquid_dsp\fft_r2r_1d_run(input__n input__x input__y input__type input__flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fft_common.proto.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=en#line-326)

  Source: [liquid.h:2136](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2136) · [liquid.h:2155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d72c5790164a3ce9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fft_r2r_1d_run](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

- [`audio\dsp\fft_run`](../../docs/core_catalog/bindings/audio.lm2#L26834)

  Perform n-point FFT allocating plan internally _nfft : fft size

  **Call shape [`fft_run`](../../docs/core_catalog/bindings/audio.lm2#L26834):**

  ```lm2
  audio\dsp\liquid_dsp\fft_run(input__n input__x input__y input__dir input__flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fft_common.proto.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=en#line-303)

  Source: [liquid.h:2124](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2124) · [liquid.h:2155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_50517e5f08d2ce7b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fft_run](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

- [`audio\dsp\fft_shift`](../../docs/core_catalog/bindings/audio.lm2#L22402)

  Perform _n-point FFT shift in O(n) time and O(1) memory

  **Call shape [`fft_shift`](../../docs/core_catalog/bindings/audio.lm2#L22402):**

  ```lm2
  audio\dsp\liquid_dsp\fft_shift(input__x input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fft_common.proto.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_common.proto.c&lang=en#line-344)

  Source: [liquid.h:2148](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2148) · [liquid.h:2155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_03287751a1c2f0f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fft_shift](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2155)

- [`audio\dsp\liquid_fftwf_cleanup_wrapper`](../../docs/core_catalog/bindings/audio.lm2#L29152)

  If using fftw library (and not overridden with configuration), clean up planner's persistent data. This must be done outside any methods as fftw uses *static memory* in its planner which cannot be cleaned up if any other function or method in the calling process creates or uses an fftw plan.

  **Call shape [`liquid_fftwf_cleanup_wrapper`](../../docs/core_catalog/bindings/audio.lm2#L29152):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_fftwf_cleanup_wrapper()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [fft_utilities.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Ffft_utilities.c&lang=en#line-34)

  Source: [fft_utilities.c:33](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/fft/src/fft_utilities.c#L33) · [liquid.h:2157](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2157)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7068feb76556d86d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_fftwf_cleanup_wrapper](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2162)

<a id="family-dsp-fftfilt"></a>
### FFT block filtering

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_h`, `_h_len` | Filter coefficients and their count. |
| `_x`, `_y`, `_n` | Input/output blocks of `_n` samples; `_n` is selected when creating the FFT filter. |
| `_scale` | Output-sample scale: a value for `set_scale`, a result location for `get_scale`. |

- [`audio\dsp\fftfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7025)

  Copy object including all internal objects and state

  **Call shape [`fftfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7025):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fftfilt.proto.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-101)

  Source: [liquid.h:3830](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3830) · [liquid.h:3873](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0e693d1b0bd2e33e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fftfilt_cccf_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

- [`audio\dsp\fftfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22797)

  Create FFT-based FIR filter using external coefficients

  **Call shape [`fftfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22797):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_create(input__h input__h_len input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fftfilt.proto.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-53)

  Source: [liquid.h:3822](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3822) · [liquid.h:3873](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1ff90db47df193bc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fftfilt_cccf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

- [`audio\dsp\fftfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7035)

  Destroy filter object and free all internal memory

  **Call shape [`fftfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7035):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fftfilt.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-131)

  Source: [liquid.h:3833](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3833) · [liquid.h:3873](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_22adffb204c33061).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fftfilt_cccf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

- [`audio\dsp\fftfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13249)

  Execute the filter on internal buffer and coefficients given a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`fftfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13249):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_execute(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fftfilt.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-194)

  Source: [liquid.h:3850](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3850) · [liquid.h:3873](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d748158db96e3c69).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fftfilt_cccf_execute](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

- [`audio\dsp\fftfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7057)

  Get length of filter object's internal coefficients

  **Call shape [`fftfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7057):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_get_length(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fftfilt.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-257)

  Source: [liquid.h:3860](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3860) · [liquid.h:3873](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e3b5ffac48ce8642).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fftfilt_cccf_get_length](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

- [`audio\dsp\fftfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13233)

  Get output scaling for filter

  **Call shape [`fftfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13233):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_get_scale(input__q input__scale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fftfilt.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-182)

  Source: [liquid.h:3846](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3846) · [liquid.h:3873](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_02c6d247dd9c2064).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fftfilt_cccf_get_scale](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

- [`audio\dsp\fftfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7041)

  Print filter object information to stdout

  **Call shape [`fftfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7041):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fftfilt.proto.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-161)

  Source: [liquid.h:3839](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3839) · [liquid.h:3873](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bb0c7d6ffa5bad38).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fftfilt_cccf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

- [`audio\dsp\fftfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7047)

  Reset filter object's internal buffer

  **Call shape [`fftfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7047):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fftfilt.proto.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-150)

  Source: [liquid.h:3836](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3836) · [liquid.h:3873](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f22d6884c775a3f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fftfilt_cccf_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

- [`audio\dsp\fftfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13220)

  Set output scaling for filter

  **Call shape [`fftfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13220):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_cccf_set_scale(input__q input__scale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fftfilt.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-173)

  Source: [liquid.h:3842](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3842) · [liquid.h:3873](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f4edc6f91eeb8cc7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fftfilt_cccf_set_scale](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3873)

- [`audio\dsp\fftfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7078)

  Copy object including all internal objects and state

  **Call shape [`fftfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7078):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fftfilt.proto.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-101)

  Source: [liquid.h:3830](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3830) · [liquid.h:3868](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_191644aafb0dd948).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fftfilt_crcf_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

- [`audio\dsp\fftfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L21015)

  Create FFT-based FIR filter using external coefficients

  **Call shape [`fftfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L21015):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_create(input__h input__h_len input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fftfilt.proto.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-53)

  Source: [liquid.h:3822](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3822) · [liquid.h:3868](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_38c0ac07bf77ac4c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fftfilt_crcf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

- [`audio\dsp\fftfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7088)

  Destroy filter object and free all internal memory

  **Call shape [`fftfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7088):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fftfilt.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-131)

  Source: [liquid.h:3833](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3833) · [liquid.h:3868](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5c6f76b87cf4c0f5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fftfilt_crcf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

- [`audio\dsp\fftfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13291)

  Execute the filter on internal buffer and coefficients given a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`fftfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13291):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_execute(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fftfilt.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-194)

  Source: [liquid.h:3850](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3850) · [liquid.h:3868](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_29e05594493185c1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fftfilt_crcf_execute](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

- [`audio\dsp\fftfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7110)

  Get length of filter object's internal coefficients

  **Call shape [`fftfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7110):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_get_length(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fftfilt.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-257)

  Source: [liquid.h:3860](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3860) · [liquid.h:3868](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8cf413be09735cc9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fftfilt_crcf_get_length](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

- [`audio\dsp\fftfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13275)

  Get output scaling for filter

  **Call shape [`fftfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13275):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_get_scale(input__q input__scale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fftfilt.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-182)

  Source: [liquid.h:3846](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3846) · [liquid.h:3868](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e480641e0979e526).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fftfilt_crcf_get_scale](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

- [`audio\dsp\fftfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7094)

  Print filter object information to stdout

  **Call shape [`fftfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7094):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fftfilt.proto.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-161)

  Source: [liquid.h:3839](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3839) · [liquid.h:3868](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e05f5eaf7360bc8b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fftfilt_crcf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

- [`audio\dsp\fftfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7100)

  Reset filter object's internal buffer

  **Call shape [`fftfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7100):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fftfilt.proto.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-150)

  Source: [liquid.h:3836](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3836) · [liquid.h:3868](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_52218d85651defdb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fftfilt_crcf_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

- [`audio\dsp\fftfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13262)

  Set output scaling for filter

  **Call shape [`fftfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13262):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_crcf_set_scale(input__q input__scale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fftfilt.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-173)

  Source: [liquid.h:3842](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3842) · [liquid.h:3868](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5b20502e0dca4f85).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fftfilt_crcf_set_scale](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3868)

- [`audio\dsp\fftfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7131)

  Copy object including all internal objects and state

  **Call shape [`fftfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7131):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fftfilt.proto.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-101)

  Source: [liquid.h:3830](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3830) · [liquid.h:3863](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7f6b286de282662a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fftfilt_rrrf_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

- [`audio\dsp\fftfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L21029)

  Create FFT-based FIR filter using external coefficients

  **Call shape [`fftfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L21029):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_create(input__h input__h_len input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fftfilt.proto.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-53)

  Source: [liquid.h:3822](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3822) · [liquid.h:3863](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b1a715e55c4b3205).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fftfilt_rrrf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

- [`audio\dsp\fftfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7141)

  Destroy filter object and free all internal memory

  **Call shape [`fftfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7141):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fftfilt.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-131)

  Source: [liquid.h:3833](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3833) · [liquid.h:3863](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9ff0d2e679deab40).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fftfilt_rrrf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

- [`audio\dsp\fftfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13333)

  Execute the filter on internal buffer and coefficients given a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`fftfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L13333):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_execute(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fftfilt.proto.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-194)

  Source: [liquid.h:3850](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3850) · [liquid.h:3863](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d7c095d63f01d121).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fftfilt_rrrf_execute](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

- [`audio\dsp\fftfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7163)

  Get length of filter object's internal coefficients

  **Call shape [`fftfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7163):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_get_length(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fftfilt.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-257)

  Source: [liquid.h:3860](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3860) · [liquid.h:3863](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_46dfce3a324c4bdc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fftfilt_rrrf_get_length](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

- [`audio\dsp\fftfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13317)

  Get output scaling for filter

  **Call shape [`fftfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L13317):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_get_scale(input__q input__scale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fftfilt.proto.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-182)

  Source: [liquid.h:3846](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3846) · [liquid.h:3863](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d78d57271357559d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fftfilt_rrrf_get_scale](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

- [`audio\dsp\fftfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7147)

  Print filter object information to stdout

  **Call shape [`fftfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7147):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fftfilt.proto.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-161)

  Source: [liquid.h:3839](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3839) · [liquid.h:3863](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_87d0d504389c96c5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fftfilt_rrrf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

- [`audio\dsp\fftfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7153)

  Reset filter object's internal buffer

  **Call shape [`fftfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7153):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fftfilt.proto.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-150)

  Source: [liquid.h:3836](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3836) · [liquid.h:3863](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cc2ca9a46b1c7709).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fftfilt_rrrf_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

- [`audio\dsp\fftfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13304)

  Set output scaling for filter

  **Call shape [`fftfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L13304):**

  ```lm2
  audio\dsp\liquid_dsp\fftfilt_rrrf_set_scale(input__q input__scale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fftfilt.proto.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffftfilt.proto.c&lang=en#line-173)

  Source: [liquid.h:3842](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3842) · [liquid.h:3863](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c19a843cd2173d8f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: fftfilt_rrrf_set_scale](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3863)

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

- [`audio\dsp\spgramcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L31377)

  Clears the internal state of the object, but not the internal buffer

  **Call shape [`spgramcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L31377):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_clear(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-230)

  Source: [liquid.h:2215](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2215) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_01d57ca092fc6f0e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramcf_clear](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

- [`audio\dsp\spgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31355)

  Copy object including all internal objects and state

  **Call shape [`spgramcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31355):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-172)

  Source: [liquid.h:2209](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2209) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c3db74b34e02afc3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramcf_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

- [`audio\dsp\spgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26267)

  Create spgram object, fully defined

  **Call shape [`spgramcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26267):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_create(input__nfft input__wtype input__window_len input__delay)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-80)

  Source: [liquid.h:2193](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2193) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dea34966cf4c1cf8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramcf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

- [`audio\dsp\spgramcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L33175)

  Create default spgram object of a particular transform size using the Kaiser-Bessel window (LIQUID_WINDOW_KAISER), a window length equal to _nfft/2, and a delay of _nfft/4

  **Call shape [`spgramcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L33175):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_create_default(input__nfft)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-162)

  Source: [liquid.h:2203](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2203) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ce1b2f962390313e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramcf_create_default](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

- [`audio\dsp\spgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31384)

  Destroy spgram object, freeing all internally-allocated memory

  **Call shape [`spgramcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31384):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-210)

  Source: [liquid.h:2212](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2212) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8532e3db225085b8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramcf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

- [`audio\dsp\spgramcf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L26929)

  Estimate spectrum on input signal (create temporary object for convenience

  **Call shape [`spgramcf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L26929):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_estimate_psd(input__nfft input__x input__n input__psd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-545)

  Source: [liquid.h:2322](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2322) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d980392f7cd8ddf1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramcf_estimate_psd](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

- [`audio\dsp\spgramcf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L24714)

  Export stand-alone gnuplot file for plotting output spectrum, returning 0 on success, anything other than 0 for failure

  **Call shape [`spgramcf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L24714):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_export_gnuplot(input__q input__filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-486)

  Source: [liquid.h:2315](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2315) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_72dc37234e9c51ce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramcf_export_gnuplot](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

- [`audio\dsp\spgramcf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L31366)

  Get the filter bandwidth for accumulating independent transform squared magnitude outputs.

  **Call shape [`spgramcf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L31366):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_alpha(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-363)

  Source: [liquid.h:2243](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2243) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_71e4e72d4346e5a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramcf_get_alpha](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

- [`audio\dsp\spgramcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L31417)

  Get delay between transforms

  **Call shape [`spgramcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L31417):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_delay(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-327)

  Source: [liquid.h:2267](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2267) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_105a9e4bfe694543).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramcf_get_delay](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

- [`audio\dsp\spgramcf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L31424)

  Get transform (FFT) size

  **Call shape [`spgramcf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L31424):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_nfft(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-315)

  Source: [liquid.h:2261](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2261) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ac8b3f0fbd33c658).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramcf_get_nfft](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

- [`audio\dsp\spgramcf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L31442)

  Get number of samples processed since reset

  **Call shape [`spgramcf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L31442):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_num_samples(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-339)

  Source: [liquid.h:2273](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2273) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c3ca41acb082e711).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramcf_get_num_samples](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

- [`audio\dsp\spgramcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L31449)

  Get number of samples processed since object was created

  **Call shape [`spgramcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L31449):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_num_samples_total(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-345)

  Source: [liquid.h:2276](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2276) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d2bfac8ac4004515).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramcf_get_num_samples_total](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

- [`audio\dsp\spgramcf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L31456)

  Get number of transforms processed since reset

  **Call shape [`spgramcf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L31456):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_num_transforms(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-351)

  Source: [liquid.h:2279](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2279) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_738742fffe75dc10).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramcf_get_num_transforms](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

- [`audio\dsp\spgramcf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L31463)

  Get number of transforms processed since object was created

  **Call shape [`spgramcf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L31463):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_num_transforms_total(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-357)

  Source: [liquid.h:2282](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2282) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_06d58b8ae5e4f00c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramcf_get_num_transforms_total](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

- [`audio\dsp\spgramcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L24782)

  Compute spectral periodogram output (fft-shifted values in dB) from current buffer contents

  **Call shape [`spgramcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L24782):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_psd(input__q input__psd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-468)

  Source: [liquid.h:2308](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2308) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ebf4d6bb821cb066).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramcf_get_psd](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

- [`audio\dsp\spgramcf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L24789)

  Compute spectral periodogram output (fft-shifted values, linear) from current buffer contents

  **Call shape [`spgramcf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L24789):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_psd_mag(input__q input__psd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-448)

  Source: [liquid.h:2301](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2301) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_21e764c6d4d6474c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramcf_get_psd_mag](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

- [`audio\dsp\spgramcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L31431)

  Get length of input tapering window

  **Call shape [`spgramcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L31431):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_window_len(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-321)

  Source: [liquid.h:2264](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2264) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c61636140911f9d2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramcf_get_window_len](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

- [`audio\dsp\spgramcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L31391)

  Get window type used for spectral estimation

  **Call shape [`spgramcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L31391):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_get_wtype(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-333)

  Source: [liquid.h:2270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2270) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5d232447288faaee).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramcf_get_wtype](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

- [`audio\dsp\spgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L31398)

  Print internal state of the object to stdout

  **Call shape [`spgramcf_print`](../../docs/core_catalog/bindings/audio.lm2#L31398):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-264)

  Source: [liquid.h:2222](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2222) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8e77db3457087312).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramcf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

- [`audio\dsp\spgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L24769)

  Push a single sample into the object, executing internal transform as necessary.

  **Call shape [`spgramcf_push`](../../docs/core_catalog/bindings/audio.lm2#L24769):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_push(input__q input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-371)

  Source: [liquid.h:2285](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2285) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_70773bad459c7c97).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramcf_push](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

- [`audio\dsp\spgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31406)

  Reset the object to its original state completely. This effectively executes the clear() method and then resets the internal buffer

  **Call shape [`spgramcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31406):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-249)

  Source: [liquid.h:2218](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2218) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d3c15f587737a1bb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramcf_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

- [`audio\dsp\spgramcf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L24730)

  Set the filter bandwidth for accumulating independent transform squared magnitude outputs. This is used to compute a running time-average power spectral density output. The value of _alpha determines how the power spectral estimate is accumulated across transforms and can range from 0 to 1 with a special case of -1 to accumulate infinitely. Setting _alpha to 0 minimizes the bandwidth and the PSD estimate will never update. Setting _alpha to 1 forces the object to always use the most recent spectral estimate. Setting _alpha to -1 is a special case to enable infinite spectral accumulation.

  **Call shape [`spgramcf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L24730):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_set_alpha(input__q input__alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-272)

  Source: [liquid.h:2225](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2225) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c3a778247cd285bf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramcf_set_alpha](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

- [`audio\dsp\spgramcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L24743)

  Set the center frequency of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spgramcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L24743):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_set_freq(input__q input__freq)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-295)

  Source: [liquid.h:2247](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2247) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c365f3b5274c71ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramcf_set_freq](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

- [`audio\dsp\spgramcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L24756)

  Set the sample rate (frequency) of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spgramcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L24756):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_set_rate(input__q input__rate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-303)

  Source: [liquid.h:2254](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2254) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eefc709c9c0c327a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramcf_set_rate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

- [`audio\dsp\spgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L24804)

  Write a block of samples to the object, executing internal transform as necessary.

  **Call shape [`spgramcf_write`](../../docs/core_catalog/bindings/audio.lm2#L24804):**

  ```lm2
  audio\dsp\liquid_dsp\spgramcf_write(input__q input__x input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-396)

  Source: [liquid.h:2292](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2292) · [liquid.h:2333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_66e9ab499b3a4d64).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramcf_write](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2333)

- [`audio\dsp\spgramf_clear`](../../docs/core_catalog/bindings/audio.lm2#L31507)

  Clears the internal state of the object, but not the internal buffer

  **Call shape [`spgramf_clear`](../../docs/core_catalog/bindings/audio.lm2#L31507):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_clear(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-230)

  Source: [liquid.h:2215](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2215) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_53d1cdeaef07da21).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramf_clear](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

- [`audio\dsp\spgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31485)

  Copy object including all internal objects and state

  **Call shape [`spgramf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31485):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-172)

  Source: [liquid.h:2209](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2209) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1b1256c0474952b6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramf_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

- [`audio\dsp\spgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L26283)

  Create spgram object, fully defined

  **Call shape [`spgramf_create`](../../docs/core_catalog/bindings/audio.lm2#L26283):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_create(input__nfft input__wtype input__window_len input__delay)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-80)

  Source: [liquid.h:2193](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2193) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6acc08ab12bbddf9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

- [`audio\dsp\spgramf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L33186)

  Create default spgram object of a particular transform size using the Kaiser-Bessel window (LIQUID_WINDOW_KAISER), a window length equal to _nfft/2, and a delay of _nfft/4

  **Call shape [`spgramf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L33186):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_create_default(input__nfft)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-162)

  Source: [liquid.h:2203](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2203) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a684c954ce9e4092).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramf_create_default](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

- [`audio\dsp\spgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31514)

  Destroy spgram object, freeing all internally-allocated memory

  **Call shape [`spgramf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31514):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-210)

  Source: [liquid.h:2212](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2212) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cb214a5523814c2b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

- [`audio\dsp\spgramf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L26673)

  Estimate spectrum on input signal (create temporary object for convenience

  **Call shape [`spgramf_estimate_psd`](../../docs/core_catalog/bindings/audio.lm2#L26673):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_estimate_psd(input__nfft input__x input__n input__psd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-545)

  Source: [liquid.h:2322](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2322) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_91f2271cdd6c93ce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramf_estimate_psd](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

- [`audio\dsp\spgramf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L24818)

  Export stand-alone gnuplot file for plotting output spectrum, returning 0 on success, anything other than 0 for failure

  **Call shape [`spgramf_export_gnuplot`](../../docs/core_catalog/bindings/audio.lm2#L24818):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_export_gnuplot(input__q input__filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-486)

  Source: [liquid.h:2315](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2315) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_459277fc7615c63f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramf_export_gnuplot](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

- [`audio\dsp\spgramf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L31496)

  Get the filter bandwidth for accumulating independent transform squared magnitude outputs.

  **Call shape [`spgramf_get_alpha`](../../docs/core_catalog/bindings/audio.lm2#L31496):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_alpha(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-363)

  Source: [liquid.h:2243](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2243) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9283bb64ec8399eb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramf_get_alpha](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

- [`audio\dsp\spgramf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L31547)

  Get delay between transforms

  **Call shape [`spgramf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L31547):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_delay(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-327)

  Source: [liquid.h:2267](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2267) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c6d9e893d51a0dd5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramf_get_delay](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

- [`audio\dsp\spgramf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L31554)

  Get transform (FFT) size

  **Call shape [`spgramf_get_nfft`](../../docs/core_catalog/bindings/audio.lm2#L31554):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_nfft(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-315)

  Source: [liquid.h:2261](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2261) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5814761dd73f879d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramf_get_nfft](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

- [`audio\dsp\spgramf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L31572)

  Get number of samples processed since reset

  **Call shape [`spgramf_get_num_samples`](../../docs/core_catalog/bindings/audio.lm2#L31572):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_num_samples(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-339)

  Source: [liquid.h:2273](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2273) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_294db714bd6a5ab8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramf_get_num_samples](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

- [`audio\dsp\spgramf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L31579)

  Get number of samples processed since object was created

  **Call shape [`spgramf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L31579):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_num_samples_total(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-345)

  Source: [liquid.h:2276](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2276) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3f8918569d6a5d42).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramf_get_num_samples_total](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

- [`audio\dsp\spgramf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L31586)

  Get number of transforms processed since reset

  **Call shape [`spgramf_get_num_transforms`](../../docs/core_catalog/bindings/audio.lm2#L31586):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_num_transforms(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-351)

  Source: [liquid.h:2279](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2279) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_336cdba750ba0491).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramf_get_num_transforms](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

- [`audio\dsp\spgramf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L31593)

  Get number of transforms processed since object was created

  **Call shape [`spgramf_get_num_transforms_total`](../../docs/core_catalog/bindings/audio.lm2#L31593):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_num_transforms_total(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-357)

  Source: [liquid.h:2282](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2282) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bf5488adb2045ef0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramf_get_num_transforms_total](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

- [`audio\dsp\spgramf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L24885)

  Compute spectral periodogram output (fft-shifted values in dB) from current buffer contents

  **Call shape [`spgramf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L24885):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_psd(input__q input__psd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-468)

  Source: [liquid.h:2308](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2308) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_da20570aab48b5b7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramf_get_psd](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

- [`audio\dsp\spgramf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L24892)

  Compute spectral periodogram output (fft-shifted values, linear) from current buffer contents

  **Call shape [`spgramf_get_psd_mag`](../../docs/core_catalog/bindings/audio.lm2#L24892):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_psd_mag(input__q input__psd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-448)

  Source: [liquid.h:2301](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2301) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a255ad34aef6236b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramf_get_psd_mag](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

- [`audio\dsp\spgramf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L31561)

  Get length of input tapering window

  **Call shape [`spgramf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L31561):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_window_len(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-321)

  Source: [liquid.h:2264](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2264) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_38f904b866f1a039).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramf_get_window_len](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

- [`audio\dsp\spgramf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L31521)

  Get window type used for spectral estimation

  **Call shape [`spgramf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L31521):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_get_wtype(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-333)

  Source: [liquid.h:2270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2270) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a2cc43138e901210).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramf_get_wtype](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

- [`audio\dsp\spgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L31528)

  Print internal state of the object to stdout

  **Call shape [`spgramf_print`](../../docs/core_catalog/bindings/audio.lm2#L31528):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-264)

  Source: [liquid.h:2222](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2222) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d811b1361521ba0b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

- [`audio\dsp\spgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L24872)

  Push a single sample into the object, executing internal transform as necessary.

  **Call shape [`spgramf_push`](../../docs/core_catalog/bindings/audio.lm2#L24872):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_push(input__q input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-371)

  Source: [liquid.h:2285](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2285) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_404d8977051f863e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramf_push](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

- [`audio\dsp\spgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31536)

  Reset the object to its original state completely. This effectively executes the clear() method and then resets the internal buffer

  **Call shape [`spgramf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31536):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-249)

  Source: [liquid.h:2218](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2218) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f38accd45df14b92).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramf_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

- [`audio\dsp\spgramf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L24834)

  Set the filter bandwidth for accumulating independent transform squared magnitude outputs. This is used to compute a running time-average power spectral density output. The value of _alpha determines how the power spectral estimate is accumulated across transforms and can range from 0 to 1 with a special case of -1 to accumulate infinitely. Setting _alpha to 0 minimizes the bandwidth and the PSD estimate will never update. Setting _alpha to 1 forces the object to always use the most recent spectral estimate. Setting _alpha to -1 is a special case to enable infinite spectral accumulation.

  **Call shape [`spgramf_set_alpha`](../../docs/core_catalog/bindings/audio.lm2#L24834):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_set_alpha(input__q input__alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-272)

  Source: [liquid.h:2225](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2225) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_72c7d99a481faf59).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramf_set_alpha](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

- [`audio\dsp\spgramf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L24847)

  Set the center frequency of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spgramf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L24847):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_set_freq(input__q input__freq)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-295)

  Source: [liquid.h:2247](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2247) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ff9e4e38d4ea72a1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramf_set_freq](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

- [`audio\dsp\spgramf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L24860)

  Set the sample rate (frequency) of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spgramf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L24860):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_set_rate(input__q input__rate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-303)

  Source: [liquid.h:2254](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2254) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3b8a2ca2345f2cf1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramf_set_rate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

- [`audio\dsp\spgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L24907)

  Write a block of samples to the object, executing internal transform as necessary.

  **Call shape [`spgramf_write`](../../docs/core_catalog/bindings/audio.lm2#L24907):**

  ```lm2
  audio\dsp\liquid_dsp\spgramf_write(input__q input__x input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spgram.proto.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspgram.proto.c&lang=en#line-396)

  Source: [liquid.h:2292](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2292) · [liquid.h:2338](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_00b87f64af54de08).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spgramf_write](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2338)

<a id="family-dsp-spwaterfall"></a>
### Spectrum over time

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_nfft`, `_window_len`, `_delay`, `_wtype` | FFT size, window length, sample hop between spectra and window type. |
| `_x`, `_n` | Input samples and block sample count. |
| `_freq`, `_rate` | Center frequency and sample rate used to label the scale. |
| `_base`, `_commands`, `_width`, `_height`, `_time` | Spectrogram-output settings: filename, formatting commands, image size and number of retained time slices. |

- [`audio\dsp\spwaterfallcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L31634)

  Clears the internal state of the object, but not the internal buffer

  **Call shape [`spwaterfallcf_clear`](../../docs/core_catalog/bindings/audio.lm2#L31634):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_clear(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-178)

  Source: [liquid.h:2480](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2480) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aa695aa70faf842e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallcf_clear](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

- [`audio\dsp\spwaterfallcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31614)

  Copy object including all internal objects and state

  **Call shape [`spwaterfallcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31614):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-134)

  Source: [liquid.h:2474](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2474) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_db966a30738ee074).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallcf_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

- [`audio\dsp\spwaterfallcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26302)

  Create spwaterfall object, fully defined

  **Call shape [`spwaterfallcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26302):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_create(input__nfft input__wtype input__window_len input__delay input__time)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-73)

  Source: [liquid.h:2456](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2456) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fe1ba1d2fa0d30f1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallcf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

- [`audio\dsp\spwaterfallcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L33132)

  Create default spwaterfall object (Kaiser-Bessel window)

  **Call shape [`spwaterfallcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L33132):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_create_default(input__nfft input__time)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-122)

  Source: [liquid.h:2468](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2468) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0a9451a6cc887e07).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallcf_create_default](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

- [`audio\dsp\spwaterfallcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31640)

  Destroy spwaterfall object, freeing all internally-allocated memory

  **Call shape [`spwaterfallcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31640):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-162)

  Source: [liquid.h:2477](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2477) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_df5458cd22320585).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallcf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

- [`audio\dsp\spwaterfallcf_export`](../../docs/core_catalog/bindings/audio.lm2#L24920)

  Export set of files for plotting

  **Call shape [`spwaterfallcf_export`](../../docs/core_catalog/bindings/audio.lm2#L24920):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_export(input__q input__base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-331)

  Source: [liquid.h:2556](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2556) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8302632e9739349).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallcf_export](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

- [`audio\dsp\spwaterfallcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L31669)

  Get delay between transforms used in spectral estimation

  **Call shape [`spwaterfallcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L31669):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_get_delay(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-227)

  Source: [liquid.h:2502](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2502) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5bccf116635d7b23).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallcf_get_delay](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

- [`audio\dsp\spwaterfallcf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L31675)

  Get FFT size (columns in PSD output)

  **Call shape [`spwaterfallcf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L31675):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_get_num_freq(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-209)

  Source: [liquid.h:2493](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2493) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_214b82c6796f8fc6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallcf_get_num_freq](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

- [`audio\dsp\spwaterfallcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L31697)

  Get number of samples processed since object was created

  **Call shape [`spwaterfallcf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L31697):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_get_num_samples_total(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-203)

  Source: [liquid.h:2490](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2490) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_45f4c7fb46b5b621).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallcf_get_num_samples_total](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

- [`audio\dsp\spwaterfallcf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L31681)

  Get number of accumulated FFTs (rows in PSD output)

  **Call shape [`spwaterfallcf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L31681):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_get_num_time(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-215)

  Source: [liquid.h:2496](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2496) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2ff4b52f349bbe3f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallcf_get_num_time](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

- [`audio\dsp\spwaterfallcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L31624)

  Get power spectral density (PSD), size: nfft x time

  **Call shape [`spwaterfallcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L31624):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_get_psd(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-239)

  Source: [liquid.h:2508](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2508) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_25b128b1b174af49).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallcf_get_psd](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

- [`audio\dsp\spwaterfallcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L31687)

  Get window length used in spectral estimation

  **Call shape [`spwaterfallcf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L31687):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_get_window_len(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-221)

  Source: [liquid.h:2499](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2499) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a23fc6ae1c0ed948).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallcf_get_window_len](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

- [`audio\dsp\spwaterfallcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L31646)

  Get window type used in spectral estimation

  **Call shape [`spwaterfallcf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L31646):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_get_wtype(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-233)

  Source: [liquid.h:2505](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2505) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bfb3946a6e919f71).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallcf_get_wtype](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

- [`audio\dsp\spwaterfallcf_print`](../../docs/core_catalog/bindings/audio.lm2#L31652)

  Print internal state of the object to stdout

  **Call shape [`spwaterfallcf_print`](../../docs/core_catalog/bindings/audio.lm2#L31652):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-196)

  Source: [liquid.h:2487](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2487) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ab556dbfac7d0e64).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallcf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

- [`audio\dsp\spwaterfallcf_push`](../../docs/core_catalog/bindings/audio.lm2#L24972)

  Push a single sample into the object, executing internal transform as necessary.

  **Call shape [`spwaterfallcf_push`](../../docs/core_catalog/bindings/audio.lm2#L24972):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_push(input__q input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-302)

  Source: [liquid.h:2540](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2540) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_597a80c52dbf4348).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallcf_push](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

- [`audio\dsp\spwaterfallcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31659)

  Reset the object to its original state completely. This effectively executes the clear() method and then resets the internal buffer

  **Call shape [`spwaterfallcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31659):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-187)

  Source: [liquid.h:2483](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2483) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a702741dc04d2a8a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallcf_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

- [`audio\dsp\spwaterfallcf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L24932)

  Set commands for executing directly before 'plot' statement.

  **Call shape [`spwaterfallcf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L24932):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_set_commands(input__q input__commands)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-275)

  Source: [liquid.h:2534](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2534) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d5bd0548b7b31bd3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallcf_set_commands](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

- [`audio\dsp\spwaterfallcf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L25002)

  Set the canvas size. This is for display purposes only when generating the output image.

  **Call shape [`spwaterfallcf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L25002):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_set_dims(input__q input__width input__height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-265)

  Source: [liquid.h:2525](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2525) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3184edecb43f0192).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallcf_set_dims](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

- [`audio\dsp\spwaterfallcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L24946)

  Set the center frequency of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spwaterfallcf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L24946):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_set_freq(input__q input__freq)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-245)

  Source: [liquid.h:2511](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2511) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1418d7612d579519).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallcf_set_freq](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

- [`audio\dsp\spwaterfallcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L24959)

  Set the sample rate (frequency) of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spwaterfallcf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L24959):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_set_rate(input__q input__rate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-253)

  Source: [liquid.h:2518](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2518) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c3d035ff1c452fab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallcf_set_rate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

- [`audio\dsp\spwaterfallcf_write`](../../docs/core_catalog/bindings/audio.lm2#L24987)

  Write a block of samples to the object, executing internal transform as necessary.

  **Call shape [`spwaterfallcf_write`](../../docs/core_catalog/bindings/audio.lm2#L24987):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallcf_write(input__q input__x input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-317)

  Source: [liquid.h:2547](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2547) · [liquid.h:2563](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_90c997c5d9dc5835).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallcf_write](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2563)

- [`audio\dsp\spwaterfallf_clear`](../../docs/core_catalog/bindings/audio.lm2#L31738)

  Clears the internal state of the object, but not the internal buffer

  **Call shape [`spwaterfallf_clear`](../../docs/core_catalog/bindings/audio.lm2#L31738):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_clear(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-178)

  Source: [liquid.h:2480](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2480) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eaf57cd9984a5bd7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallf_clear](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

- [`audio\dsp\spwaterfallf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31718)

  Copy object including all internal objects and state

  **Call shape [`spwaterfallf_copy`](../../docs/core_catalog/bindings/audio.lm2#L31718):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-134)

  Source: [liquid.h:2474](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2474) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_07e32b6cd61376d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallf_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

- [`audio\dsp\spwaterfallf_create`](../../docs/core_catalog/bindings/audio.lm2#L26320)

  Create spwaterfall object, fully defined

  **Call shape [`spwaterfallf_create`](../../docs/core_catalog/bindings/audio.lm2#L26320):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_create(input__nfft input__wtype input__window_len input__delay input__time)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-73)

  Source: [liquid.h:2456](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2456) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_65971249dcc76731).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

- [`audio\dsp\spwaterfallf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L33144)

  Create default spwaterfall object (Kaiser-Bessel window)

  **Call shape [`spwaterfallf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L33144):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_create_default(input__nfft input__time)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-122)

  Source: [liquid.h:2468](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2468) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_354a93103c6175f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallf_create_default](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

- [`audio\dsp\spwaterfallf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31744)

  Destroy spwaterfall object, freeing all internally-allocated memory

  **Call shape [`spwaterfallf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31744):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-162)

  Source: [liquid.h:2477](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2477) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c45ca892b61a4c38).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

- [`audio\dsp\spwaterfallf_export`](../../docs/core_catalog/bindings/audio.lm2#L25015)

  Export set of files for plotting

  **Call shape [`spwaterfallf_export`](../../docs/core_catalog/bindings/audio.lm2#L25015):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_export(input__q input__base)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-331)

  Source: [liquid.h:2556](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2556) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d1826826a9e04553).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallf_export](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

- [`audio\dsp\spwaterfallf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L31773)

  Get delay between transforms used in spectral estimation

  **Call shape [`spwaterfallf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L31773):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_get_delay(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-227)

  Source: [liquid.h:2502](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2502) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2ad83922a0057e6d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallf_get_delay](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

- [`audio\dsp\spwaterfallf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L31779)

  Get FFT size (columns in PSD output)

  **Call shape [`spwaterfallf_get_num_freq`](../../docs/core_catalog/bindings/audio.lm2#L31779):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_get_num_freq(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-209)

  Source: [liquid.h:2493](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2493) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b0db5670f139b53f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallf_get_num_freq](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

- [`audio\dsp\spwaterfallf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L31801)

  Get number of samples processed since object was created

  **Call shape [`spwaterfallf_get_num_samples_total`](../../docs/core_catalog/bindings/audio.lm2#L31801):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_get_num_samples_total(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-203)

  Source: [liquid.h:2490](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2490) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_09bce4a3982425ab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallf_get_num_samples_total](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

- [`audio\dsp\spwaterfallf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L31785)

  Get number of accumulated FFTs (rows in PSD output)

  **Call shape [`spwaterfallf_get_num_time`](../../docs/core_catalog/bindings/audio.lm2#L31785):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_get_num_time(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-215)

  Source: [liquid.h:2496](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2496) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6da609505bda31e1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallf_get_num_time](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

- [`audio\dsp\spwaterfallf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L31728)

  Get power spectral density (PSD), size: nfft x time

  **Call shape [`spwaterfallf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L31728):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_get_psd(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-239)

  Source: [liquid.h:2508](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2508) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2cdf5b58ceaea65d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallf_get_psd](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

- [`audio\dsp\spwaterfallf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L31791)

  Get window length used in spectral estimation

  **Call shape [`spwaterfallf_get_window_len`](../../docs/core_catalog/bindings/audio.lm2#L31791):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_get_window_len(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-221)

  Source: [liquid.h:2499](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2499) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6ab6cd14982b15cd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallf_get_window_len](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

- [`audio\dsp\spwaterfallf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L31750)

  Get window type used in spectral estimation

  **Call shape [`spwaterfallf_get_wtype`](../../docs/core_catalog/bindings/audio.lm2#L31750):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_get_wtype(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-233)

  Source: [liquid.h:2505](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2505) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f2f5c75a3f6bc867).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallf_get_wtype](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

- [`audio\dsp\spwaterfallf_print`](../../docs/core_catalog/bindings/audio.lm2#L31756)

  Print internal state of the object to stdout

  **Call shape [`spwaterfallf_print`](../../docs/core_catalog/bindings/audio.lm2#L31756):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-196)

  Source: [liquid.h:2487](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2487) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2067373f1d8bf1ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

- [`audio\dsp\spwaterfallf_push`](../../docs/core_catalog/bindings/audio.lm2#L25066)

  Push a single sample into the object, executing internal transform as necessary.

  **Call shape [`spwaterfallf_push`](../../docs/core_catalog/bindings/audio.lm2#L25066):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_push(input__q input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-302)

  Source: [liquid.h:2540](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2540) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_94193981ade9ddcf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallf_push](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

- [`audio\dsp\spwaterfallf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31763)

  Reset the object to its original state completely. This effectively executes the clear() method and then resets the internal buffer

  **Call shape [`spwaterfallf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31763):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-187)

  Source: [liquid.h:2483](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2483) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_992f9b298fbb7144).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallf_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

- [`audio\dsp\spwaterfallf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L25027)

  Set commands for executing directly before 'plot' statement.

  **Call shape [`spwaterfallf_set_commands`](../../docs/core_catalog/bindings/audio.lm2#L25027):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_set_commands(input__q input__commands)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-275)

  Source: [liquid.h:2534](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2534) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ac940a2fcb0c658c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallf_set_commands](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

- [`audio\dsp\spwaterfallf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L25096)

  Set the canvas size. This is for display purposes only when generating the output image.

  **Call shape [`spwaterfallf_set_dims`](../../docs/core_catalog/bindings/audio.lm2#L25096):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_set_dims(input__q input__width input__height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-265)

  Source: [liquid.h:2525](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2525) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_849244f5dd243a73).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallf_set_dims](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

- [`audio\dsp\spwaterfallf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L25041)

  Set the center frequency of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spwaterfallf_set_freq`](../../docs/core_catalog/bindings/audio.lm2#L25041):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_set_freq(input__q input__freq)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-245)

  Source: [liquid.h:2511](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2511) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e29a38e6b1fefab0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallf_set_freq](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

- [`audio\dsp\spwaterfallf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L25054)

  Set the sample rate (frequency) of the received signal. This is for display purposes only when generating the output image.

  **Call shape [`spwaterfallf_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L25054):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_set_rate(input__q input__rate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-253)

  Source: [liquid.h:2518](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2518) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5c632846911db041).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallf_set_rate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

- [`audio\dsp\spwaterfallf_write`](../../docs/core_catalog/bindings/audio.lm2#L25081)

  Write a block of samples to the object, executing internal transform as necessary.

  **Call shape [`spwaterfallf_write`](../../docs/core_catalog/bindings/audio.lm2#L25081):**

  ```lm2
  audio\dsp\liquid_dsp\spwaterfallf_write(input__q input__x input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spwaterfall.proto.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffft%2Fsrc%2Fspwaterfall.proto.c&lang=en#line-317)

  Source: [liquid.h:2547](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2547) · [liquid.h:2568](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_44c9f9f77d924e18).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: spwaterfallf_write](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2568)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
