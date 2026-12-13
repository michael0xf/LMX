# Gain and automatic gain control

Gain and automatic gain control — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

AGC estimates the input level and adjusts gain. Set its response parameters before supplying samples or blocks. Level estimates, squelch state and current gain can be read from the same object.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4873) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio\dsp\agc_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L4895)

  Copy object including all internal objects and state

  **Call shape [`agc_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L4895):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_copy(input__q)
  ```

  **C implementation:** [agc.proto.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-92)

  Source: [liquid.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-689) · [LMX adapter: audio.lm2:4888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4888) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4888)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9ca5f54760385aab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4888)

- [`audio\dsp\agc_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L29038)

  Create automatic gain control object.

  **Call shape [`agc_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L29038):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_create()
  ```

  **C implementation:** [agc.proto.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-68)

  Source: [liquid.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-686) · [LMX adapter: audio.lm2:29032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29032) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:29032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29032)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_40b8c998b630a923).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:29032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29032)

- [`audio\dsp\agc_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4953)

  Destroy object, freeing all internally-allocated memory.

  **Call shape [`agc_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4953):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_destroy(input__q)
  ```

  **C implementation:** [agc.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-105)

  Source: [liquid.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-692) · [LMX adapter: audio.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4946) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4946)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_11e6ab65d53b29ff).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4946)

- [`audio\dsp\agc_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11228)

  Execute automatic gain control on an single input sample

  **Call shape [`agc_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11228):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_execute(input__q input__x input__y)
  ```

  **C implementation:** [agc.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-148)

  Source: [liquid.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-707) · [LMX adapter: audio.lm2:11218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11218) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:11218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11218)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_85e6fd8b2f54beaf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:11218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11218)

- [`audio\dsp\agc_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11261)

  Execute automatic gain control on block of samples pointed to by _x and store the result in the array of the same length _y.

  **Call shape [`agc_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11261):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [agc.proto.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-186)

  Source: [liquid.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-715) · [LMX adapter: audio.lm2:11248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11248) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:11248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11248)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9a05cad31cc69bc2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:11248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11248)

- [`audio\dsp\agc_crcf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L4906)

  Get the agc object's loop filter bandwidth.

  **Call shape [`agc_crcf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L4906):**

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

  Source: [liquid.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-745) · [LMX adapter: audio.lm2:4899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4899) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4899)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_df1fb95fb188e1e6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_get_bandwidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4899)

- [`audio\dsp\agc_crcf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L4913)

  Get the gain value currently being applied to the input signal (linear).

  **Call shape [`agc_crcf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L4913):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_get_gain(input__q)
  ```

  **C implementation:** [agc.proto.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-294)

  Source: [liquid.h:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-773) · [LMX adapter: audio.lm2:4899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4899) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4899)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5f768fc4ff0ebaec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_get_gain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4899)

- [`audio\dsp\agc_crcf_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L4921)

  Get the agc object's estimated received signal strength indication (RSSI) on the input signal. This is similar to getting the signal level (above), but returns the result in dB rather than on a linear scale.

  **Call shape [`agc_crcf_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L4921):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_get_rssi(input__q)
  ```

  **C implementation:** [agc.proto.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-272)

  Source: [liquid.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-761) · [LMX adapter: audio.lm2:4899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4899) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4899)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8997eba977e187f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_get_rssi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4899)

- [`audio\dsp\agc_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L4928)

  Get the output scaling applied to each sample (linear).

  **Call shape [`agc_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L4928):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_get_scale(input__q)
  ```

  **C implementation:** [agc.proto.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-314)

  Source: [liquid.h:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-784) · [LMX adapter: audio.lm2:4899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4899) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4899)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c1f9906791e0610c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4899)

- [`audio\dsp\agc_crcf_get_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L4935)

  Get the input signal's estimated energy level, relative to unity. The result is a linear value.

  **Call shape [`agc_crcf_get_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L4935):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_get_signal_level(input__q)
  ```

  **C implementation:** [agc.proto.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-249)

  Source: [liquid.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-748) · [LMX adapter: audio.lm2:4899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4899) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4899)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_27f309d936d2560d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_get_signal_level)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4899)

- [`audio\dsp\agc_crcf_init`](../../docs/core_catalog/bindings/audio.lm2#L11243)

  Estimate signal level and initialize internal gain on an input array.

  **Call shape [`agc_crcf_init`](../../docs/core_catalog/bindings/audio.lm2#L11243):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_init(input__q input__x input__n)
  ```

  **C implementation:** [agc.proto.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-336)

  Source: [liquid.h:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-794) · [LMX adapter: audio.lm2:11233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11233) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:11233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11233)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2c15cd95a849daef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:11233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11233)

- [`audio\dsp\agc_crcf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L4960)

  Get lock state of agc object

  **Call shape [`agc_crcf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L4960):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_is_locked(input__q)
  ```

  **C implementation:** [agc.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-216)

  Source: [liquid.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-737) · [LMX adapter: audio.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4946) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4946)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bb1c2ddb97c57bc3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_is_locked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4946)

- [`audio\dsp\agc_crcf_lock`](../../docs/core_catalog/bindings/audio.lm2#L4969)

  Lock agc object. When locked, the agc object still makes an estimate of the signal level, but the gain setting is fixed and does not change. This is useful for providing coarse input signal level correction and quickly detecting a packet burst but not distorting signals with amplitude variation due to modulation.

  **Call shape [`agc_crcf_lock`](../../docs/core_catalog/bindings/audio.lm2#L4969):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_lock(input__q)
  ```

  **C implementation:** [agc.proto.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-201)

  Source: [liquid.h:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-726) · [LMX adapter: audio.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4946) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4946)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f5f2124a74db8a01).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_lock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4946)

- [`audio\dsp\agc_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L4977)

  Print object properties to stdout, including received signal strength indication (RSSI), loop bandwidth, lock status, and squelch status.

  **Call shape [`agc_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L4977):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_print(input__q)
  ```

  **C implementation:** [agc.proto.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-114)

  Source: [liquid.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-695) · [LMX adapter: audio.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4946) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4946)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_86bdfebf23e2c25c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4946)

- [`audio\dsp\agc_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L4986)

  Reset internal state of agc object, including gain estimate, input signal level estimate, lock status, and squelch mode If the squelch mode is disabled, it stays disabled, but all enabled modes (e.g. LIQUID_AGC_SQUELCH_TIMEOUT) resets to just LIQUID_AGC_SQUELCH_ENABLED.

  **Call shape [`agc_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L4986):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_reset(input__q)
  ```

  **C implementation:** [agc.proto.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-126)

  Source: [liquid.h:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-700) · [LMX adapter: audio.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4946) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4946)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5ec3c20db2188275).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4946)

- [`audio\dsp\agc_crcf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L11150)

  Set loop filter bandwidth: attack/release time.

  **Call shape [`agc_crcf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L11150):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_set_bandwidth(input__q input__bt)
  ```

  **C implementation:** [agc.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-230)

  Source: [liquid.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-740) · [LMX adapter: audio.lm2:11142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11142) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:11142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11142)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_01ebd02dde14d98b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_set_bandwidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:11142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11142)

- [`audio\dsp\agc_crcf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L11162)

  Set the agc object's internal gain by specifying an explicit linear value.

  **Call shape [`agc_crcf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L11162):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_set_gain(input__q input__gain)
  ```

  **C implementation:** [agc.proto.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-300)

  Source: [liquid.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-777) · [LMX adapter: audio.lm2:11154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11154) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:11154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11154)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8e3603bfc0069e58).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_set_gain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:11154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11154)

- [`audio\dsp\agc_crcf_set_rssi`](../../docs/core_catalog/bindings/audio.lm2#L11175)

  Set the agc object's estimated received signal strength indication (RSSI) on the input signal by specifying an explicit value in dB.

  **Call shape [`agc_crcf_set_rssi`](../../docs/core_catalog/bindings/audio.lm2#L11175):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_set_rssi(input__q input__rssi)
  ```

  **C implementation:** [agc.proto.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-278)

  Source: [liquid.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-767) · [LMX adapter: audio.lm2:11166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11166) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:11166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11166)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_20f7f6ede1f05376).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_set_rssi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:11166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11166)

- [`audio\dsp\agc_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L11188)

  Set the agc object's output scaling (linear). Note that this does affect the response of the AGC. _gain : gain to apply to input signal, _gain > 0

  **Call shape [`agc_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L11188):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_set_scale(input__q input__scale)
  ```

  **C implementation:** [agc.proto.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-320)

  Source: [liquid.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-787) · [LMX adapter: audio.lm2:11179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11179) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:11179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11179)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5adbf072f03bc616).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:11179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11179)

- [`audio\dsp\agc_crcf_set_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L11213)

  Set the agc object's estimate of the input signal by specifying an explicit linear value. This is useful for initializing the agc object with a preliminary estimate of the signal level to help gain convergence.

  **Call shape [`agc_crcf_set_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L11213):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_set_signal_level(input__q input__x2)
  ```

  **C implementation:** [agc.proto.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-255)

  Source: [liquid.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-752) · [LMX adapter: audio.lm2:11204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11204) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:11204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11204)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c43d94fced8c2486).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_set_signal_level)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:11204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11204)

- [`audio\dsp\agc_crcf_squelch_disable`](../../docs/core_catalog/bindings/audio.lm2#L4993)

  Disable squelch mode.

  **Call shape [`agc_crcf_squelch_disable`](../../docs/core_catalog/bindings/audio.lm2#L4993):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_disable(input__q)
  ```

  **C implementation:** [agc.proto.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-367)

  Source: [liquid.h:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-806) · [LMX adapter: audio.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4946) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4946)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_063c2255aa873812).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_squelch_disable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4946)

- [`audio\dsp\agc_crcf_squelch_enable`](../../docs/core_catalog/bindings/audio.lm2#L5000)

  Enable squelch mode.

  **Call shape [`agc_crcf_squelch_enable`](../../docs/core_catalog/bindings/audio.lm2#L5000):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_enable(input__q)
  ```

  **C implementation:** [agc.proto.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-360)

  Source: [liquid.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-803) · [LMX adapter: audio.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4946) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4946)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3e0ef05e99043dfe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_squelch_enable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4946)

- [`audio\dsp\agc_crcf_squelch_get_status`](../../docs/core_catalog/bindings/audio.lm2#L5007)

  Get squelch status (e.g. LIQUID_AGC_SQUELCH_TIMEOUT)

  **Call shape [`agc_crcf_squelch_get_status`](../../docs/core_catalog/bindings/audio.lm2#L5007):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_get_status(input__q)
  ```

  **C implementation:** [agc.proto.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-412)

  Source: [liquid.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-830) · [LMX adapter: audio.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4946) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4946)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_96a39eb96a164f91).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_squelch_get_status)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4946)

- [`audio\dsp\agc_crcf_squelch_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L4942)

  Get squelch threshold (value in dB)

  **Call shape [`agc_crcf_squelch_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L4942):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_get_threshold(input__q)
  ```

  **C implementation:** [agc.proto.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-390)

  Source: [liquid.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-818) · [LMX adapter: audio.lm2:4899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4899) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4899)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a3b9d64fe31821b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_squelch_get_threshold)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4899)

- [`audio\dsp\agc_crcf_squelch_get_timeout`](../../docs/core_catalog/bindings/audio.lm2#L5032)

  Get squelch timeout (number of samples)

  **Call shape [`agc_crcf_squelch_get_timeout`](../../docs/core_catalog/bindings/audio.lm2#L5032):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_get_timeout(input__q)
  ```

  **C implementation:** [agc.proto.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-406)

  Source: [liquid.h:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-827) · [LMX adapter: audio.lm2:5025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5025) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:5025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5025)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ef1fd705c3d6ff35).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_squelch_get_timeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:5025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5025)

- [`audio\dsp\agc_crcf_squelch_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L5014)

  Return flag indicating if squelch is enabled or not.

  **Call shape [`agc_crcf_squelch_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L5014):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_is_enabled(input__q)
  ```

  **C implementation:** [agc.proto.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-374)

  Source: [liquid.h:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-809) · [LMX adapter: audio.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4946) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4946)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ee2544981259552e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_squelch_is_enabled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4946)

- [`audio\dsp\agc_crcf_squelch_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L11200)

  Set threshold for enabling/disabling squelch.

  **Call shape [`agc_crcf_squelch_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L11200):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_set_threshold(input__q input__thresh)
  ```

  **C implementation:** [agc.proto.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-382)

  Source: [liquid.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-812) · [LMX adapter: audio.lm2:11192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11192) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:11192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11192)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1e5ba5ce25e252e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_squelch_set_threshold)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:11192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11192)

- [`audio\dsp\agc_crcf_squelch_set_timeout`](../../docs/core_catalog/bindings/audio.lm2#L11274)

  Set timeout before enabling squelch.

  **Call shape [`agc_crcf_squelch_set_timeout`](../../docs/core_catalog/bindings/audio.lm2#L11274):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_squelch_set_timeout(input__q input__timeout)
  ```

  **C implementation:** [agc.proto.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-398)

  Source: [liquid.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-821) · [LMX adapter: audio.lm2:11266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11266) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:11266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11266)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_20bd48464f866837).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_squelch_set_timeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:11266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11266)

- [`audio\dsp\agc_crcf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L5021)

  Unlock agc object, and allow amplitude correction to resume.

  **Call shape [`agc_crcf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L5021):**

  ```lm2
  audio\dsp\liquid_dsp\agc_crcf_unlock(input__q)
  ```

  **C implementation:** [agc.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-209)

  Source: [liquid.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-734) · [LMX adapter: audio.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4946) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4946)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ac92c8c2b6c8b15a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:834 (liquid_dsp: agc_crcf_unlock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4946)

- [`audio\dsp\agc_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5056)

  Copy object including all internal objects and state

  **Call shape [`agc_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5056):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_copy(input__q)
  ```

  **C implementation:** [agc.proto.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-92)

  Source: [liquid.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-689) · [LMX adapter: audio.lm2:5049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5049) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5049)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_392c44362f3118b2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5049)

- [`audio\dsp\agc_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L29047)

  Create automatic gain control object.

  **Call shape [`agc_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L29047):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_create()
  ```

  **C implementation:** [agc.proto.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-68)

  Source: [liquid.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-686) · [LMX adapter: audio.lm2:29041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29041) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:29041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29041)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_67b76d002ef4dc5b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:29041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29041)

- [`audio\dsp\agc_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5114)

  Destroy object, freeing all internally-allocated memory.

  **Call shape [`agc_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5114):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_destroy(input__q)
  ```

  **C implementation:** [agc.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-105)

  Source: [liquid.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-692) · [LMX adapter: audio.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5107) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5107)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9bd657efed8f0b6b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5107)

- [`audio\dsp\agc_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11365)

  Execute automatic gain control on an single input sample

  **Call shape [`agc_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L11365):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_execute(input__q input__x input__y)
  ```

  **C implementation:** [agc.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-148)

  Source: [liquid.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-707) · [LMX adapter: audio.lm2:11355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11355) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11355)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_777e1a4b14159a51).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11355)

- [`audio\dsp\agc_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11398)

  Execute automatic gain control on block of samples pointed to by _x and store the result in the array of the same length _y.

  **Call shape [`agc_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L11398):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [agc.proto.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-186)

  Source: [liquid.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-715) · [LMX adapter: audio.lm2:11385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11385) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11385)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9fa00595c4b82095).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11385)

- [`audio\dsp\agc_rrrf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L5067)

  Get the agc object's loop filter bandwidth.

  **Call shape [`agc_rrrf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L5067):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_get_bandwidth(input__q)
  ```

  **C implementation:** [agc.proto.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-222)

  Source: [liquid.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-745) · [LMX adapter: audio.lm2:5060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5060) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5060)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a9973611e945840e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_get_bandwidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5060)

- [`audio\dsp\agc_rrrf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L5074)

  Get the gain value currently being applied to the input signal (linear).

  **Call shape [`agc_rrrf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L5074):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_get_gain(input__q)
  ```

  **C implementation:** [agc.proto.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-294)

  Source: [liquid.h:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-773) · [LMX adapter: audio.lm2:5060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5060) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5060)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8b2a7b291e4d852).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_get_gain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5060)

- [`audio\dsp\agc_rrrf_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L5082)

  Get the agc object's estimated received signal strength indication (RSSI) on the input signal. This is similar to getting the signal level (above), but returns the result in dB rather than on a linear scale.

  **Call shape [`agc_rrrf_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L5082):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_get_rssi(input__q)
  ```

  **C implementation:** [agc.proto.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-272)

  Source: [liquid.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-761) · [LMX adapter: audio.lm2:5060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5060) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5060)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2e0e9f57da12e033).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_get_rssi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5060)

- [`audio\dsp\agc_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L5089)

  Get the output scaling applied to each sample (linear).

  **Call shape [`agc_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L5089):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_get_scale(input__q)
  ```

  **C implementation:** [agc.proto.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-314)

  Source: [liquid.h:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-784) · [LMX adapter: audio.lm2:5060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5060) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5060)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d45d3234ec90860).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5060)

- [`audio\dsp\agc_rrrf_get_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L5096)

  Get the input signal's estimated energy level, relative to unity. The result is a linear value.

  **Call shape [`agc_rrrf_get_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L5096):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_get_signal_level(input__q)
  ```

  **C implementation:** [agc.proto.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-249)

  Source: [liquid.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-748) · [LMX adapter: audio.lm2:5060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5060) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5060)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a423c9fdfcdffed8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_get_signal_level)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5060)

- [`audio\dsp\agc_rrrf_init`](../../docs/core_catalog/bindings/audio.lm2#L11380)

  Estimate signal level and initialize internal gain on an input array.

  **Call shape [`agc_rrrf_init`](../../docs/core_catalog/bindings/audio.lm2#L11380):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_init(input__q input__x input__n)
  ```

  **C implementation:** [agc.proto.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-336)

  Source: [liquid.h:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-794) · [LMX adapter: audio.lm2:11370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11370) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11370)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9af7e08852c96a5a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11370)

- [`audio\dsp\agc_rrrf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L5121)

  Get lock state of agc object

  **Call shape [`agc_rrrf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L5121):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_is_locked(input__q)
  ```

  **C implementation:** [agc.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-216)

  Source: [liquid.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-737) · [LMX adapter: audio.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5107) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5107)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_14695f2f068ee4ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_is_locked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5107)

- [`audio\dsp\agc_rrrf_lock`](../../docs/core_catalog/bindings/audio.lm2#L5130)

  Lock agc object. When locked, the agc object still makes an estimate of the signal level, but the gain setting is fixed and does not change. This is useful for providing coarse input signal level correction and quickly detecting a packet burst but not distorting signals with amplitude variation due to modulation.

  **Call shape [`agc_rrrf_lock`](../../docs/core_catalog/bindings/audio.lm2#L5130):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_lock(input__q)
  ```

  **C implementation:** [agc.proto.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-201)

  Source: [liquid.h:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-726) · [LMX adapter: audio.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5107) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5107)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dc10dcd24e93941d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_lock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5107)

- [`audio\dsp\agc_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5138)

  Print object properties to stdout, including received signal strength indication (RSSI), loop bandwidth, lock status, and squelch status.

  **Call shape [`agc_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5138):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_print(input__q)
  ```

  **C implementation:** [agc.proto.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-114)

  Source: [liquid.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-695) · [LMX adapter: audio.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5107) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5107)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e3dd8ec60d301727).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5107)

- [`audio\dsp\agc_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5147)

  Reset internal state of agc object, including gain estimate, input signal level estimate, lock status, and squelch mode If the squelch mode is disabled, it stays disabled, but all enabled modes (e.g. LIQUID_AGC_SQUELCH_TIMEOUT) resets to just LIQUID_AGC_SQUELCH_ENABLED.

  **Call shape [`agc_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5147):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_reset(input__q)
  ```

  **C implementation:** [agc.proto.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-126)

  Source: [liquid.h:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-700) · [LMX adapter: audio.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5107) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5107)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ccf1e930300b6bb8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5107)

- [`audio\dsp\agc_rrrf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L11287)

  Set loop filter bandwidth: attack/release time.

  **Call shape [`agc_rrrf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L11287):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_set_bandwidth(input__q input__bt)
  ```

  **C implementation:** [agc.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-230)

  Source: [liquid.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-740) · [LMX adapter: audio.lm2:11279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11279) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11279)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0fe37082d49eda7f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_set_bandwidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11279)

- [`audio\dsp\agc_rrrf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L11299)

  Set the agc object's internal gain by specifying an explicit linear value.

  **Call shape [`agc_rrrf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L11299):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_set_gain(input__q input__gain)
  ```

  **C implementation:** [agc.proto.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-300)

  Source: [liquid.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-777) · [LMX adapter: audio.lm2:11291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11291) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11291)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b484c644064579ab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_set_gain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11291)

- [`audio\dsp\agc_rrrf_set_rssi`](../../docs/core_catalog/bindings/audio.lm2#L11312)

  Set the agc object's estimated received signal strength indication (RSSI) on the input signal by specifying an explicit value in dB.

  **Call shape [`agc_rrrf_set_rssi`](../../docs/core_catalog/bindings/audio.lm2#L11312):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_set_rssi(input__q input__rssi)
  ```

  **C implementation:** [agc.proto.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-278)

  Source: [liquid.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-767) · [LMX adapter: audio.lm2:11303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11303) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11303)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_32ba7fe768e33f7c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_set_rssi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11303)

- [`audio\dsp\agc_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L11325)

  Set the agc object's output scaling (linear). Note that this does affect the response of the AGC. _gain : gain to apply to input signal, _gain > 0

  **Call shape [`agc_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L11325):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_set_scale(input__q input__scale)
  ```

  **C implementation:** [agc.proto.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-320)

  Source: [liquid.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-787) · [LMX adapter: audio.lm2:11316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11316) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11316)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f1e84fd68142d9a0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11316)

- [`audio\dsp\agc_rrrf_set_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L11350)

  Set the agc object's estimate of the input signal by specifying an explicit linear value. This is useful for initializing the agc object with a preliminary estimate of the signal level to help gain convergence.

  **Call shape [`agc_rrrf_set_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L11350):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_set_signal_level(input__q input__x2)
  ```

  **C implementation:** [agc.proto.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-255)

  Source: [liquid.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-752) · [LMX adapter: audio.lm2:11341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11341) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11341)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e997616d6cbb8a4f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_set_signal_level)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11341)

- [`audio\dsp\agc_rrrf_squelch_disable`](../../docs/core_catalog/bindings/audio.lm2#L5154)

  Disable squelch mode.

  **Call shape [`agc_rrrf_squelch_disable`](../../docs/core_catalog/bindings/audio.lm2#L5154):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_disable(input__q)
  ```

  **C implementation:** [agc.proto.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-367)

  Source: [liquid.h:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-806) · [LMX adapter: audio.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5107) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5107)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_74970463b67504b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_squelch_disable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5107)

- [`audio\dsp\agc_rrrf_squelch_enable`](../../docs/core_catalog/bindings/audio.lm2#L5161)

  Enable squelch mode.

  **Call shape [`agc_rrrf_squelch_enable`](../../docs/core_catalog/bindings/audio.lm2#L5161):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_enable(input__q)
  ```

  **C implementation:** [agc.proto.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-360)

  Source: [liquid.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-803) · [LMX adapter: audio.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5107) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5107)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d2e18ec32ee035df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_squelch_enable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5107)

- [`audio\dsp\agc_rrrf_squelch_get_status`](../../docs/core_catalog/bindings/audio.lm2#L5168)

  Get squelch status (e.g. LIQUID_AGC_SQUELCH_TIMEOUT)

  **Call shape [`agc_rrrf_squelch_get_status`](../../docs/core_catalog/bindings/audio.lm2#L5168):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_get_status(input__q)
  ```

  **C implementation:** [agc.proto.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-412)

  Source: [liquid.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-830) · [LMX adapter: audio.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5107) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5107)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ad0d7a66bf21d06a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_squelch_get_status)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5107)

- [`audio\dsp\agc_rrrf_squelch_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L5103)

  Get squelch threshold (value in dB)

  **Call shape [`agc_rrrf_squelch_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L5103):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_get_threshold(input__q)
  ```

  **C implementation:** [agc.proto.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-390)

  Source: [liquid.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-818) · [LMX adapter: audio.lm2:5060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5060) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5060)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_11bac9c61c2d598e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_squelch_get_threshold)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5060)

- [`audio\dsp\agc_rrrf_squelch_get_timeout`](../../docs/core_catalog/bindings/audio.lm2#L5193)

  Get squelch timeout (number of samples)

  **Call shape [`agc_rrrf_squelch_get_timeout`](../../docs/core_catalog/bindings/audio.lm2#L5193):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_get_timeout(input__q)
  ```

  **C implementation:** [agc.proto.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-406)

  Source: [liquid.h:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-827) · [LMX adapter: audio.lm2:5186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5186) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5186)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1a6bc5958137d657).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_squelch_get_timeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5186)

- [`audio\dsp\agc_rrrf_squelch_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L5175)

  Return flag indicating if squelch is enabled or not.

  **Call shape [`agc_rrrf_squelch_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L5175):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_is_enabled(input__q)
  ```

  **C implementation:** [agc.proto.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-374)

  Source: [liquid.h:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-809) · [LMX adapter: audio.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5107) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5107)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c14ddc5668e61563).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_squelch_is_enabled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5107)

- [`audio\dsp\agc_rrrf_squelch_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L11337)

  Set threshold for enabling/disabling squelch.

  **Call shape [`agc_rrrf_squelch_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L11337):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_set_threshold(input__q input__thresh)
  ```

  **C implementation:** [agc.proto.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-382)

  Source: [liquid.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-812) · [LMX adapter: audio.lm2:11329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11329) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11329)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_50ad8a0705f6f857).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_squelch_set_threshold)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11329)

- [`audio\dsp\agc_rrrf_squelch_set_timeout`](../../docs/core_catalog/bindings/audio.lm2#L11411)

  Set timeout before enabling squelch.

  **Call shape [`agc_rrrf_squelch_set_timeout`](../../docs/core_catalog/bindings/audio.lm2#L11411):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_squelch_set_timeout(input__q input__timeout)
  ```

  **C implementation:** [agc.proto.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-398)

  Source: [liquid.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-821) · [LMX adapter: audio.lm2:11403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11403) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11403)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1634f84769b59f14).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_squelch_set_timeout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:11403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-11403)

- [`audio\dsp\agc_rrrf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L5182)

  Unlock agc object, and allow amplitude correction to resume.

  **Call shape [`agc_rrrf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L5182):**

  ```lm2
  audio\dsp\liquid_dsp\agc_rrrf_unlock(input__q)
  ```

  **C implementation:** [agc.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-209)

  Source: [liquid.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-734) · [LMX adapter: audio.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5107) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5107)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0daa6ddfafebe3e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Automatic gain control](https://en.wikipedia.org/wiki/Automatic_gain_control) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:835 (liquid_dsp: agc_rrrf_unlock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5107)

<a id="family-dsp-compand"></a>
### μ-law compression and expansion

| Arguments | Meaning and use |
| --- | --- |
| `_x`, `_y` | Input value and complex-result destination; real-valued forms return the result by value. |
| `_mu` | Compander parameter μ controlling compression/expansion nonlinearity. |

- [`audio\dsp\compress_cf_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L17837)

  **Call shape [`compress_cf_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L17837):**

  ```lm2
  audio\dsp\liquid_dsp\compress_cf_mulaw(input__x input__mu input__y)
  ```

  **C implementation:** [compand.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fcompand.c&lang=en#line-59)

  Source: [liquid.h:10408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10408) · [LMX adapter: audio.lm2:17828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17828)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2410bc30ed192fc0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10408 (liquid_dsp: compress_cf_mulaw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10408) · [LMX adapter: audio.lm2:17828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17828)

- [`audio\dsp\compress_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L9211)

  MODULE : quantization

  **Call shape [`compress_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L9211):**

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

  Source: [liquid.h:10401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10401) · [LMX adapter: audio.lm2:9204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9204) · [liquid.h:10405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10405) · [LMX adapter: audio.lm2:9204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9204)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bf76420926511032).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10405 (liquid_dsp: compress_mulaw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10405) · [LMX adapter: audio.lm2:9204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9204)

- [`audio\dsp\expand_cf_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L17850)

  **Call shape [`expand_cf_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L17850):**

  ```lm2
  audio\dsp\liquid_dsp\expand_cf_mulaw(input__y input__mu input__x)
  ```

  **C implementation:** [compand.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fcompand.c&lang=en#line-69)

  Source: [liquid.h:10409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10409) · [LMX adapter: audio.lm2:17841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17841)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6142dbba148af47c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10409 (liquid_dsp: expand_cf_mulaw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10409) · [LMX adapter: audio.lm2:17841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17841)

- [`audio\dsp\expand_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L9217)

  **Call shape [`expand_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L9217):**

  ```lm2
  audio\dsp\liquid_dsp\expand_mulaw(input__x input__mu)
  ```

  **C implementation:** [compand.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fcompand.c&lang=en#line-47)

  Source: [liquid.h:10406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10406) · [LMX adapter: audio.lm2:9204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9204)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5067ee5f67e17c2d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10406 (liquid_dsp: expand_mulaw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10406) · [LMX adapter: audio.lm2:9204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9204)

<a id="family-dsp-polynomial"></a>
### Polynomials

| Arguments | Meaning and use |
| --- | --- |
| `_n`, `_m`, `_k` | Number of factors used to construct the polynomial. For `(1+x)^_m(1−x)^_k`, degree is `_m+_k`. |
| `_r`, `_a`, `_b` | Roots or coefficients of factors `x×_b[i]−_a[i]`. |
| `_p` | Output coefficients in ascending powers; their count is one greater than the polynomial degree. |

- [`audio\dsp\poly_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L26524)

  Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n (coefficients has length n+1)

  **Call shape [`poly_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L26524):**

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

  Source: [liquid.h:8065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8065) · [LMX adapter: audio.lm2:26515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26515) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:26515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26515)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_65c9d73b858c37f4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8156 (liquid_dsp: poly_expandbinomial)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:26515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26515)

- [`audio\dsp\poly_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L27547)

  Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n=m+k (array is length n+1)

  **Call shape [`poly_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L27547):**

  ```lm2
  audio\dsp\liquid_dsp\poly_expandbinomial_pm(input__m input__k input__p)
  ```

  **C implementation:** [poly.expand.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-66)

  Source: [liquid.h:8075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8075) · [LMX adapter: audio.lm2:27537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27537) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:27537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27537)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cf31fcc409ae8deb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8156 (liquid_dsp: poly_expandbinomial_pm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:27537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27537)

- [`audio\dsp\poly_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L20092)

  Perform root expansion on the polynomial \( P_n(x) = (x-r[0]) (x-r[1]) ... (x-r[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) where \( r[0],r[1],...,r[n-1]\) are the roots of \( P_n(x) \). NOTE: _p has order _n (array is length _n+1)

  **Call shape [`poly_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L20092):**

  ```lm2
  audio\dsp\liquid_dsp\poly_expandroots(input__r input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-152)

  Source: [liquid.h:8087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8087) · [LMX adapter: audio.lm2:20080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20080) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:20080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20080)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2912f5c7a38aea1d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8156 (liquid_dsp: poly_expandroots)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:20080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20080)

- [`audio\dsp\poly_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L19999)

  Perform root expansion on the polynomial \( P_n(x) = (xb[0]-a[0]) (xb[1]-a[1])...(xb[n-1]-a[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) NOTE: _p has order _n (array is length _n+1)

  **Call shape [`poly_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L19999):**

  ```lm2
  audio\dsp\liquid_dsp\poly_expandroots2(input__a input__b input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-189)

  Source: [liquid.h:8100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8100) · [LMX adapter: audio.lm2:19987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19987) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:19987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19987)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9aeb8e442ba028e8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8156 (liquid_dsp: poly_expandroots2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:19987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19987)

- [`audio\dsp\polyc_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L26802)

  Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n (coefficients has length n+1)

  **Call shape [`polyc_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L26802):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_expandbinomial(input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-37)

  Source: [liquid.h:8065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8065) · [LMX adapter: audio.lm2:26793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26793) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:26793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26793)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8c49fca7860a932c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8164 (liquid_dsp: polyc_expandbinomial)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:26793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26793)

- [`audio\dsp\polyc_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L27670)

  Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n=m+k (array is length n+1)

  **Call shape [`polyc_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L27670):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_expandbinomial_pm(input__m input__k input__p)
  ```

  **C implementation:** [poly.expand.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-66)

  Source: [liquid.h:8075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8075) · [LMX adapter: audio.lm2:27660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27660) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:27660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27660)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3b74d266d1865e67).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8164 (liquid_dsp: polyc_expandbinomial_pm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:27660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27660)

- [`audio\dsp\polyc_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L21814)

  Perform root expansion on the polynomial \( P_n(x) = (x-r[0]) (x-r[1]) ... (x-r[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) where \( r[0],r[1],...,r[n-1]\) are the roots of \( P_n(x) \). NOTE: _p has order _n (array is length _n+1)

  **Call shape [`polyc_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L21814):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_expandroots(input__r input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-152)

  Source: [liquid.h:8087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8087) · [LMX adapter: audio.lm2:21802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21802) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:21802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21802)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3202440e92879b4c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8164 (liquid_dsp: polyc_expandroots)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:21802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21802)

- [`audio\dsp\polyc_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L21725)

  Perform root expansion on the polynomial \( P_n(x) = (xb[0]-a[0]) (xb[1]-a[1])...(xb[n-1]-a[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) NOTE: _p has order _n (array is length _n+1)

  **Call shape [`polyc_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L21725):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_expandroots2(input__a input__b input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-189)

  Source: [liquid.h:8100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8100) · [LMX adapter: audio.lm2:21713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21713) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:21713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21713)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_46f522c4d41695c9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8164 (liquid_dsp: polyc_expandroots2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:21713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21713)

- [`audio\dsp\polycf_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L26816)

  Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n (coefficients has length n+1)

  **Call shape [`polycf_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L26816):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_expandbinomial(input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-37)

  Source: [liquid.h:8065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8065) · [LMX adapter: audio.lm2:26807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26807) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:26807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26807)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3833e64c650c9ba2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8168 (liquid_dsp: polycf_expandbinomial)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:26807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26807)

- [`audio\dsp\polycf_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L27685)

  Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n=m+k (array is length n+1)

  **Call shape [`polycf_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L27685):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_expandbinomial_pm(input__m input__k input__p)
  ```

  **C implementation:** [poly.expand.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-66)

  Source: [liquid.h:8075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8075) · [LMX adapter: audio.lm2:27675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27675) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:27675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27675)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d9cf475e4b6015cb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8168 (liquid_dsp: polycf_expandbinomial_pm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:27675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27675)

- [`audio\dsp\polycf_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L22803)

  Perform root expansion on the polynomial \( P_n(x) = (x-r[0]) (x-r[1]) ... (x-r[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) where \( r[0],r[1],...,r[n-1]\) are the roots of \( P_n(x) \). NOTE: _p has order _n (array is length _n+1)

  **Call shape [`polycf_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L22803):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_expandroots(input__r input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-152)

  Source: [liquid.h:8087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8087) · [LMX adapter: audio.lm2:22791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22791) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:22791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22791)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c0d20a0fecb7d73b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8168 (liquid_dsp: polycf_expandroots)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:22791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22791)

- [`audio\dsp\polycf_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L22376)

  Perform root expansion on the polynomial \( P_n(x) = (xb[0]-a[0]) (xb[1]-a[1])...(xb[n-1]-a[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) NOTE: _p has order _n (array is length _n+1)

  **Call shape [`polycf_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L22376):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_expandroots2(input__a input__b input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-189)

  Source: [liquid.h:8100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8100) · [LMX adapter: audio.lm2:22364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22364) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:22364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22364)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_59d942ac2f4f6003).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8168 (liquid_dsp: polycf_expandroots2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:22364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22364)

- [`audio\dsp\polyf_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L26538)

  Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n (coefficients has length n+1)

  **Call shape [`polyf_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L26538):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_expandbinomial(input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-37)

  Source: [liquid.h:8065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8065) · [LMX adapter: audio.lm2:26529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26529) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:26529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26529)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d1d5b5ac77b5e85c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8160 (liquid_dsp: polyf_expandbinomial)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:26529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26529)

- [`audio\dsp\polyf_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L27562)

  Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n=m+k (array is length n+1)

  **Call shape [`polyf_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L27562):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_expandbinomial_pm(input__m input__k input__p)
  ```

  **C implementation:** [poly.expand.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-66)

  Source: [liquid.h:8075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8075) · [LMX adapter: audio.lm2:27552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27552) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:27552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27552)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b889dc0fa3eae69a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8160 (liquid_dsp: polyf_expandbinomial_pm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:27552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27552)

- [`audio\dsp\polyf_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L21016)

  Perform root expansion on the polynomial \( P_n(x) = (x-r[0]) (x-r[1]) ... (x-r[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) where \( r[0],r[1],...,r[n-1]\) are the roots of \( P_n(x) \). NOTE: _p has order _n (array is length _n+1)

  **Call shape [`polyf_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L21016):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_expandroots(input__r input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-152)

  Source: [liquid.h:8087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8087) · [LMX adapter: audio.lm2:21004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21004) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:21004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21004)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5dd83397f7fa8c02).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8160 (liquid_dsp: polyf_expandroots)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:21004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21004)

- [`audio\dsp\polyf_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L20610)

  Perform root expansion on the polynomial \( P_n(x) = (xb[0]-a[0]) (xb[1]-a[1])...(xb[n-1]-a[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) NOTE: _p has order _n (array is length _n+1)

  **Call shape [`polyf_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L20610):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_expandroots2(input__a input__b input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-189)

  Source: [liquid.h:8100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8100) · [LMX adapter: audio.lm2:20598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20598) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:20598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20598)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dc05b6d59a6e1fde).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8160 (liquid_dsp: polyf_expandroots2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:20598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20598)

<a id="family-dsp-smatrix"></a>
### Sparse matrices

**Arguments:** `_q` — Processing object with current settings and history; `copy` takes the original object, `reset` resets its state.

- [`audio\dsp\smatrixb_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L31212)

  Print sparse matrix in expanded form to stdout

  **Call shape [`smatrixb_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L31212):**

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

  Source: [liquid.h:8617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8617) · [LMX adapter: audio.lm2:31181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31181) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:31181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31181)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6196b710f0dd35ce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8699 (liquid_dsp: smatrixb_print_expanded)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:31181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31181)

- [`audio\dsp\smatrixf_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L31278)

  Print sparse matrix in expanded form to stdout

  **Call shape [`smatrixf_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L31278):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_print_expanded(input__q)
  ```

  **C implementation:** [smatrix.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-221)

  Source: [liquid.h:8617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8617) · [LMX adapter: audio.lm2:31247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31247) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:31247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31247)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cd854f18266a9ebf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8700 (liquid_dsp: smatrixf_print_expanded)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:31247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31247)

- [`audio\dsp\smatrixi_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L31344)

  Print sparse matrix in expanded form to stdout

  **Call shape [`smatrixi_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L31344):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_print_expanded(input__q)
  ```

  **C implementation:** [smatrix.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-221)

  Source: [liquid.h:8617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8617) · [LMX adapter: audio.lm2:31313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31313) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:31313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31313)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c0c1be50d5c8e567).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8701 (liquid_dsp: smatrixi_print_expanded)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:31313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31313)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
