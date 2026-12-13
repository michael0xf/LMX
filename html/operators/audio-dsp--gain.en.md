# Gain and automatic gain control

Gain and automatic gain control — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

AGC estimates the input level and adjusts gain. Set its response parameters before supplying samples or blocks. Level estimates, squelch state and current gain can be read from the same object.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4768) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-gain"></a>
## Gain and automatic gain control


<a id="family-dsp-agc"></a>
### Automatic gain control

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | Input `_x` and output `_y` samples; block forms process `_n` elements. |
| `_bt` | Gain-control loop bandwidth–time constant. |
| `_gain`, `_scale`, `_x2` | Linear gain, output scale and input-level estimate. |
| `_rssi`, `_thresh` | RSSI and squelch threshold in dB. |
| `_timeout` | Sample count before the squelch timeout. |

- [`audio\dsp\agc_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L4788)

  Copy object including all internal objects and state

  **Call shape [`agc_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L4788):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_copy(input__q)
  ```

  **C implementation:** [agc.proto.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-92)

  Source: [liquid.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-689) · [LMX adapter: audio.lm2:4781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4781) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4781)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9ca5f54760385aab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4781)

- [`audio\dsp\agc_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L29248)

  Create automatic gain control object.

  **Call shape [`agc_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L29248):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_create()
  ```

  **C implementation:** [agc.proto.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-68)

  Source: [liquid.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-686) · [LMX adapter: audio.lm2:29242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29242) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:29242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29242)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_40b8c998b630a923).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:29242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29242)

- [`audio\dsp\agc_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4846)

  Destroy object, freeing all internally-allocated memory.

  **Call shape [`agc_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4846):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_destroy(input__q)
  ```

  **C implementation:** [agc.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-105)

  Source: [liquid.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-692) · [LMX adapter: audio.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4839) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4839)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_11e6ab65d53b29ff).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4839)

- [`audio\dsp\agc_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10919)

  Execute automatic gain control on an single input sample

  **Call shape [`agc_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L10919):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_execute(input__q input__x input__y)
  ```

  **C implementation:** [agc.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-148)

  Source: [liquid.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-707) · [LMX adapter: audio.lm2:10909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10909) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:10909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10909)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_85e6fd8b2f54beaf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:10909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10909)

- [`audio\dsp\agc_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L10952)

  Execute automatic gain control on block of samples pointed to by _x and store the result in the array of the same length _y.

  **Call shape [`agc_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L10952):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [agc.proto.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-186)

  Source: [liquid.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-715) · [LMX adapter: audio.lm2:10939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10939) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:10939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10939)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9a05cad31cc69bc2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:10939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10939)

- [`audio\dsp\agc_crcf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L4799)

  Get the agc object's loop filter bandwidth.

  **Call shape [`agc_crcf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L4799):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_get_bandwidth(input__q)
  ```

  <a id="worked-capi_df1fb95fb188e1e6"></a>
  **LMX example · `agc_crcf_get_bandwidth`**

  Measure how far the result of `agc_crcf_get_bandwidth` lies from `reference`.

  ```lm2
  float: observed := audio\dsp\liquid_dsp\agc_crcf_get_bandwidth(_q)
  float: difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [agc.proto.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-222)

  Source: [liquid.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-745) · [LMX adapter: audio.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4792) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4792)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_df1fb95fb188e1e6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_get_bandwidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4792)

- [`audio\dsp\agc_crcf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L4806)

  Get the gain value currently being applied to the input signal (linear).

  **Call shape [`agc_crcf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L4806):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_get_gain(input__q)
  ```

  **C implementation:** [agc.proto.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-294)

  Source: [liquid.h:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-773) · [LMX adapter: audio.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4792) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4792)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5f768fc4ff0ebaec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_get_gain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4792)

- [`audio\dsp\agc_crcf_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L4814)

  Get the agc object's estimated received signal strength indication (RSSI) on the input signal. This is similar to getting the signal level (above), but returns the result in dB rather than on a linear scale.

  **Call shape [`agc_crcf_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L4814):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_get_rssi(input__q)
  ```

  **C implementation:** [agc.proto.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-272)

  Source: [liquid.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-761) · [LMX adapter: audio.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4792) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4792)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8997eba977e187f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_get_rssi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4792)

- [`audio\dsp\agc_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L4821)

  Get the output scaling applied to each sample (linear).

  **Call shape [`agc_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L4821):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_get_scale(input__q)
  ```

  **C implementation:** [agc.proto.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-314)

  Source: [liquid.h:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-784) · [LMX adapter: audio.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4792) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4792)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c1f9906791e0610c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4792)

- [`audio\dsp\agc_crcf_get_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L4828)

  Get the input signal's estimated energy level, relative to unity. The result is a linear value.

  **Call shape [`agc_crcf_get_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L4828):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_get_signal_level(input__q)
  ```

  **C implementation:** [agc.proto.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-249)

  Source: [liquid.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-748) · [LMX adapter: audio.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4792) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4792)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_27f309d936d2560d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_get_signal_level)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4792)

- [`audio\dsp\agc_crcf_init`](../../docs/core_catalog/bindings/audio.lm2#L10934)

  Estimate signal level and initialize internal gain on an input array.

  **Call shape [`agc_crcf_init`](../../docs/core_catalog/bindings/audio.lm2#L10934):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_init(input__q input__x input__n)
  ```

  **C implementation:** [agc.proto.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-336)

  Source: [liquid.h:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-794) · [LMX adapter: audio.lm2:10924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10924) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:10924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10924)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2c15cd95a849daef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:10924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10924)

- [`audio\dsp\agc_crcf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L4853)

  Get lock state of agc object

  **Call shape [`agc_crcf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L4853):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_is_locked(input__q)
  ```

  **C implementation:** [agc.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-216)

  Source: [liquid.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-737) · [LMX adapter: audio.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4839) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4839)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bb1c2ddb97c57bc3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_is_locked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4839)

- [`audio\dsp\agc_crcf_lock`](../../docs/core_catalog/bindings/audio.lm2#L4862)

  Lock agc object. When locked, the agc object still makes an estimate of the signal level, but the gain setting is fixed and does not change. This is useful for providing coarse input signal level correction and quickly detecting a packet burst but not distorting signals with amplitude variation due to modulation.

  **Call shape [`agc_crcf_lock`](../../docs/core_catalog/bindings/audio.lm2#L4862):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_lock(input__q)
  ```

  **C implementation:** [agc.proto.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-201)

  Source: [liquid.h:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-726) · [LMX adapter: audio.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4839) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4839)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f5f2124a74db8a01).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_lock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4839)

- [`audio\dsp\agc_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L4870)

  Print object properties to stdout, including received signal strength indication (RSSI), loop bandwidth, lock status, and squelch status.

  **Call shape [`agc_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L4870):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_print(input__q)
  ```

  **C implementation:** [agc.proto.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-114)

  Source: [liquid.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-695) · [LMX adapter: audio.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4839) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4839)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_86bdfebf23e2c25c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4839)

- [`audio\dsp\agc_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L4879)

  Reset internal state of agc object, including gain estimate, input signal level estimate, lock status, and squelch mode If the squelch mode is disabled, it stays disabled, but all enabled modes (e.g. LIQUID_AGC_SQUELCH_TIMEOUT) resets to just LIQUID_AGC_SQUELCH_ENABLED.

  **Call shape [`agc_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L4879):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_reset(input__q)
  ```

  **C implementation:** [agc.proto.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-126)

  Source: [liquid.h:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-700) · [LMX adapter: audio.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4839) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4839)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5ec3c20db2188275).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4839)

- [`audio\dsp\agc_crcf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L10841)

  Set loop filter bandwidth: attack/release time.

  **Call shape [`agc_crcf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L10841):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_set_bandwidth(input__q input__bt)
  ```

  **C implementation:** [agc.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-230)

  Source: [liquid.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-740) · [LMX adapter: audio.lm2:10833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10833) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:10833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10833)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_01ebd02dde14d98b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_set_bandwidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:10833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10833)

- [`audio\dsp\agc_crcf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L10853)

  Set the agc object's internal gain by specifying an explicit linear value.

  **Call shape [`agc_crcf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L10853):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_set_gain(input__q input__gain)
  ```

  **C implementation:** [agc.proto.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-300)

  Source: [liquid.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-777) · [LMX adapter: audio.lm2:10845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10845) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:10845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10845)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8e3603bfc0069e58).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_set_gain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:10845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10845)

- [`audio\dsp\agc_crcf_set_rssi`](../../docs/core_catalog/bindings/audio.lm2#L10866)

  Set the agc object's estimated received signal strength indication (RSSI) on the input signal by specifying an explicit value in dB.

  **Call shape [`agc_crcf_set_rssi`](../../docs/core_catalog/bindings/audio.lm2#L10866):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_set_rssi(input__q input__rssi)
  ```

  **C implementation:** [agc.proto.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-278)

  Source: [liquid.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-767) · [LMX adapter: audio.lm2:10857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10857) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:10857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10857)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_20f7f6ede1f05376).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_set_rssi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:10857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10857)

- [`audio\dsp\agc_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L10879)

  Set the agc object's output scaling (linear). Note that this does affect the response of the AGC. _gain : gain to apply to input signal, _gain > 0

  **Call shape [`agc_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L10879):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_set_scale(input__q input__scale)
  ```

  **C implementation:** [agc.proto.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-320)

  Source: [liquid.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-787) · [LMX adapter: audio.lm2:10870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10870) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:10870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10870)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5adbf072f03bc616).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:10870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10870)

- [`audio\dsp\agc_crcf_set_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L10904)

  Set the agc object's estimate of the input signal by specifying an explicit linear value. This is useful for initializing the agc object with a preliminary estimate of the signal level to help gain convergence.

  **Call shape [`agc_crcf_set_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L10904):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_set_signal_level(input__q input__x2)
  ```

  **C implementation:** [agc.proto.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-255)

  Source: [liquid.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-752) · [LMX adapter: audio.lm2:10895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10895) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:10895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10895)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c43d94fced8c2486).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_set_signal_level)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:10895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10895)

- [`audio\dsp\agc_crcf_squelch_disable`](../../docs/core_catalog/bindings/audio.lm2#L4886)

  Disable squelch mode.

  **Call shape [`agc_crcf_squelch_disable`](../../docs/core_catalog/bindings/audio.lm2#L4886):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_disable(input__q)
  ```

  **C implementation:** [agc.proto.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-367)

  Source: [liquid.h:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-806) · [LMX adapter: audio.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4839) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4839)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_063c2255aa873812).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_squelch_disable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4839)

- [`audio\dsp\agc_crcf_squelch_enable`](../../docs/core_catalog/bindings/audio.lm2#L4893)

  Enable squelch mode.

  **Call shape [`agc_crcf_squelch_enable`](../../docs/core_catalog/bindings/audio.lm2#L4893):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_enable(input__q)
  ```

  **C implementation:** [agc.proto.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-360)

  Source: [liquid.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-803) · [LMX adapter: audio.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4839) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4839)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3e0ef05e99043dfe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_squelch_enable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4839)

- [`audio\dsp\agc_crcf_squelch_get_status`](../../docs/core_catalog/bindings/audio.lm2#L4900)

  Get squelch status (e.g. LIQUID_AGC_SQUELCH_TIMEOUT)

  **Call shape [`agc_crcf_squelch_get_status`](../../docs/core_catalog/bindings/audio.lm2#L4900):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_get_status(input__q)
  ```

  **C implementation:** [agc.proto.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-412)

  Source: [liquid.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-830) · [LMX adapter: audio.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4839) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4839)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_96a39eb96a164f91).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_squelch_get_status)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4839)

- [`audio\dsp\agc_crcf_squelch_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L4835)

  Get squelch threshold (value in dB)

  **Call shape [`agc_crcf_squelch_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L4835):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_get_threshold(input__q)
  ```

  **C implementation:** [agc.proto.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-390)

  Source: [liquid.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-818) · [LMX adapter: audio.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4792) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4792)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a3b9d64fe31821b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_squelch_get_threshold)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4792)

- [`audio\dsp\agc_crcf_squelch_get_timeout`](../../docs/core_catalog/bindings/audio.lm2#L4925)

  Get squelch timeout (number of samples)

  **Call shape [`agc_crcf_squelch_get_timeout`](../../docs/core_catalog/bindings/audio.lm2#L4925):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_get_timeout(input__q)
  ```

  **C implementation:** [agc.proto.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-406)

  Source: [liquid.h:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-827) · [LMX adapter: audio.lm2:4918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4918) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4918)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ef1fd705c3d6ff35).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_squelch_get_timeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4918)

- [`audio\dsp\agc_crcf_squelch_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L4907)

  Return flag indicating if squelch is enabled or not.

  **Call shape [`agc_crcf_squelch_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L4907):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_is_enabled(input__q)
  ```

  **C implementation:** [agc.proto.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-374)

  Source: [liquid.h:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-809) · [LMX adapter: audio.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4839) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4839)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ee2544981259552e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_squelch_is_enabled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4839)

- [`audio\dsp\agc_crcf_squelch_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L10891)

  Set threshold for enabling/disabling squelch.

  **Call shape [`agc_crcf_squelch_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L10891):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_set_threshold(input__q input__thresh)
  ```

  **C implementation:** [agc.proto.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-382)

  Source: [liquid.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-812) · [LMX adapter: audio.lm2:10883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10883) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:10883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10883)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1e5ba5ce25e252e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_squelch_set_threshold)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:10883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10883)

- [`audio\dsp\agc_crcf_squelch_set_timeout`](../../docs/core_catalog/bindings/audio.lm2#L10965)

  Set timeout before enabling squelch.

  **Call shape [`agc_crcf_squelch_set_timeout`](../../docs/core_catalog/bindings/audio.lm2#L10965):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_set_timeout(input__q input__timeout)
  ```

  **C implementation:** [agc.proto.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-398)

  Source: [liquid.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-821) · [LMX adapter: audio.lm2:10957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10957) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:10957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10957)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_20bd48464f866837).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_squelch_set_timeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:10957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10957)

- [`audio\dsp\agc_crcf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L4914)

  Unlock agc object, and allow amplitude correction to resume.

  **Call shape [`agc_crcf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L4914):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_unlock(input__q)
  ```

  **C implementation:** [agc.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-209)

  Source: [liquid.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-734) · [LMX adapter: audio.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4839) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4839)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ac92c8c2b6c8b15a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_unlock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4839)

- [`audio\dsp\agc_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L4947)

  Copy object including all internal objects and state

  **Call shape [`agc_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L4947):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_copy(input__q)
  ```

  **C implementation:** [agc.proto.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-92)

  Source: [liquid.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-689) · [LMX adapter: audio.lm2:4940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4940) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4940)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_392c44362f3118b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4940)

- [`audio\dsp\agc_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L29257)

  Create automatic gain control object.

  **Call shape [`agc_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L29257):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_create()
  ```

  **C implementation:** [agc.proto.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-68)

  Source: [liquid.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-686) · [LMX adapter: audio.lm2:29251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29251) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:29251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29251)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_67b76d002ef4dc5b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:29251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29251)

- [`audio\dsp\agc_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5005)

  Destroy object, freeing all internally-allocated memory.

  **Call shape [`agc_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5005):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_destroy(input__q)
  ```

  **C implementation:** [agc.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-105)

  Source: [liquid.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-692) · [LMX adapter: audio.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4998) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4998)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9bd657efed8f0b6b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4998)

- [`audio\dsp\agc_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11056)

  Execute automatic gain control on an single input sample

  **Call shape [`agc_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11056):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_execute(input__q input__x input__y)
  ```

  **C implementation:** [agc.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-148)

  Source: [liquid.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-707) · [LMX adapter: audio.lm2:11046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11046) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11046)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_777e1a4b14159a51).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11046)

- [`audio\dsp\agc_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11089)

  Execute automatic gain control on block of samples pointed to by _x and store the result in the array of the same length _y.

  **Call shape [`agc_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11089):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [agc.proto.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-186)

  Source: [liquid.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-715) · [LMX adapter: audio.lm2:11076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11076) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11076)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9fa00595c4b82095).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11076)

- [`audio\dsp\agc_rrrf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L4958)

  Get the agc object's loop filter bandwidth.

  **Call shape [`agc_rrrf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L4958):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_get_bandwidth(input__q)
  ```

  **C implementation:** [agc.proto.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-222)

  Source: [liquid.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-745) · [LMX adapter: audio.lm2:4951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4951) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4951)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a9973611e945840e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_get_bandwidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4951)

- [`audio\dsp\agc_rrrf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L4965)

  Get the gain value currently being applied to the input signal (linear).

  **Call shape [`agc_rrrf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L4965):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_get_gain(input__q)
  ```

  **C implementation:** [agc.proto.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-294)

  Source: [liquid.h:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-773) · [LMX adapter: audio.lm2:4951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4951) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4951)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8b2a7b291e4d852).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_get_gain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4951)

- [`audio\dsp\agc_rrrf_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L4973)

  Get the agc object's estimated received signal strength indication (RSSI) on the input signal. This is similar to getting the signal level (above), but returns the result in dB rather than on a linear scale.

  **Call shape [`agc_rrrf_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L4973):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_get_rssi(input__q)
  ```

  **C implementation:** [agc.proto.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-272)

  Source: [liquid.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-761) · [LMX adapter: audio.lm2:4951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4951) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4951)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2e0e9f57da12e033).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_get_rssi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4951)

- [`audio\dsp\agc_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L4980)

  Get the output scaling applied to each sample (linear).

  **Call shape [`agc_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L4980):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_get_scale(input__q)
  ```

  **C implementation:** [agc.proto.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-314)

  Source: [liquid.h:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-784) · [LMX adapter: audio.lm2:4951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4951) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4951)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d45d3234ec90860).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4951)

- [`audio\dsp\agc_rrrf_get_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L4987)

  Get the input signal's estimated energy level, relative to unity. The result is a linear value.

  **Call shape [`agc_rrrf_get_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L4987):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_get_signal_level(input__q)
  ```

  **C implementation:** [agc.proto.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-249)

  Source: [liquid.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-748) · [LMX adapter: audio.lm2:4951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4951) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4951)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a423c9fdfcdffed8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_get_signal_level)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4951)

- [`audio\dsp\agc_rrrf_init`](../../docs/core_catalog/bindings/audio.lm2#L11071)

  Estimate signal level and initialize internal gain on an input array.

  **Call shape [`agc_rrrf_init`](../../docs/core_catalog/bindings/audio.lm2#L11071):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_init(input__q input__x input__n)
  ```

  **C implementation:** [agc.proto.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-336)

  Source: [liquid.h:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-794) · [LMX adapter: audio.lm2:11061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11061) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11061)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9af7e08852c96a5a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11061)

- [`audio\dsp\agc_rrrf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L5012)

  Get lock state of agc object

  **Call shape [`agc_rrrf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L5012):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_is_locked(input__q)
  ```

  **C implementation:** [agc.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-216)

  Source: [liquid.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-737) · [LMX adapter: audio.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4998) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4998)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_14695f2f068ee4ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_is_locked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4998)

- [`audio\dsp\agc_rrrf_lock`](../../docs/core_catalog/bindings/audio.lm2#L5021)

  Lock agc object. When locked, the agc object still makes an estimate of the signal level, but the gain setting is fixed and does not change. This is useful for providing coarse input signal level correction and quickly detecting a packet burst but not distorting signals with amplitude variation due to modulation.

  **Call shape [`agc_rrrf_lock`](../../docs/core_catalog/bindings/audio.lm2#L5021):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_lock(input__q)
  ```

  **C implementation:** [agc.proto.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-201)

  Source: [liquid.h:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-726) · [LMX adapter: audio.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4998) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4998)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dc10dcd24e93941d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_lock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4998)

- [`audio\dsp\agc_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5029)

  Print object properties to stdout, including received signal strength indication (RSSI), loop bandwidth, lock status, and squelch status.

  **Call shape [`agc_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5029):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_print(input__q)
  ```

  **C implementation:** [agc.proto.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-114)

  Source: [liquid.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-695) · [LMX adapter: audio.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4998) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4998)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e3dd8ec60d301727).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4998)

- [`audio\dsp\agc_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5038)

  Reset internal state of agc object, including gain estimate, input signal level estimate, lock status, and squelch mode If the squelch mode is disabled, it stays disabled, but all enabled modes (e.g. LIQUID_AGC_SQUELCH_TIMEOUT) resets to just LIQUID_AGC_SQUELCH_ENABLED.

  **Call shape [`agc_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5038):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_reset(input__q)
  ```

  **C implementation:** [agc.proto.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-126)

  Source: [liquid.h:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-700) · [LMX adapter: audio.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4998) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4998)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ccf1e930300b6bb8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4998)

- [`audio\dsp\agc_rrrf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L10978)

  Set loop filter bandwidth: attack/release time.

  **Call shape [`agc_rrrf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L10978):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_set_bandwidth(input__q input__bt)
  ```

  **C implementation:** [agc.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-230)

  Source: [liquid.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-740) · [LMX adapter: audio.lm2:10970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10970) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:10970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10970)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0fe37082d49eda7f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_set_bandwidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:10970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10970)

- [`audio\dsp\agc_rrrf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L10990)

  Set the agc object's internal gain by specifying an explicit linear value.

  **Call shape [`agc_rrrf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L10990):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_set_gain(input__q input__gain)
  ```

  **C implementation:** [agc.proto.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-300)

  Source: [liquid.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-777) · [LMX adapter: audio.lm2:10982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10982) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:10982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10982)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b484c644064579ab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_set_gain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:10982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10982)

- [`audio\dsp\agc_rrrf_set_rssi`](../../docs/core_catalog/bindings/audio.lm2#L11003)

  Set the agc object's estimated received signal strength indication (RSSI) on the input signal by specifying an explicit value in dB.

  **Call shape [`agc_rrrf_set_rssi`](../../docs/core_catalog/bindings/audio.lm2#L11003):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_set_rssi(input__q input__rssi)
  ```

  **C implementation:** [agc.proto.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-278)

  Source: [liquid.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-767) · [LMX adapter: audio.lm2:10994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10994) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:10994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10994)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_32ba7fe768e33f7c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_set_rssi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:10994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10994)

- [`audio\dsp\agc_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L11016)

  Set the agc object's output scaling (linear). Note that this does affect the response of the AGC. _gain : gain to apply to input signal, _gain > 0

  **Call shape [`agc_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L11016):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_set_scale(input__q input__scale)
  ```

  **C implementation:** [agc.proto.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-320)

  Source: [liquid.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-787) · [LMX adapter: audio.lm2:11007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11007) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11007)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f1e84fd68142d9a0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11007)

- [`audio\dsp\agc_rrrf_set_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L11041)

  Set the agc object's estimate of the input signal by specifying an explicit linear value. This is useful for initializing the agc object with a preliminary estimate of the signal level to help gain convergence.

  **Call shape [`agc_rrrf_set_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L11041):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_set_signal_level(input__q input__x2)
  ```

  **C implementation:** [agc.proto.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-255)

  Source: [liquid.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-752) · [LMX adapter: audio.lm2:11032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11032) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11032)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e997616d6cbb8a4f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_set_signal_level)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11032)

- [`audio\dsp\agc_rrrf_squelch_disable`](../../docs/core_catalog/bindings/audio.lm2#L5045)

  Disable squelch mode.

  **Call shape [`agc_rrrf_squelch_disable`](../../docs/core_catalog/bindings/audio.lm2#L5045):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_disable(input__q)
  ```

  **C implementation:** [agc.proto.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-367)

  Source: [liquid.h:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-806) · [LMX adapter: audio.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4998) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4998)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_74970463b67504b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_squelch_disable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4998)

- [`audio\dsp\agc_rrrf_squelch_enable`](../../docs/core_catalog/bindings/audio.lm2#L5052)

  Enable squelch mode.

  **Call shape [`agc_rrrf_squelch_enable`](../../docs/core_catalog/bindings/audio.lm2#L5052):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_enable(input__q)
  ```

  **C implementation:** [agc.proto.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-360)

  Source: [liquid.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-803) · [LMX adapter: audio.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4998) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4998)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d2e18ec32ee035df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_squelch_enable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4998)

- [`audio\dsp\agc_rrrf_squelch_get_status`](../../docs/core_catalog/bindings/audio.lm2#L5059)

  Get squelch status (e.g. LIQUID_AGC_SQUELCH_TIMEOUT)

  **Call shape [`agc_rrrf_squelch_get_status`](../../docs/core_catalog/bindings/audio.lm2#L5059):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_get_status(input__q)
  ```

  **C implementation:** [agc.proto.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-412)

  Source: [liquid.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-830) · [LMX adapter: audio.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4998) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4998)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ad0d7a66bf21d06a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_squelch_get_status)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4998)

- [`audio\dsp\agc_rrrf_squelch_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L4994)

  Get squelch threshold (value in dB)

  **Call shape [`agc_rrrf_squelch_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L4994):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_get_threshold(input__q)
  ```

  **C implementation:** [agc.proto.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-390)

  Source: [liquid.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-818) · [LMX adapter: audio.lm2:4951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4951) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4951)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_11bac9c61c2d598e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_squelch_get_threshold)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4951)

- [`audio\dsp\agc_rrrf_squelch_get_timeout`](../../docs/core_catalog/bindings/audio.lm2#L5084)

  Get squelch timeout (number of samples)

  **Call shape [`agc_rrrf_squelch_get_timeout`](../../docs/core_catalog/bindings/audio.lm2#L5084):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_get_timeout(input__q)
  ```

  **C implementation:** [agc.proto.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-406)

  Source: [liquid.h:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-827) · [LMX adapter: audio.lm2:5077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5077) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5077)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1a6bc5958137d657).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_squelch_get_timeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5077)

- [`audio\dsp\agc_rrrf_squelch_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L5066)

  Return flag indicating if squelch is enabled or not.

  **Call shape [`agc_rrrf_squelch_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L5066):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_is_enabled(input__q)
  ```

  **C implementation:** [agc.proto.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-374)

  Source: [liquid.h:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-809) · [LMX adapter: audio.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4998) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4998)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c14ddc5668e61563).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_squelch_is_enabled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4998)

- [`audio\dsp\agc_rrrf_squelch_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L11028)

  Set threshold for enabling/disabling squelch.

  **Call shape [`agc_rrrf_squelch_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L11028):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_set_threshold(input__q input__thresh)
  ```

  **C implementation:** [agc.proto.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-382)

  Source: [liquid.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-812) · [LMX adapter: audio.lm2:11020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11020) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11020)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_50ad8a0705f6f857).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_squelch_set_threshold)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11020)

- [`audio\dsp\agc_rrrf_squelch_set_timeout`](../../docs/core_catalog/bindings/audio.lm2#L11102)

  Set timeout before enabling squelch.

  **Call shape [`agc_rrrf_squelch_set_timeout`](../../docs/core_catalog/bindings/audio.lm2#L11102):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_set_timeout(input__q input__timeout)
  ```

  **C implementation:** [agc.proto.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-398)

  Source: [liquid.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-821) · [LMX adapter: audio.lm2:11094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11094) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11094)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1634f84769b59f14).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_squelch_set_timeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11094)

- [`audio\dsp\agc_rrrf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L5073)

  Unlock agc object, and allow amplitude correction to resume.

  **Call shape [`agc_rrrf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L5073):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_unlock(input__q)
  ```

  **C implementation:** [agc.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-209)

  Source: [liquid.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-734) · [LMX adapter: audio.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4998) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4998)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0daa6ddfafebe3e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_unlock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4998)

<a id="family-dsp-compand"></a>
### μ-law compression and expansion

| Arguments | Meaning and use |
| --- | --- |
| `_x`, `_y` | Input value and complex-result destination; real-valued forms return the result by value. |
| `_mu` | Compander parameter μ controlling compression/expansion nonlinearity. |

- [`audio\dsp\compress_cf_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L17654)

  **Call shape [`compress_cf_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L17654):**

  ```lm2
  audio\dsp\liquid_dsp\compress_cf_mulaw(input__x input__mu input__y)
  ```

  **C implementation:** [compand.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fcompand.c&lang=en#line-59)

  Source: [liquid.h:10408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10408) · [LMX adapter: audio.lm2:17645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17645)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2410bc30ed192fc0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10408 (liquid_dsp: compress_cf_mulaw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10408) · [LMX adapter: audio.lm2:17645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17645)

- [`audio\dsp\compress_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L9007)

  MODULE : quantization

  **Call shape [`compress_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L9007):**

  ```lm2
  audio\dsp\liquid_dsp\compress_mulaw(input__x input__mu)
  ```

  <a id="worked-capi_bf76420926511032"></a>
  **LMX example · `compress_mulaw`**

  Measure how far the result of `compress_mulaw` lies from `reference`.

  ```lm2
  float: observed := audio\dsp\liquid_dsp\compress_mulaw(_x _mu)
  float: difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [compand.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fcompand.c&lang=en#line-35)

  Source: [liquid.h:10401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10401) · [LMX adapter: audio.lm2:8999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8999) · [liquid.h:10405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10405) · [LMX adapter: audio.lm2:8999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8999)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bf76420926511032).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10405 (liquid_dsp: compress_mulaw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10405) · [LMX adapter: audio.lm2:8999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8999)

- [`audio\dsp\expand_cf_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L17667)

  **Call shape [`expand_cf_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L17667):**

  ```lm2
  audio\dsp\liquid_dsp\expand_cf_mulaw(input__y input__mu input__x)
  ```

  **C implementation:** [compand.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fcompand.c&lang=en#line-69)

  Source: [liquid.h:10409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10409) · [LMX adapter: audio.lm2:17658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17658)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6142dbba148af47c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10409 (liquid_dsp: expand_cf_mulaw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10409) · [LMX adapter: audio.lm2:17658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17658)

- [`audio\dsp\expand_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L9013)

  **Call shape [`expand_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L9013):**

  ```lm2
  audio\dsp\liquid_dsp\expand_mulaw(input__x input__mu)
  ```

  **C implementation:** [compand.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fcompand.c&lang=en#line-47)

  Source: [liquid.h:10406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10406) · [LMX adapter: audio.lm2:8999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8999)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5067ee5f67e17c2d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10406 (liquid_dsp: expand_mulaw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10406) · [LMX adapter: audio.lm2:8999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8999)

<a id="family-dsp-polynomial"></a>
### Polynomials

| Arguments | Meaning and use |
| --- | --- |
| `_n`, `_m`, `_k` | Number of factors used to construct the polynomial. For `(1+x)^_m(1−x)^_k`, degree is `_m+_k`. |
| `_r`, `_a`, `_b` | Roots or coefficients of factors `x×_b[i]−_a[i]`. |
| `_p` | Output coefficients in ascending powers; their count is one greater than the polynomial degree. |

- [`audio\dsp\poly_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L26671)

  Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n (coefficients has length n+1)

  **Call shape [`poly_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L26671):**

  ```lm2
  audio\dsp\liquid_dsp\poly_expandbinomial(input__n input__p)
  ```

  <a id="worked-capi_65c9d73b858c37f4"></a>
  **LMX example · `poly_expandbinomial`**

  Compare the result of `poly_expandbinomial` with a reference value `expected` of the same type.

  ```lm2
  int: observed := audio\dsp\liquid_dsp\poly_expandbinomial(_n _p)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [poly.expand.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-37)

  Source: [liquid.h:8065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8065) · [LMX adapter: audio.lm2:26662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26662) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:26662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26662)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_65c9d73b858c37f4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8156 (liquid_dsp: poly_expandbinomial)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:26662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26662)

- [`audio\dsp\poly_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L27743)

  Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n=m+k (array is length n+1)

  **Call shape [`poly_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L27743):**

  ```lm2
  audio\dsp\liquid_dsp\poly_expandbinomial_pm(input__m input__k input__p)
  ```

  **C implementation:** [poly.expand.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-66)

  Source: [liquid.h:8075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8075) · [LMX adapter: audio.lm2:27732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27732) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:27732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27732)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cf31fcc409ae8deb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8156 (liquid_dsp: poly_expandbinomial_pm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:27732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27732)

- [`audio\dsp\poly_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L19971)

  Perform root expansion on the polynomial \( P_n(x) = (x-r[0]) (x-r[1]) ... (x-r[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) where \( r[0],r[1],...,r[n-1]\) are the roots of \( P_n(x) \). NOTE: _p has order _n (array is length _n+1)

  **Call shape [`poly_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L19971):**

  ```lm2
  audio\dsp\liquid_dsp\poly_expandroots(input__r input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-152)

  Source: [liquid.h:8087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8087) · [LMX adapter: audio.lm2:19959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19959) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:19959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19959)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2912f5c7a38aea1d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8156 (liquid_dsp: poly_expandroots)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:19959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19959)

- [`audio\dsp\poly_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L19876)

  Perform root expansion on the polynomial \( P_n(x) = (xb[0]-a[0]) (xb[1]-a[1])...(xb[n-1]-a[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) NOTE: _p has order _n (array is length _n+1)

  **Call shape [`poly_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L19876):**

  ```lm2
  audio\dsp\liquid_dsp\poly_expandroots2(input__a input__b input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-189)

  Source: [liquid.h:8100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8100) · [LMX adapter: audio.lm2:19863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19863) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:19863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19863)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9aeb8e442ba028e8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8156 (liquid_dsp: poly_expandroots2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:19863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19863)

- [`audio\dsp\polyc_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L26953)

  Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n (coefficients has length n+1)

  **Call shape [`polyc_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L26953):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_expandbinomial(input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-37)

  Source: [liquid.h:8065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8065) · [LMX adapter: audio.lm2:26944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26944) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:26944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26944)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8c49fca7860a932c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8164 (liquid_dsp: polyc_expandbinomial)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:26944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26944)

- [`audio\dsp\polyc_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L27877)

  Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n=m+k (array is length n+1)

  **Call shape [`polyc_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L27877):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_expandbinomial_pm(input__m input__k input__p)
  ```

  **C implementation:** [poly.expand.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-66)

  Source: [liquid.h:8075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8075) · [LMX adapter: audio.lm2:27866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27866) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:27866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27866)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3b74d266d1865e67).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8164 (liquid_dsp: polyc_expandbinomial_pm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:27866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27866)

- [`audio\dsp\polyc_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L21772)

  Perform root expansion on the polynomial \( P_n(x) = (x-r[0]) (x-r[1]) ... (x-r[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) where \( r[0],r[1],...,r[n-1]\) are the roots of \( P_n(x) \). NOTE: _p has order _n (array is length _n+1)

  **Call shape [`polyc_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L21772):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_expandroots(input__r input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-152)

  Source: [liquid.h:8087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8087) · [LMX adapter: audio.lm2:21760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21760) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:21760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21760)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3202440e92879b4c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8164 (liquid_dsp: polyc_expandroots)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:21760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21760)

- [`audio\dsp\polyc_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L21682)

  Perform root expansion on the polynomial \( P_n(x) = (xb[0]-a[0]) (xb[1]-a[1])...(xb[n-1]-a[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) NOTE: _p has order _n (array is length _n+1)

  **Call shape [`polyc_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L21682):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_expandroots2(input__a input__b input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-189)

  Source: [liquid.h:8100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8100) · [LMX adapter: audio.lm2:21669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21669) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:21669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21669)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_46f522c4d41695c9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8164 (liquid_dsp: polyc_expandroots2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:21669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21669)

- [`audio\dsp\polycf_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L26967)

  Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n (coefficients has length n+1)

  **Call shape [`polycf_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L26967):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_expandbinomial(input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-37)

  Source: [liquid.h:8065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8065) · [LMX adapter: audio.lm2:26958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26958) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:26958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26958)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3833e64c650c9ba2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8168 (liquid_dsp: polycf_expandbinomial)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:26958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26958)

- [`audio\dsp\polycf_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L27893)

  Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n=m+k (array is length n+1)

  **Call shape [`polycf_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L27893):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_expandbinomial_pm(input__m input__k input__p)
  ```

  **C implementation:** [poly.expand.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-66)

  Source: [liquid.h:8075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8075) · [LMX adapter: audio.lm2:27882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27882) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:27882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27882)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d9cf475e4b6015cb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8168 (liquid_dsp: polycf_expandbinomial_pm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:27882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27882)

- [`audio\dsp\polycf_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L22806)

  Perform root expansion on the polynomial \( P_n(x) = (x-r[0]) (x-r[1]) ... (x-r[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) where \( r[0],r[1],...,r[n-1]\) are the roots of \( P_n(x) \). NOTE: _p has order _n (array is length _n+1)

  **Call shape [`polycf_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L22806):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_expandroots(input__r input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-152)

  Source: [liquid.h:8087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8087) · [LMX adapter: audio.lm2:22794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22794) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:22794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22794)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c0d20a0fecb7d73b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8168 (liquid_dsp: polycf_expandroots)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:22794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22794)

- [`audio\dsp\polycf_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L22373)

  Perform root expansion on the polynomial \( P_n(x) = (xb[0]-a[0]) (xb[1]-a[1])...(xb[n-1]-a[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) NOTE: _p has order _n (array is length _n+1)

  **Call shape [`polycf_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L22373):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_expandroots2(input__a input__b input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-189)

  Source: [liquid.h:8100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8100) · [LMX adapter: audio.lm2:22360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22360) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:22360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22360)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_59d942ac2f4f6003).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8168 (liquid_dsp: polycf_expandroots2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:22360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22360)

- [`audio\dsp\polyf_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L26685)

  Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n (coefficients has length n+1)

  **Call shape [`polyf_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L26685):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_expandbinomial(input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-37)

  Source: [liquid.h:8065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8065) · [LMX adapter: audio.lm2:26676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26676) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:26676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26676)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d1d5b5ac77b5e85c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8160 (liquid_dsp: polyf_expandbinomial)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:26676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26676)

- [`audio\dsp\polyf_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L27759)

  Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n=m+k (array is length n+1)

  **Call shape [`polyf_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L27759):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_expandbinomial_pm(input__m input__k input__p)
  ```

  **C implementation:** [poly.expand.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-66)

  Source: [liquid.h:8075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8075) · [LMX adapter: audio.lm2:27748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27748) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:27748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27748)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b889dc0fa3eae69a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8160 (liquid_dsp: polyf_expandbinomial_pm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:27748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27748)

- [`audio\dsp\polyf_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L20933)

  Perform root expansion on the polynomial \( P_n(x) = (x-r[0]) (x-r[1]) ... (x-r[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) where \( r[0],r[1],...,r[n-1]\) are the roots of \( P_n(x) \). NOTE: _p has order _n (array is length _n+1)

  **Call shape [`polyf_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L20933):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_expandroots(input__r input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-152)

  Source: [liquid.h:8087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8087) · [LMX adapter: audio.lm2:20921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20921) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:20921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20921)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5dd83397f7fa8c02).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8160 (liquid_dsp: polyf_expandroots)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:20921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20921)

- [`audio\dsp\polyf_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L20523)

  Perform root expansion on the polynomial \( P_n(x) = (xb[0]-a[0]) (xb[1]-a[1])...(xb[n-1]-a[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) NOTE: _p has order _n (array is length _n+1)

  **Call shape [`polyf_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L20523):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_expandroots2(input__a input__b input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-189)

  Source: [liquid.h:8100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8100) · [LMX adapter: audio.lm2:20510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20510) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:20510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20510)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dc05b6d59a6e1fde).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8160 (liquid_dsp: polyf_expandroots2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:20510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20510)

<a id="family-dsp-smatrix"></a>
### Sparse matrices

**Arguments:** `_q` — Processing object with current settings and history; `copy` takes the original object, `reset` resets its state.

- [`audio\dsp\smatrixb_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L31368)

  Print sparse matrix in expanded form to stdout

  **Call shape [`smatrixb_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L31368):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_print_expanded(input__q)
  ```

  <a id="worked-capi_6196b710f0dd35ce"></a>
  **LMX example · `smatrixb_print_expanded`**

  Compare the result of `smatrixb_print_expanded` with a reference value `expected` of the same type.

  ```lm2
  int: observed := audio\dsp\liquid_dsp\smatrixb_print_expanded(_q)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [smatrix.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-221)

  Source: [liquid.h:8617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8617) · [LMX adapter: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31337) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31337)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6196b710f0dd35ce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8699 (liquid_dsp: smatrixb_print_expanded)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31337)

- [`audio\dsp\smatrixf_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L31434)

  Print sparse matrix in expanded form to stdout

  **Call shape [`smatrixf_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L31434):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_print_expanded(input__q)
  ```

  **C implementation:** [smatrix.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-221)

  Source: [liquid.h:8617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8617) · [LMX adapter: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31403) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31403)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cd854f18266a9ebf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8700 (liquid_dsp: smatrixf_print_expanded)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31403)

- [`audio\dsp\smatrixi_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L31500)

  Print sparse matrix in expanded form to stdout

  **Call shape [`smatrixi_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L31500):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_print_expanded(input__q)
  ```

  **C implementation:** [smatrix.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-221)

  Source: [liquid.h:8617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8617) · [LMX adapter: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31469) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31469)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c0c1be50d5c8e567).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8701 (liquid_dsp: smatrixi_print_expanded)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31469)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
