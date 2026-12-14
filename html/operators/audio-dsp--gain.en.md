# Gain and automatic gain control

Gain and automatic gain control — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

AGC estimates the input level and adjusts gain. Set its response parameters before supplying samples or blocks. Level estimates, squelch state and current gain can be read from the same object.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4720) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio\dsp\agc_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L4881)

  Copy object including all internal objects and state

  **Call shape [`agc_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L4881):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_copy(input__q)
  ```

  **C implementation:** [agc.proto.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-92)

  Source: [liquid.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-689) · [LMX adapter: audio.lm2:4874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4874) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4874)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9ca5f54760385aab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4874)

- [`audio\dsp\agc_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L27416)

  Create automatic gain control object.

  **Call shape [`agc_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L27416):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_create()
  ```

  **C implementation:** [agc.proto.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-68)

  Source: [liquid.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-686) · [LMX adapter: audio.lm2:27410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27410) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:27410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27410)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_40b8c998b630a923).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:27410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27410)

- [`audio\dsp\agc_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4939)

  Destroy object, freeing all internally-allocated memory.

  **Call shape [`agc_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4939):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_destroy(input__q)
  ```

  **C implementation:** [agc.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-105)

  Source: [liquid.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-692) · [LMX adapter: audio.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4932) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4932)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_11e6ab65d53b29ff).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4932)

- [`audio\dsp\agc_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9762)

  Execute automatic gain control on an single input sample

  **Call shape [`agc_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9762):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_execute(input__q input__x input__y)
  ```

  **C implementation:** [agc.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-148)

  Source: [liquid.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-707) · [LMX adapter: audio.lm2:9752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9752) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:9752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9752)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_85e6fd8b2f54beaf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:9752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9752)

- [`audio\dsp\agc_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9795)

  Execute automatic gain control on block of samples pointed to by _x and store the result in the array of the same length _y.

  **Call shape [`agc_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9795):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [agc.proto.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-186)

  Source: [liquid.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-715) · [LMX adapter: audio.lm2:9782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9782) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:9782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9782)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9a05cad31cc69bc2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:9782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9782)

- [`audio\dsp\agc_crcf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L4892)

  Get the agc object's loop filter bandwidth.

  **Call shape [`agc_crcf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L4892):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_get_bandwidth(input__q)
  ```

  <a id="worked-capi_df1fb95fb188e1e6"></a>
  **LMX example · `agc_crcf_get_bandwidth`**

  Measure how far the result of `agc_crcf_get_bandwidth` lies from `reference`.

  ```lm2
  float:
      observed := audio\dsp\liquid_dsp\agc_crcf_get_bandwidth(_q)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [agc.proto.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-222)

  Source: [liquid.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-745) · [LMX adapter: audio.lm2:4885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4885) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4885)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_df1fb95fb188e1e6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_get_bandwidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4885)

- [`audio\dsp\agc_crcf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L4899)

  Get the gain value currently being applied to the input signal (linear).

  **Call shape [`agc_crcf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L4899):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_get_gain(input__q)
  ```

  **C implementation:** [agc.proto.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-294)

  Source: [liquid.h:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-773) · [LMX adapter: audio.lm2:4885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4885) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4885)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5f768fc4ff0ebaec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_get_gain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4885)

- [`audio\dsp\agc_crcf_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L4907)

  Get the agc object's estimated received signal strength indication (RSSI) on the input signal. This is similar to getting the signal level (above), but returns the result in dB rather than on a linear scale.

  **Call shape [`agc_crcf_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L4907):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_get_rssi(input__q)
  ```

  **C implementation:** [agc.proto.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-272)

  Source: [liquid.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-761) · [LMX adapter: audio.lm2:4885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4885) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4885)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8997eba977e187f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_get_rssi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4885)

- [`audio\dsp\agc_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L4914)

  Get the output scaling applied to each sample (linear).

  **Call shape [`agc_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L4914):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_get_scale(input__q)
  ```

  **C implementation:** [agc.proto.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-314)

  Source: [liquid.h:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-784) · [LMX adapter: audio.lm2:4885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4885) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4885)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c1f9906791e0610c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4885)

- [`audio\dsp\agc_crcf_get_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L4921)

  Get the input signal's estimated energy level, relative to unity. The result is a linear value.

  **Call shape [`agc_crcf_get_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L4921):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_get_signal_level(input__q)
  ```

  **C implementation:** [agc.proto.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-249)

  Source: [liquid.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-748) · [LMX adapter: audio.lm2:4885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4885) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4885)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_27f309d936d2560d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_get_signal_level)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4885)

- [`audio\dsp\agc_crcf_init`](../../docs/core_catalog/bindings/audio.lm2#L9777)

  Estimate signal level and initialize internal gain on an input array.

  **Call shape [`agc_crcf_init`](../../docs/core_catalog/bindings/audio.lm2#L9777):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_init(input__q input__x input__n)
  ```

  **C implementation:** [agc.proto.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-336)

  Source: [liquid.h:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-794) · [LMX adapter: audio.lm2:9767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9767) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:9767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9767)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2c15cd95a849daef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:9767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9767)

- [`audio\dsp\agc_crcf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L4946)

  Get lock state of agc object

  **Call shape [`agc_crcf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L4946):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_is_locked(input__q)
  ```

  **C implementation:** [agc.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-216)

  Source: [liquid.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-737) · [LMX adapter: audio.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4932) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4932)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bb1c2ddb97c57bc3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_is_locked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4932)

- [`audio\dsp\agc_crcf_lock`](../../docs/core_catalog/bindings/audio.lm2#L4955)

  Lock agc object. When locked, the agc object still makes an estimate of the signal level, but the gain setting is fixed and does not change. This is useful for providing coarse input signal level correction and quickly detecting a packet burst but not distorting signals with amplitude variation due to modulation.

  **Call shape [`agc_crcf_lock`](../../docs/core_catalog/bindings/audio.lm2#L4955):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_lock(input__q)
  ```

  **C implementation:** [agc.proto.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-201)

  Source: [liquid.h:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-726) · [LMX adapter: audio.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4932) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4932)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f5f2124a74db8a01).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_lock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4932)

- [`audio\dsp\agc_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L4963)

  Print object properties to stdout, including received signal strength indication (RSSI), loop bandwidth, lock status, and squelch status.

  **Call shape [`agc_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L4963):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_print(input__q)
  ```

  **C implementation:** [agc.proto.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-114)

  Source: [liquid.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-695) · [LMX adapter: audio.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4932) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4932)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_86bdfebf23e2c25c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4932)

- [`audio\dsp\agc_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L4972)

  Reset internal state of agc object, including gain estimate, input signal level estimate, lock status, and squelch mode If the squelch mode is disabled, it stays disabled, but all enabled modes (e.g. LIQUID_AGC_SQUELCH_TIMEOUT) resets to just LIQUID_AGC_SQUELCH_ENABLED.

  **Call shape [`agc_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L4972):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_reset(input__q)
  ```

  **C implementation:** [agc.proto.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-126)

  Source: [liquid.h:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-700) · [LMX adapter: audio.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4932) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4932)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5ec3c20db2188275).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4932)

- [`audio\dsp\agc_crcf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L9684)

  Set loop filter bandwidth: attack/release time.

  **Call shape [`agc_crcf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L9684):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_set_bandwidth(input__q input__bt)
  ```

  **C implementation:** [agc.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-230)

  Source: [liquid.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-740) · [LMX adapter: audio.lm2:9676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9676) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:9676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9676)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_01ebd02dde14d98b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_set_bandwidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:9676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9676)

- [`audio\dsp\agc_crcf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L9696)

  Set the agc object's internal gain by specifying an explicit linear value.

  **Call shape [`agc_crcf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L9696):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_set_gain(input__q input__gain)
  ```

  **C implementation:** [agc.proto.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-300)

  Source: [liquid.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-777) · [LMX adapter: audio.lm2:9688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9688) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:9688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9688)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8e3603bfc0069e58).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_set_gain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:9688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9688)

- [`audio\dsp\agc_crcf_set_rssi`](../../docs/core_catalog/bindings/audio.lm2#L9709)

  Set the agc object's estimated received signal strength indication (RSSI) on the input signal by specifying an explicit value in dB.

  **Call shape [`agc_crcf_set_rssi`](../../docs/core_catalog/bindings/audio.lm2#L9709):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_set_rssi(input__q input__rssi)
  ```

  **C implementation:** [agc.proto.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-278)

  Source: [liquid.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-767) · [LMX adapter: audio.lm2:9700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9700) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:9700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9700)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_20f7f6ede1f05376).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_set_rssi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:9700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9700)

- [`audio\dsp\agc_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L9722)

  Set the agc object's output scaling (linear). Note that this does affect the response of the AGC. _gain : gain to apply to input signal, _gain > 0

  **Call shape [`agc_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L9722):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_set_scale(input__q input__scale)
  ```

  **C implementation:** [agc.proto.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-320)

  Source: [liquid.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-787) · [LMX adapter: audio.lm2:9713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9713) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:9713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9713)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5adbf072f03bc616).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:9713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9713)

- [`audio\dsp\agc_crcf_set_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L9747)

  Set the agc object's estimate of the input signal by specifying an explicit linear value. This is useful for initializing the agc object with a preliminary estimate of the signal level to help gain convergence.

  **Call shape [`agc_crcf_set_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L9747):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_set_signal_level(input__q input__x2)
  ```

  **C implementation:** [agc.proto.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-255)

  Source: [liquid.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-752) · [LMX adapter: audio.lm2:9738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9738) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:9738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9738)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c43d94fced8c2486).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_set_signal_level)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:9738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9738)

- [`audio\dsp\agc_crcf_squelch_disable`](../../docs/core_catalog/bindings/audio.lm2#L4979)

  Disable squelch mode.

  **Call shape [`agc_crcf_squelch_disable`](../../docs/core_catalog/bindings/audio.lm2#L4979):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_disable(input__q)
  ```

  **C implementation:** [agc.proto.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-367)

  Source: [liquid.h:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-806) · [LMX adapter: audio.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4932) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4932)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_063c2255aa873812).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_squelch_disable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4932)

- [`audio\dsp\agc_crcf_squelch_enable`](../../docs/core_catalog/bindings/audio.lm2#L4986)

  Enable squelch mode.

  **Call shape [`agc_crcf_squelch_enable`](../../docs/core_catalog/bindings/audio.lm2#L4986):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_enable(input__q)
  ```

  **C implementation:** [agc.proto.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-360)

  Source: [liquid.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-803) · [LMX adapter: audio.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4932) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4932)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3e0ef05e99043dfe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_squelch_enable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4932)

- [`audio\dsp\agc_crcf_squelch_get_status`](../../docs/core_catalog/bindings/audio.lm2#L4993)

  Get squelch status (e.g. LIQUID_AGC_SQUELCH_TIMEOUT)

  **Call shape [`agc_crcf_squelch_get_status`](../../docs/core_catalog/bindings/audio.lm2#L4993):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_get_status(input__q)
  ```

  **C implementation:** [agc.proto.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-412)

  Source: [liquid.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-830) · [LMX adapter: audio.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4932) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4932)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_96a39eb96a164f91).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_squelch_get_status)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4932)

- [`audio\dsp\agc_crcf_squelch_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L4928)

  Get squelch threshold (value in dB)

  **Call shape [`agc_crcf_squelch_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L4928):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_get_threshold(input__q)
  ```

  **C implementation:** [agc.proto.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-390)

  Source: [liquid.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-818) · [LMX adapter: audio.lm2:4885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4885) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4885)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a3b9d64fe31821b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_squelch_get_threshold)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4885)

- [`audio\dsp\agc_crcf_squelch_get_timeout`](../../docs/core_catalog/bindings/audio.lm2#L5018)

  Get squelch timeout (number of samples)

  **Call shape [`agc_crcf_squelch_get_timeout`](../../docs/core_catalog/bindings/audio.lm2#L5018):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_get_timeout(input__q)
  ```

  **C implementation:** [agc.proto.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-406)

  Source: [liquid.h:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-827) · [LMX adapter: audio.lm2:5011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5011) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:5011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5011)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ef1fd705c3d6ff35).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_squelch_get_timeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:5011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5011)

- [`audio\dsp\agc_crcf_squelch_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L5000)

  Return flag indicating if squelch is enabled or not.

  **Call shape [`agc_crcf_squelch_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L5000):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_is_enabled(input__q)
  ```

  **C implementation:** [agc.proto.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-374)

  Source: [liquid.h:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-809) · [LMX adapter: audio.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4932) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4932)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ee2544981259552e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_squelch_is_enabled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4932)

- [`audio\dsp\agc_crcf_squelch_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L9734)

  Set threshold for enabling/disabling squelch.

  **Call shape [`agc_crcf_squelch_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L9734):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_set_threshold(input__q input__thresh)
  ```

  **C implementation:** [agc.proto.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-382)

  Source: [liquid.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-812) · [LMX adapter: audio.lm2:9726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9726) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:9726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9726)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1e5ba5ce25e252e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_squelch_set_threshold)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:9726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9726)

- [`audio\dsp\agc_crcf_squelch_set_timeout`](../../docs/core_catalog/bindings/audio.lm2#L9808)

  Set timeout before enabling squelch.

  **Call shape [`agc_crcf_squelch_set_timeout`](../../docs/core_catalog/bindings/audio.lm2#L9808):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_set_timeout(input__q input__timeout)
  ```

  **C implementation:** [agc.proto.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-398)

  Source: [liquid.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-821) · [LMX adapter: audio.lm2:9800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9800) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:9800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9800)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_20bd48464f866837).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_squelch_set_timeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:9800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9800)

- [`audio\dsp\agc_crcf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L5007)

  Unlock agc object, and allow amplitude correction to resume.

  **Call shape [`agc_crcf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L5007):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_unlock(input__q)
  ```

  **C implementation:** [agc.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-209)

  Source: [liquid.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-734) · [LMX adapter: audio.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4932) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4932)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ac92c8c2b6c8b15a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_unlock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4932)

- [`audio\dsp\agc_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5030)

  Copy object including all internal objects and state

  **Call shape [`agc_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5030):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_copy(input__q)
  ```

  **C implementation:** [agc.proto.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-92)

  Source: [liquid.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-689) · [LMX adapter: audio.lm2:5023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5023) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5023)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_392c44362f3118b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5023)

- [`audio\dsp\agc_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L27425)

  Create automatic gain control object.

  **Call shape [`agc_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L27425):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_create()
  ```

  **C implementation:** [agc.proto.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-68)

  Source: [liquid.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-686) · [LMX adapter: audio.lm2:27419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27419) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:27419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27419)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_67b76d002ef4dc5b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:27419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27419)

- [`audio\dsp\agc_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5088)

  Destroy object, freeing all internally-allocated memory.

  **Call shape [`agc_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5088):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_destroy(input__q)
  ```

  **C implementation:** [agc.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-105)

  Source: [liquid.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-692) · [LMX adapter: audio.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5081) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5081)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9bd657efed8f0b6b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5081)

- [`audio\dsp\agc_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9899)

  Execute automatic gain control on an single input sample

  **Call shape [`agc_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9899):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_execute(input__q input__x input__y)
  ```

  **C implementation:** [agc.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-148)

  Source: [liquid.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-707) · [LMX adapter: audio.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9889) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9889)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_777e1a4b14159a51).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9889)

- [`audio\dsp\agc_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9932)

  Execute automatic gain control on block of samples pointed to by _x and store the result in the array of the same length _y.

  **Call shape [`agc_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9932):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [agc.proto.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-186)

  Source: [liquid.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-715) · [LMX adapter: audio.lm2:9919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9919) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:9919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9919)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9fa00595c4b82095).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:9919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9919)

- [`audio\dsp\agc_rrrf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L5041)

  Get the agc object's loop filter bandwidth.

  **Call shape [`agc_rrrf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L5041):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_get_bandwidth(input__q)
  ```

  **C implementation:** [agc.proto.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-222)

  Source: [liquid.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-745) · [LMX adapter: audio.lm2:5034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5034) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5034)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a9973611e945840e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_get_bandwidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5034)

- [`audio\dsp\agc_rrrf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L5048)

  Get the gain value currently being applied to the input signal (linear).

  **Call shape [`agc_rrrf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L5048):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_get_gain(input__q)
  ```

  **C implementation:** [agc.proto.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-294)

  Source: [liquid.h:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-773) · [LMX adapter: audio.lm2:5034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5034) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5034)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8b2a7b291e4d852).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_get_gain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5034)

- [`audio\dsp\agc_rrrf_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L5056)

  Get the agc object's estimated received signal strength indication (RSSI) on the input signal. This is similar to getting the signal level (above), but returns the result in dB rather than on a linear scale.

  **Call shape [`agc_rrrf_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L5056):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_get_rssi(input__q)
  ```

  **C implementation:** [agc.proto.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-272)

  Source: [liquid.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-761) · [LMX adapter: audio.lm2:5034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5034) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5034)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2e0e9f57da12e033).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_get_rssi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5034)

- [`audio\dsp\agc_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L5063)

  Get the output scaling applied to each sample (linear).

  **Call shape [`agc_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L5063):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_get_scale(input__q)
  ```

  **C implementation:** [agc.proto.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-314)

  Source: [liquid.h:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-784) · [LMX adapter: audio.lm2:5034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5034) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5034)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d45d3234ec90860).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5034)

- [`audio\dsp\agc_rrrf_get_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L5070)

  Get the input signal's estimated energy level, relative to unity. The result is a linear value.

  **Call shape [`agc_rrrf_get_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L5070):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_get_signal_level(input__q)
  ```

  **C implementation:** [agc.proto.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-249)

  Source: [liquid.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-748) · [LMX adapter: audio.lm2:5034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5034) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5034)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a423c9fdfcdffed8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_get_signal_level)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5034)

- [`audio\dsp\agc_rrrf_init`](../../docs/core_catalog/bindings/audio.lm2#L9914)

  Estimate signal level and initialize internal gain on an input array.

  **Call shape [`agc_rrrf_init`](../../docs/core_catalog/bindings/audio.lm2#L9914):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_init(input__q input__x input__n)
  ```

  **C implementation:** [agc.proto.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-336)

  Source: [liquid.h:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-794) · [LMX adapter: audio.lm2:9904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9904) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:9904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9904)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9af7e08852c96a5a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:9904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9904)

- [`audio\dsp\agc_rrrf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L5095)

  Get lock state of agc object

  **Call shape [`agc_rrrf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L5095):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_is_locked(input__q)
  ```

  **C implementation:** [agc.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-216)

  Source: [liquid.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-737) · [LMX adapter: audio.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5081) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5081)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_14695f2f068ee4ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_is_locked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5081)

- [`audio\dsp\agc_rrrf_lock`](../../docs/core_catalog/bindings/audio.lm2#L5104)

  Lock agc object. When locked, the agc object still makes an estimate of the signal level, but the gain setting is fixed and does not change. This is useful for providing coarse input signal level correction and quickly detecting a packet burst but not distorting signals with amplitude variation due to modulation.

  **Call shape [`agc_rrrf_lock`](../../docs/core_catalog/bindings/audio.lm2#L5104):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_lock(input__q)
  ```

  **C implementation:** [agc.proto.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-201)

  Source: [liquid.h:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-726) · [LMX adapter: audio.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5081) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5081)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dc10dcd24e93941d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_lock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5081)

- [`audio\dsp\agc_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5112)

  Print object properties to stdout, including received signal strength indication (RSSI), loop bandwidth, lock status, and squelch status.

  **Call shape [`agc_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5112):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_print(input__q)
  ```

  **C implementation:** [agc.proto.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-114)

  Source: [liquid.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-695) · [LMX adapter: audio.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5081) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5081)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e3dd8ec60d301727).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5081)

- [`audio\dsp\agc_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5121)

  Reset internal state of agc object, including gain estimate, input signal level estimate, lock status, and squelch mode If the squelch mode is disabled, it stays disabled, but all enabled modes (e.g. LIQUID_AGC_SQUELCH_TIMEOUT) resets to just LIQUID_AGC_SQUELCH_ENABLED.

  **Call shape [`agc_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5121):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_reset(input__q)
  ```

  **C implementation:** [agc.proto.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-126)

  Source: [liquid.h:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-700) · [LMX adapter: audio.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5081) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5081)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ccf1e930300b6bb8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5081)

- [`audio\dsp\agc_rrrf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L9821)

  Set loop filter bandwidth: attack/release time.

  **Call shape [`agc_rrrf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L9821):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_set_bandwidth(input__q input__bt)
  ```

  **C implementation:** [agc.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-230)

  Source: [liquid.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-740) · [LMX adapter: audio.lm2:9813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9813) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:9813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9813)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0fe37082d49eda7f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_set_bandwidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:9813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9813)

- [`audio\dsp\agc_rrrf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L9833)

  Set the agc object's internal gain by specifying an explicit linear value.

  **Call shape [`agc_rrrf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L9833):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_set_gain(input__q input__gain)
  ```

  **C implementation:** [agc.proto.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-300)

  Source: [liquid.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-777) · [LMX adapter: audio.lm2:9825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9825) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:9825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9825)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b484c644064579ab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_set_gain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:9825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9825)

- [`audio\dsp\agc_rrrf_set_rssi`](../../docs/core_catalog/bindings/audio.lm2#L9846)

  Set the agc object's estimated received signal strength indication (RSSI) on the input signal by specifying an explicit value in dB.

  **Call shape [`agc_rrrf_set_rssi`](../../docs/core_catalog/bindings/audio.lm2#L9846):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_set_rssi(input__q input__rssi)
  ```

  **C implementation:** [agc.proto.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-278)

  Source: [liquid.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-767) · [LMX adapter: audio.lm2:9837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9837) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:9837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9837)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_32ba7fe768e33f7c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_set_rssi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:9837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9837)

- [`audio\dsp\agc_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L9859)

  Set the agc object's output scaling (linear). Note that this does affect the response of the AGC. _gain : gain to apply to input signal, _gain > 0

  **Call shape [`agc_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L9859):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_set_scale(input__q input__scale)
  ```

  **C implementation:** [agc.proto.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-320)

  Source: [liquid.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-787) · [LMX adapter: audio.lm2:9850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9850) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:9850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9850)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f1e84fd68142d9a0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:9850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9850)

- [`audio\dsp\agc_rrrf_set_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L9884)

  Set the agc object's estimate of the input signal by specifying an explicit linear value. This is useful for initializing the agc object with a preliminary estimate of the signal level to help gain convergence.

  **Call shape [`agc_rrrf_set_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L9884):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_set_signal_level(input__q input__x2)
  ```

  **C implementation:** [agc.proto.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-255)

  Source: [liquid.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-752) · [LMX adapter: audio.lm2:9875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9875) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:9875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9875)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e997616d6cbb8a4f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_set_signal_level)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:9875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9875)

- [`audio\dsp\agc_rrrf_squelch_disable`](../../docs/core_catalog/bindings/audio.lm2#L5128)

  Disable squelch mode.

  **Call shape [`agc_rrrf_squelch_disable`](../../docs/core_catalog/bindings/audio.lm2#L5128):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_disable(input__q)
  ```

  **C implementation:** [agc.proto.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-367)

  Source: [liquid.h:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-806) · [LMX adapter: audio.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5081) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5081)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_74970463b67504b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_squelch_disable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5081)

- [`audio\dsp\agc_rrrf_squelch_enable`](../../docs/core_catalog/bindings/audio.lm2#L5135)

  Enable squelch mode.

  **Call shape [`agc_rrrf_squelch_enable`](../../docs/core_catalog/bindings/audio.lm2#L5135):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_enable(input__q)
  ```

  **C implementation:** [agc.proto.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-360)

  Source: [liquid.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-803) · [LMX adapter: audio.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5081) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5081)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d2e18ec32ee035df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_squelch_enable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5081)

- [`audio\dsp\agc_rrrf_squelch_get_status`](../../docs/core_catalog/bindings/audio.lm2#L5142)

  Get squelch status (e.g. LIQUID_AGC_SQUELCH_TIMEOUT)

  **Call shape [`agc_rrrf_squelch_get_status`](../../docs/core_catalog/bindings/audio.lm2#L5142):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_get_status(input__q)
  ```

  **C implementation:** [agc.proto.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-412)

  Source: [liquid.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-830) · [LMX adapter: audio.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5081) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5081)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ad0d7a66bf21d06a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_squelch_get_status)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5081)

- [`audio\dsp\agc_rrrf_squelch_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L5077)

  Get squelch threshold (value in dB)

  **Call shape [`agc_rrrf_squelch_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L5077):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_get_threshold(input__q)
  ```

  **C implementation:** [agc.proto.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-390)

  Source: [liquid.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-818) · [LMX adapter: audio.lm2:5034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5034) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5034)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_11bac9c61c2d598e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_squelch_get_threshold)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5034)

- [`audio\dsp\agc_rrrf_squelch_get_timeout`](../../docs/core_catalog/bindings/audio.lm2#L5167)

  Get squelch timeout (number of samples)

  **Call shape [`agc_rrrf_squelch_get_timeout`](../../docs/core_catalog/bindings/audio.lm2#L5167):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_get_timeout(input__q)
  ```

  **C implementation:** [agc.proto.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-406)

  Source: [liquid.h:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-827) · [LMX adapter: audio.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5160) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5160)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1a6bc5958137d657).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_squelch_get_timeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5160)

- [`audio\dsp\agc_rrrf_squelch_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L5149)

  Return flag indicating if squelch is enabled or not.

  **Call shape [`agc_rrrf_squelch_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L5149):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_is_enabled(input__q)
  ```

  **C implementation:** [agc.proto.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-374)

  Source: [liquid.h:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-809) · [LMX adapter: audio.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5081) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5081)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c14ddc5668e61563).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_squelch_is_enabled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5081)

- [`audio\dsp\agc_rrrf_squelch_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L9871)

  Set threshold for enabling/disabling squelch.

  **Call shape [`agc_rrrf_squelch_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L9871):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_set_threshold(input__q input__thresh)
  ```

  **C implementation:** [agc.proto.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-382)

  Source: [liquid.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-812) · [LMX adapter: audio.lm2:9863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9863) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:9863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9863)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_50ad8a0705f6f857).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_squelch_set_threshold)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:9863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9863)

- [`audio\dsp\agc_rrrf_squelch_set_timeout`](../../docs/core_catalog/bindings/audio.lm2#L9945)

  Set timeout before enabling squelch.

  **Call shape [`agc_rrrf_squelch_set_timeout`](../../docs/core_catalog/bindings/audio.lm2#L9945):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_set_timeout(input__q input__timeout)
  ```

  **C implementation:** [agc.proto.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-398)

  Source: [liquid.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-821) · [LMX adapter: audio.lm2:9937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9937) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:9937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9937)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1634f84769b59f14).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_squelch_set_timeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:9937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9937)

- [`audio\dsp\agc_rrrf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L5156)

  Unlock agc object, and allow amplitude correction to resume.

  **Call shape [`agc_rrrf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L5156):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_unlock(input__q)
  ```

  **C implementation:** [agc.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-209)

  Source: [liquid.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-734) · [LMX adapter: audio.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5081) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5081)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0daa6ddfafebe3e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_unlock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5081)

<a id="family-dsp-compand"></a>
### μ-law compression and expansion

| Arguments | Meaning and use |
| --- | --- |
| `_x`, `_y` | Input value and complex-result destination; real-valued forms return the result by value. |
| `_mu` | Compander parameter μ controlling compression/expansion nonlinearity. |

- [`audio\dsp\compress_cf_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L16371)

  **Call shape [`compress_cf_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L16371):**

  ```lm2
  audio\dsp\liquid_dsp\compress_cf_mulaw(input__x input__mu input__y)
  ```

  **C implementation:** [compand.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fcompand.c&lang=en#line-59)

  Source: [liquid.h:10408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10408) · [LMX adapter: audio.lm2:16362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16362)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2410bc30ed192fc0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10408 (liquid_dsp: compress_cf_mulaw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10408) · [LMX adapter: audio.lm2:16362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16362)

- [`audio\dsp\compress_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L8381)

  MODULE : quantization

  **Call shape [`compress_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L8381):**

  ```lm2
  audio\dsp\liquid_dsp\compress_mulaw(input__x input__mu)
  ```

  <a id="worked-capi_bf76420926511032"></a>
  **LMX example · `compress_mulaw`**

  Measure how far the result of `compress_mulaw` lies from `reference`.

  ```lm2
  float:
      observed := audio\dsp\liquid_dsp\compress_mulaw(_x _mu)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [compand.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fcompand.c&lang=en#line-35)

  Source: [liquid.h:10401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10401) · [LMX adapter: audio.lm2:8374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8374) · [liquid.h:10405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10405) · [LMX adapter: audio.lm2:8374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8374)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bf76420926511032).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10405 (liquid_dsp: compress_mulaw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10405) · [LMX adapter: audio.lm2:8374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8374)

- [`audio\dsp\expand_cf_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L16384)

  **Call shape [`expand_cf_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L16384):**

  ```lm2
  audio\dsp\liquid_dsp\expand_cf_mulaw(input__y input__mu input__x)
  ```

  **C implementation:** [compand.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fcompand.c&lang=en#line-69)

  Source: [liquid.h:10409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10409) · [LMX adapter: audio.lm2:16375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16375)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6142dbba148af47c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10409 (liquid_dsp: expand_cf_mulaw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10409) · [LMX adapter: audio.lm2:16375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16375)

- [`audio\dsp\expand_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L8387)

  **Call shape [`expand_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L8387):**

  ```lm2
  audio\dsp\liquid_dsp\expand_mulaw(input__x input__mu)
  ```

  **C implementation:** [compand.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fcompand.c&lang=en#line-47)

  Source: [liquid.h:10406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10406) · [LMX adapter: audio.lm2:8374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8374)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5067ee5f67e17c2d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10406 (liquid_dsp: expand_mulaw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10406) · [LMX adapter: audio.lm2:8374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8374)

<a id="family-dsp-polynomial"></a>
### Polynomials

| Arguments | Meaning and use |
| --- | --- |
| `_n`, `_m`, `_k` | Number of factors used to construct the polynomial. For `(1+x)^_m(1−x)^_k`, degree is `_m+_k`. |
| `_r`, `_a`, `_b` | Roots or coefficients of factors `x×_b[i]−_a[i]`. |
| `_p` | Output coefficients in ascending powers; their count is one greater than the polynomial degree. |

- [`audio\dsp\poly_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L25058)

  Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n (coefficients has length n+1)

  **Call shape [`poly_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L25058):**

  ```lm2
  audio\dsp\liquid_dsp\poly_expandbinomial(input__n input__p)
  ```

  <a id="worked-capi_65c9d73b858c37f4"></a>
  **LMX example · `poly_expandbinomial`**

  Compare the result of `poly_expandbinomial` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := audio\dsp\liquid_dsp\poly_expandbinomial(_n _p)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [poly.expand.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-37)

  Source: [liquid.h:8065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8065) · [LMX adapter: audio.lm2:25049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25049) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:25049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25049)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_65c9d73b858c37f4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8156 (liquid_dsp: poly_expandbinomial)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:25049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25049)

- [`audio\dsp\poly_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L26081)

  Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n=m+k (array is length n+1)

  **Call shape [`poly_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L26081):**

  ```lm2
  audio\dsp\liquid_dsp\poly_expandbinomial_pm(input__m input__k input__p)
  ```

  **C implementation:** [poly.expand.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-66)

  Source: [liquid.h:8075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8075) · [LMX adapter: audio.lm2:26071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26071) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:26071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26071)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cf31fcc409ae8deb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8156 (liquid_dsp: poly_expandbinomial_pm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:26071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26071)

- [`audio\dsp\poly_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L18626)

  Perform root expansion on the polynomial \( P_n(x) = (x-r[0]) (x-r[1]) ... (x-r[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) where \( r[0],r[1],...,r[n-1]\) are the roots of \( P_n(x) \). NOTE: _p has order _n (array is length _n+1)

  **Call shape [`poly_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L18626):**

  ```lm2
  audio\dsp\liquid_dsp\poly_expandroots(input__r input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-152)

  Source: [liquid.h:8087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8087) · [LMX adapter: audio.lm2:18614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18614) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:18614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18614)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2912f5c7a38aea1d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8156 (liquid_dsp: poly_expandroots)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:18614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18614)

- [`audio\dsp\poly_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L18533)

  Perform root expansion on the polynomial \( P_n(x) = (xb[0]-a[0]) (xb[1]-a[1])...(xb[n-1]-a[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) NOTE: _p has order _n (array is length _n+1)

  **Call shape [`poly_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L18533):**

  ```lm2
  audio\dsp\liquid_dsp\poly_expandroots2(input__a input__b input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-189)

  Source: [liquid.h:8100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8100) · [LMX adapter: audio.lm2:18521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18521) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:18521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18521)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9aeb8e442ba028e8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8156 (liquid_dsp: poly_expandroots2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:18521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18521)

- [`audio\dsp\polyc_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L25336)

  Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n (coefficients has length n+1)

  **Call shape [`polyc_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L25336):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_expandbinomial(input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-37)

  Source: [liquid.h:8065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8065) · [LMX adapter: audio.lm2:25327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25327) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:25327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25327)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8c49fca7860a932c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8164 (liquid_dsp: polyc_expandbinomial)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:25327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25327)

- [`audio\dsp\polyc_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L26204)

  Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n=m+k (array is length n+1)

  **Call shape [`polyc_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L26204):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_expandbinomial_pm(input__m input__k input__p)
  ```

  **C implementation:** [poly.expand.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-66)

  Source: [liquid.h:8075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8075) · [LMX adapter: audio.lm2:26194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26194) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:26194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26194)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3b74d266d1865e67).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8164 (liquid_dsp: polyc_expandbinomial_pm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:26194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26194)

- [`audio\dsp\polyc_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L20348)

  Perform root expansion on the polynomial \( P_n(x) = (x-r[0]) (x-r[1]) ... (x-r[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) where \( r[0],r[1],...,r[n-1]\) are the roots of \( P_n(x) \). NOTE: _p has order _n (array is length _n+1)

  **Call shape [`polyc_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L20348):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_expandroots(input__r input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-152)

  Source: [liquid.h:8087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8087) · [LMX adapter: audio.lm2:20336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20336) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:20336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20336)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3202440e92879b4c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8164 (liquid_dsp: polyc_expandroots)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:20336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20336)

- [`audio\dsp\polyc_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L20259)

  Perform root expansion on the polynomial \( P_n(x) = (xb[0]-a[0]) (xb[1]-a[1])...(xb[n-1]-a[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) NOTE: _p has order _n (array is length _n+1)

  **Call shape [`polyc_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L20259):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_expandroots2(input__a input__b input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-189)

  Source: [liquid.h:8100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8100) · [LMX adapter: audio.lm2:20247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20247) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:20247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20247)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_46f522c4d41695c9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8164 (liquid_dsp: polyc_expandroots2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:20247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20247)

- [`audio\dsp\polycf_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L25350)

  Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n (coefficients has length n+1)

  **Call shape [`polycf_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L25350):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_expandbinomial(input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-37)

  Source: [liquid.h:8065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8065) · [LMX adapter: audio.lm2:25341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25341) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:25341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25341)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3833e64c650c9ba2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8168 (liquid_dsp: polycf_expandbinomial)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:25341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25341)

- [`audio\dsp\polycf_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L26219)

  Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n=m+k (array is length n+1)

  **Call shape [`polycf_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L26219):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_expandbinomial_pm(input__m input__k input__p)
  ```

  **C implementation:** [poly.expand.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-66)

  Source: [liquid.h:8075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8075) · [LMX adapter: audio.lm2:26209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26209) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:26209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26209)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d9cf475e4b6015cb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8168 (liquid_dsp: polycf_expandbinomial_pm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:26209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26209)

- [`audio\dsp\polycf_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L21337)

  Perform root expansion on the polynomial \( P_n(x) = (x-r[0]) (x-r[1]) ... (x-r[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) where \( r[0],r[1],...,r[n-1]\) are the roots of \( P_n(x) \). NOTE: _p has order _n (array is length _n+1)

  **Call shape [`polycf_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L21337):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_expandroots(input__r input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-152)

  Source: [liquid.h:8087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8087) · [LMX adapter: audio.lm2:21325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21325) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:21325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21325)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c0d20a0fecb7d73b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8168 (liquid_dsp: polycf_expandroots)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:21325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21325)

- [`audio\dsp\polycf_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L20910)

  Perform root expansion on the polynomial \( P_n(x) = (xb[0]-a[0]) (xb[1]-a[1])...(xb[n-1]-a[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) NOTE: _p has order _n (array is length _n+1)

  **Call shape [`polycf_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L20910):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_expandroots2(input__a input__b input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-189)

  Source: [liquid.h:8100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8100) · [LMX adapter: audio.lm2:20898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20898) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:20898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20898)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_59d942ac2f4f6003).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8168 (liquid_dsp: polycf_expandroots2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:20898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20898)

- [`audio\dsp\polyf_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L25072)

  Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n (coefficients has length n+1)

  **Call shape [`polyf_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L25072):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_expandbinomial(input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-37)

  Source: [liquid.h:8065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8065) · [LMX adapter: audio.lm2:25063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25063) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:25063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25063)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d1d5b5ac77b5e85c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8160 (liquid_dsp: polyf_expandbinomial)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:25063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25063)

- [`audio\dsp\polyf_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L26096)

  Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n=m+k (array is length n+1)

  **Call shape [`polyf_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L26096):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_expandbinomial_pm(input__m input__k input__p)
  ```

  **C implementation:** [poly.expand.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-66)

  Source: [liquid.h:8075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8075) · [LMX adapter: audio.lm2:26086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26086) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:26086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26086)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b889dc0fa3eae69a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8160 (liquid_dsp: polyf_expandbinomial_pm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:26086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26086)

- [`audio\dsp\polyf_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L19550)

  Perform root expansion on the polynomial \( P_n(x) = (x-r[0]) (x-r[1]) ... (x-r[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) where \( r[0],r[1],...,r[n-1]\) are the roots of \( P_n(x) \). NOTE: _p has order _n (array is length _n+1)

  **Call shape [`polyf_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L19550):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_expandroots(input__r input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-152)

  Source: [liquid.h:8087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8087) · [LMX adapter: audio.lm2:19538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19538) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:19538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19538)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5dd83397f7fa8c02).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8160 (liquid_dsp: polyf_expandroots)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:19538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19538)

- [`audio\dsp\polyf_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L19144)

  Perform root expansion on the polynomial \( P_n(x) = (xb[0]-a[0]) (xb[1]-a[1])...(xb[n-1]-a[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) NOTE: _p has order _n (array is length _n+1)

  **Call shape [`polyf_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L19144):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_expandroots2(input__a input__b input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-189)

  Source: [liquid.h:8100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8100) · [LMX adapter: audio.lm2:19132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19132) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:19132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19132)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dc05b6d59a6e1fde).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8160 (liquid_dsp: polyf_expandroots2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:19132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19132)

<a id="family-dsp-smatrix"></a>
### Sparse matrices

**Arguments:** `_q` — Processing object with current settings and history; `copy` takes the original object, `reset` resets its state.

- [`audio\dsp\smatrixb_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L29242)

  Print sparse matrix in expanded form to stdout

  **Call shape [`smatrixb_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L29242):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_print_expanded(input__q)
  ```

  <a id="worked-capi_6196b710f0dd35ce"></a>
  **LMX example · `smatrixb_print_expanded`**

  Compare the result of `smatrixb_print_expanded` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := audio\dsp\liquid_dsp\smatrixb_print_expanded(_q)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [smatrix.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-221)

  Source: [liquid.h:8617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8617) · [LMX adapter: audio.lm2:29211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29211) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:29211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29211)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6196b710f0dd35ce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8699 (liquid_dsp: smatrixb_print_expanded)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:29211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29211)

- [`audio\dsp\smatrixf_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L29296)

  Print sparse matrix in expanded form to stdout

  **Call shape [`smatrixf_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L29296):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_print_expanded(input__q)
  ```

  **C implementation:** [smatrix.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-221)

  Source: [liquid.h:8617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8617) · [LMX adapter: audio.lm2:29265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29265) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:29265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29265)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cd854f18266a9ebf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8700 (liquid_dsp: smatrixf_print_expanded)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:29265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29265)

- [`audio\dsp\smatrixi_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L29350)

  Print sparse matrix in expanded form to stdout

  **Call shape [`smatrixi_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L29350):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_print_expanded(input__q)
  ```

  **C implementation:** [smatrix.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-221)

  Source: [liquid.h:8617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8617) · [LMX adapter: audio.lm2:29319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29319) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:29319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29319)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c0c1be50d5c8e567).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8701 (liquid_dsp: smatrixi_print_expanded)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:29319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29319)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
