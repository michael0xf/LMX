# Gain and automatic gain control

Gain and automatic gain control — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio.dsp`.

AGC estimates the input level and adjusts gain. Set its response parameters before supplying samples or blocks. Level estimates, squelch state and current gain can be read from the same object.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4719) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio.dsp\agc_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L4880)

  Copy object including all internal objects and state

  **Call shape [`agc_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L4880):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_copy(input__q)
  ```

  **C implementation:** [agc.proto.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-92)

  Source: [liquid.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-689) · [LMX adapter: audio.lm2:4873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4873) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4873)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9ca5f54760385aab).

  <a id="reading-method-capi_9ca5f54760385aab"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\agc_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L27415)

  Create automatic gain control object.

  **Call shape [`agc_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L27415):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_create()
  ```

  **C implementation:** [agc.proto.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-68)

  Source: [liquid.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-686) · [LMX adapter: audio.lm2:27409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27409) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:27409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27409)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_40b8c998b630a923).

  <a id="reading-method-capi_40b8c998b630a923"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\agc_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4938)

  Destroy object, freeing all internally-allocated memory.

  **Call shape [`agc_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4938):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_destroy(input__q)
  ```

  **C implementation:** [agc.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-105)

  Source: [liquid.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-692) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4931) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4931)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_11e6ab65d53b29ff).

  <a id="reading-method-capi_11e6ab65d53b29ff"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\agc_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9761)

  Execute automatic gain control on an single input sample

  **Call shape [`agc_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9761):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_execute(input__q input__x input__y)
  ```

  **C implementation:** [agc.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-148)

  Source: [liquid.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-707) · [LMX adapter: audio.lm2:9751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9751) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:9751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9751)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_85e6fd8b2f54beaf).

  <a id="reading-method-capi_85e6fd8b2f54beaf"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\agc_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9794)

  Execute automatic gain control on block of samples pointed to by _x and store the result in the array of the same length _y.

  **Call shape [`agc_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9794):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [agc.proto.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-186)

  Source: [liquid.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-715) · [LMX adapter: audio.lm2:9781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9781) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:9781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9781)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9a05cad31cc69bc2).

  <a id="reading-method-capi_9a05cad31cc69bc2"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\agc_crcf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L4891)

  Get the agc object's loop filter bandwidth.

  **Call shape [`agc_crcf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L4891):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_get_bandwidth(input__q)
  ```

  <a id="worked-capi_df1fb95fb188e1e6"></a>
  **LMX example · `agc_crcf_get_bandwidth`**

  Measure how far the result of `agc_crcf_get_bandwidth` lies from `reference`.

  ```lm2
  float:
      observed := audio.dsp\liquid_dsp\agc_crcf_get_bandwidth(_q)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [agc.proto.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-222)

  Source: [liquid.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-745) · [LMX adapter: audio.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4884) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4884)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_df1fb95fb188e1e6).

  <a id="reading-method-capi_df1fb95fb188e1e6"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\agc_crcf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L4898)

  Get the gain value currently being applied to the input signal (linear).

  **Call shape [`agc_crcf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L4898):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_get_gain(input__q)
  ```

  **C implementation:** [agc.proto.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-294)

  Source: [liquid.h:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-773) · [LMX adapter: audio.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4884) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4884)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5f768fc4ff0ebaec).

  <a id="reading-method-capi_5f768fc4ff0ebaec"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\agc_crcf_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L4906)

  Get the agc object's estimated received signal strength indication (RSSI) on the input signal. This is similar to getting the signal level (above), but returns the result in dB rather than on a linear scale.

  **Call shape [`agc_crcf_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L4906):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_get_rssi(input__q)
  ```

  **C implementation:** [agc.proto.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-272)

  Source: [liquid.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-761) · [LMX adapter: audio.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4884) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4884)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8997eba977e187f).

  <a id="reading-method-capi_f8997eba977e187f"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\agc_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L4913)

  Get the output scaling applied to each sample (linear).

  **Call shape [`agc_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L4913):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_get_scale(input__q)
  ```

  **C implementation:** [agc.proto.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-314)

  Source: [liquid.h:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-784) · [LMX adapter: audio.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4884) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4884)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c1f9906791e0610c).

  <a id="reading-method-capi_c1f9906791e0610c"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\agc_crcf_get_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L4920)

  Get the input signal's estimated energy level, relative to unity. The result is a linear value.

  **Call shape [`agc_crcf_get_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L4920):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_get_signal_level(input__q)
  ```

  **C implementation:** [agc.proto.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-249)

  Source: [liquid.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-748) · [LMX adapter: audio.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4884) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4884)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_27f309d936d2560d).

  <a id="reading-method-capi_27f309d936d2560d"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\agc_crcf_init`](../../docs/core_catalog/bindings/audio.lm2#L9776)

  Estimate signal level and initialize internal gain on an input array.

  **Call shape [`agc_crcf_init`](../../docs/core_catalog/bindings/audio.lm2#L9776):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_init(input__q input__x input__n)
  ```

  **C implementation:** [agc.proto.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-336)

  Source: [liquid.h:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-794) · [LMX adapter: audio.lm2:9766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9766) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:9766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9766)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2c15cd95a849daef).

  <a id="reading-method-capi_2c15cd95a849daef"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\agc_crcf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L4945)

  Get lock state of agc object

  **Call shape [`agc_crcf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L4945):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_is_locked(input__q)
  ```

  **C implementation:** [agc.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-216)

  Source: [liquid.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-737) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4931) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4931)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bb1c2ddb97c57bc3).

  <a id="reading-method-capi_bb1c2ddb97c57bc3"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\agc_crcf_lock`](../../docs/core_catalog/bindings/audio.lm2#L4954)

  Lock agc object. When locked, the agc object still makes an estimate of the signal level, but the gain setting is fixed and does not change. This is useful for providing coarse input signal level correction and quickly detecting a packet burst but not distorting signals with amplitude variation due to modulation.

  **Call shape [`agc_crcf_lock`](../../docs/core_catalog/bindings/audio.lm2#L4954):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_lock(input__q)
  ```

  **C implementation:** [agc.proto.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-201)

  Source: [liquid.h:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-726) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4931) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4931)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f5f2124a74db8a01).

  <a id="reading-method-capi_f5f2124a74db8a01"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\agc_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L4962)

  Print object properties to stdout, including received signal strength indication (RSSI), loop bandwidth, lock status, and squelch status.

  **Call shape [`agc_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L4962):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_print(input__q)
  ```

  **C implementation:** [agc.proto.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-114)

  Source: [liquid.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-695) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4931) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4931)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_86bdfebf23e2c25c).

  <a id="reading-method-capi_86bdfebf23e2c25c"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\agc_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L4971)

  Reset internal state of agc object, including gain estimate, input signal level estimate, lock status, and squelch mode If the squelch mode is disabled, it stays disabled, but all enabled modes (e.g. LIQUID_AGC_SQUELCH_TIMEOUT) resets to just LIQUID_AGC_SQUELCH_ENABLED.

  **Call shape [`agc_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L4971):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_reset(input__q)
  ```

  **C implementation:** [agc.proto.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-126)

  Source: [liquid.h:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-700) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4931) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4931)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5ec3c20db2188275).

  <a id="reading-method-capi_5ec3c20db2188275"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\agc_crcf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L9683)

  Set loop filter bandwidth: attack/release time.

  **Call shape [`agc_crcf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L9683):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_set_bandwidth(input__q input__bt)
  ```

  **C implementation:** [agc.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-230)

  Source: [liquid.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-740) · [LMX adapter: audio.lm2:9675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9675) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:9675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9675)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_01ebd02dde14d98b).

  <a id="reading-method-capi_01ebd02dde14d98b"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\agc_crcf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L9695)

  Set the agc object's internal gain by specifying an explicit linear value.

  **Call shape [`agc_crcf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L9695):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_set_gain(input__q input__gain)
  ```

  **C implementation:** [agc.proto.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-300)

  Source: [liquid.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-777) · [LMX adapter: audio.lm2:9687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9687) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:9687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9687)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8e3603bfc0069e58).

  <a id="reading-method-capi_8e3603bfc0069e58"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\agc_crcf_set_rssi`](../../docs/core_catalog/bindings/audio.lm2#L9708)

  Set the agc object's estimated received signal strength indication (RSSI) on the input signal by specifying an explicit value in dB.

  **Call shape [`agc_crcf_set_rssi`](../../docs/core_catalog/bindings/audio.lm2#L9708):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_set_rssi(input__q input__rssi)
  ```

  **C implementation:** [agc.proto.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-278)

  Source: [liquid.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-767) · [LMX adapter: audio.lm2:9699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9699) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:9699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9699)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_20f7f6ede1f05376).

  <a id="reading-method-capi_20f7f6ede1f05376"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\agc_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L9721)

  Set the agc object's output scaling (linear). Note that this does affect the response of the AGC. _gain : gain to apply to input signal, _gain > 0

  **Call shape [`agc_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L9721):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_set_scale(input__q input__scale)
  ```

  **C implementation:** [agc.proto.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-320)

  Source: [liquid.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-787) · [LMX adapter: audio.lm2:9712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9712) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:9712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9712)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5adbf072f03bc616).

  <a id="reading-method-capi_5adbf072f03bc616"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\agc_crcf_set_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L9746)

  Set the agc object's estimate of the input signal by specifying an explicit linear value. This is useful for initializing the agc object with a preliminary estimate of the signal level to help gain convergence.

  **Call shape [`agc_crcf_set_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L9746):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_set_signal_level(input__q input__x2)
  ```

  **C implementation:** [agc.proto.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-255)

  Source: [liquid.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-752) · [LMX adapter: audio.lm2:9737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9737) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:9737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9737)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c43d94fced8c2486).

  <a id="reading-method-capi_c43d94fced8c2486"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\agc_crcf_squelch_disable`](../../docs/core_catalog/bindings/audio.lm2#L4978)

  Disable squelch mode.

  **Call shape [`agc_crcf_squelch_disable`](../../docs/core_catalog/bindings/audio.lm2#L4978):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_squelch_disable(input__q)
  ```

  **C implementation:** [agc.proto.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-367)

  Source: [liquid.h:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-806) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4931) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4931)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_063c2255aa873812).

  <a id="reading-method-capi_063c2255aa873812"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\agc_crcf_squelch_enable`](../../docs/core_catalog/bindings/audio.lm2#L4985)

  Enable squelch mode.

  **Call shape [`agc_crcf_squelch_enable`](../../docs/core_catalog/bindings/audio.lm2#L4985):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_squelch_enable(input__q)
  ```

  **C implementation:** [agc.proto.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-360)

  Source: [liquid.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-803) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4931) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4931)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3e0ef05e99043dfe).

  <a id="reading-method-capi_3e0ef05e99043dfe"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\agc_crcf_squelch_get_status`](../../docs/core_catalog/bindings/audio.lm2#L4992)

  Get squelch status (e.g. LIQUID_AGC_SQUELCH_TIMEOUT)

  **Call shape [`agc_crcf_squelch_get_status`](../../docs/core_catalog/bindings/audio.lm2#L4992):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_squelch_get_status(input__q)
  ```

  **C implementation:** [agc.proto.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-412)

  Source: [liquid.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-830) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4931) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4931)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_96a39eb96a164f91).

  <a id="reading-method-capi_96a39eb96a164f91"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\agc_crcf_squelch_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L4927)

  Get squelch threshold (value in dB)

  **Call shape [`agc_crcf_squelch_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L4927):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_squelch_get_threshold(input__q)
  ```

  **C implementation:** [agc.proto.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-390)

  Source: [liquid.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-818) · [LMX adapter: audio.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4884) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4884)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a3b9d64fe31821b9).

  <a id="reading-method-capi_a3b9d64fe31821b9"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\agc_crcf_squelch_get_timeout`](../../docs/core_catalog/bindings/audio.lm2#L5017)

  Get squelch timeout (number of samples)

  **Call shape [`agc_crcf_squelch_get_timeout`](../../docs/core_catalog/bindings/audio.lm2#L5017):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_squelch_get_timeout(input__q)
  ```

  **C implementation:** [agc.proto.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-406)

  Source: [liquid.h:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-827) · [LMX adapter: audio.lm2:5010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5010) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:5010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5010)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ef1fd705c3d6ff35).

  <a id="reading-method-capi_ef1fd705c3d6ff35"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\agc_crcf_squelch_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L4999)

  Return flag indicating if squelch is enabled or not.

  **Call shape [`agc_crcf_squelch_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L4999):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_squelch_is_enabled(input__q)
  ```

  **C implementation:** [agc.proto.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-374)

  Source: [liquid.h:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-809) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4931) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4931)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ee2544981259552e).

  <a id="reading-method-capi_ee2544981259552e"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\agc_crcf_squelch_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L9733)

  Set threshold for enabling/disabling squelch.

  **Call shape [`agc_crcf_squelch_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L9733):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_squelch_set_threshold(input__q input__thresh)
  ```

  **C implementation:** [agc.proto.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-382)

  Source: [liquid.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-812) · [LMX adapter: audio.lm2:9725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9725) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:9725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9725)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1e5ba5ce25e252e0).

  <a id="reading-method-capi_1e5ba5ce25e252e0"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\agc_crcf_squelch_set_timeout`](../../docs/core_catalog/bindings/audio.lm2#L9807)

  Set timeout before enabling squelch.

  **Call shape [`agc_crcf_squelch_set_timeout`](../../docs/core_catalog/bindings/audio.lm2#L9807):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_squelch_set_timeout(input__q input__timeout)
  ```

  **C implementation:** [agc.proto.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-398)

  Source: [liquid.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-821) · [LMX adapter: audio.lm2:9799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9799) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:9799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9799)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_20bd48464f866837).

  <a id="reading-method-capi_20bd48464f866837"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\agc_crcf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L5006)

  Unlock agc object, and allow amplitude correction to resume.

  **Call shape [`agc_crcf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L5006):**

  ```lm2
  audio.dsp\liquid_dsp\agc_crcf_unlock(input__q)
  ```

  **C implementation:** [agc.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-209)

  Source: [liquid.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-734) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4931) · [liquid.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-834) · [LMX adapter: audio.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-4931)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ac92c8c2b6c8b15a).

  <a id="reading-method-capi_ac92c8c2b6c8b15a"></a>

  [Explore: How checksums help detect damaged data](../read.html?doc=html/reading/checksums.en.md&lang=en)

- [`audio.dsp\agc_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5029)

  Copy object including all internal objects and state

  **Call shape [`agc_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5029):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_copy(input__q)
  ```

  **C implementation:** [agc.proto.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-92)

  Source: [liquid.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-689) · [LMX adapter: audio.lm2:5022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5022) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5022)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_392c44362f3118b2).

  <a id="reading-method-capi_392c44362f3118b2"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\agc_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L27424)

  Create automatic gain control object.

  **Call shape [`agc_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L27424):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_create()
  ```

  **C implementation:** [agc.proto.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-68)

  Source: [liquid.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-686) · [LMX adapter: audio.lm2:27418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27418) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:27418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27418)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_67b76d002ef4dc5b).

  <a id="reading-method-capi_67b76d002ef4dc5b"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\agc_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5087)

  Destroy object, freeing all internally-allocated memory.

  **Call shape [`agc_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5087):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_destroy(input__q)
  ```

  **C implementation:** [agc.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-105)

  Source: [liquid.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-692) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5080) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5080)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9bd657efed8f0b6b).

  <a id="reading-method-capi_9bd657efed8f0b6b"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\agc_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9898)

  Execute automatic gain control on an single input sample

  **Call shape [`agc_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L9898):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_execute(input__q input__x input__y)
  ```

  **C implementation:** [agc.proto.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-148)

  Source: [liquid.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-707) · [LMX adapter: audio.lm2:9888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9888) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:9888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9888)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_777e1a4b14159a51).

  <a id="reading-method-capi_777e1a4b14159a51"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\agc_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9931)

  Execute automatic gain control on block of samples pointed to by _x and store the result in the array of the same length _y.

  **Call shape [`agc_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L9931):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [agc.proto.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-186)

  Source: [liquid.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-715) · [LMX adapter: audio.lm2:9918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9918) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:9918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9918)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9fa00595c4b82095).

  <a id="reading-method-capi_9fa00595c4b82095"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\agc_rrrf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L5040)

  Get the agc object's loop filter bandwidth.

  **Call shape [`agc_rrrf_get_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L5040):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_get_bandwidth(input__q)
  ```

  **C implementation:** [agc.proto.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-222)

  Source: [liquid.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-745) · [LMX adapter: audio.lm2:5033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5033) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5033)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a9973611e945840e).

  <a id="reading-method-capi_a9973611e945840e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\agc_rrrf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L5047)

  Get the gain value currently being applied to the input signal (linear).

  **Call shape [`agc_rrrf_get_gain`](../../docs/core_catalog/bindings/audio.lm2#L5047):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_get_gain(input__q)
  ```

  **C implementation:** [agc.proto.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-294)

  Source: [liquid.h:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-773) · [LMX adapter: audio.lm2:5033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5033) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5033)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8b2a7b291e4d852).

  <a id="reading-method-capi_f8b2a7b291e4d852"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\agc_rrrf_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L5055)

  Get the agc object's estimated received signal strength indication (RSSI) on the input signal. This is similar to getting the signal level (above), but returns the result in dB rather than on a linear scale.

  **Call shape [`agc_rrrf_get_rssi`](../../docs/core_catalog/bindings/audio.lm2#L5055):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_get_rssi(input__q)
  ```

  **C implementation:** [agc.proto.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-272)

  Source: [liquid.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-761) · [LMX adapter: audio.lm2:5033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5033) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5033)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2e0e9f57da12e033).

  <a id="reading-method-capi_2e0e9f57da12e033"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\agc_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L5062)

  Get the output scaling applied to each sample (linear).

  **Call shape [`agc_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L5062):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_get_scale(input__q)
  ```

  **C implementation:** [agc.proto.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-314)

  Source: [liquid.h:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-784) · [LMX adapter: audio.lm2:5033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5033) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5033)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d45d3234ec90860).

  <a id="reading-method-capi_2d45d3234ec90860"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\agc_rrrf_get_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L5069)

  Get the input signal's estimated energy level, relative to unity. The result is a linear value.

  **Call shape [`agc_rrrf_get_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L5069):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_get_signal_level(input__q)
  ```

  **C implementation:** [agc.proto.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-249)

  Source: [liquid.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-748) · [LMX adapter: audio.lm2:5033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5033) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5033)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a423c9fdfcdffed8).

  <a id="reading-method-capi_a423c9fdfcdffed8"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\agc_rrrf_init`](../../docs/core_catalog/bindings/audio.lm2#L9913)

  Estimate signal level and initialize internal gain on an input array.

  **Call shape [`agc_rrrf_init`](../../docs/core_catalog/bindings/audio.lm2#L9913):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_init(input__q input__x input__n)
  ```

  **C implementation:** [agc.proto.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-336)

  Source: [liquid.h:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-794) · [LMX adapter: audio.lm2:9903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9903) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:9903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9903)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9af7e08852c96a5a).

  <a id="reading-method-capi_9af7e08852c96a5a"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\agc_rrrf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L5094)

  Get lock state of agc object

  **Call shape [`agc_rrrf_is_locked`](../../docs/core_catalog/bindings/audio.lm2#L5094):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_is_locked(input__q)
  ```

  **C implementation:** [agc.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-216)

  Source: [liquid.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-737) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5080) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5080)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_14695f2f068ee4ad).

  <a id="reading-method-capi_14695f2f068ee4ad"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\agc_rrrf_lock`](../../docs/core_catalog/bindings/audio.lm2#L5103)

  Lock agc object. When locked, the agc object still makes an estimate of the signal level, but the gain setting is fixed and does not change. This is useful for providing coarse input signal level correction and quickly detecting a packet burst but not distorting signals with amplitude variation due to modulation.

  **Call shape [`agc_rrrf_lock`](../../docs/core_catalog/bindings/audio.lm2#L5103):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_lock(input__q)
  ```

  **C implementation:** [agc.proto.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-201)

  Source: [liquid.h:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-726) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5080) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5080)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dc10dcd24e93941d).

  <a id="reading-method-capi_dc10dcd24e93941d"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\agc_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5111)

  Print object properties to stdout, including received signal strength indication (RSSI), loop bandwidth, lock status, and squelch status.

  **Call shape [`agc_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5111):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_print(input__q)
  ```

  **C implementation:** [agc.proto.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-114)

  Source: [liquid.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-695) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5080) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5080)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e3dd8ec60d301727).

  <a id="reading-method-capi_e3dd8ec60d301727"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\agc_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5120)

  Reset internal state of agc object, including gain estimate, input signal level estimate, lock status, and squelch mode If the squelch mode is disabled, it stays disabled, but all enabled modes (e.g. LIQUID_AGC_SQUELCH_TIMEOUT) resets to just LIQUID_AGC_SQUELCH_ENABLED.

  **Call shape [`agc_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5120):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_reset(input__q)
  ```

  **C implementation:** [agc.proto.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-126)

  Source: [liquid.h:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-700) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5080) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5080)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ccf1e930300b6bb8).

  <a id="reading-method-capi_ccf1e930300b6bb8"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\agc_rrrf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L9820)

  Set loop filter bandwidth: attack/release time.

  **Call shape [`agc_rrrf_set_bandwidth`](../../docs/core_catalog/bindings/audio.lm2#L9820):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_set_bandwidth(input__q input__bt)
  ```

  **C implementation:** [agc.proto.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-230)

  Source: [liquid.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-740) · [LMX adapter: audio.lm2:9812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9812) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:9812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9812)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0fe37082d49eda7f).

  <a id="reading-method-capi_0fe37082d49eda7f"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\agc_rrrf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L9832)

  Set the agc object's internal gain by specifying an explicit linear value.

  **Call shape [`agc_rrrf_set_gain`](../../docs/core_catalog/bindings/audio.lm2#L9832):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_set_gain(input__q input__gain)
  ```

  **C implementation:** [agc.proto.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-300)

  Source: [liquid.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-777) · [LMX adapter: audio.lm2:9824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9824) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:9824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9824)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b484c644064579ab).

  <a id="reading-method-capi_b484c644064579ab"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\agc_rrrf_set_rssi`](../../docs/core_catalog/bindings/audio.lm2#L9845)

  Set the agc object's estimated received signal strength indication (RSSI) on the input signal by specifying an explicit value in dB.

  **Call shape [`agc_rrrf_set_rssi`](../../docs/core_catalog/bindings/audio.lm2#L9845):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_set_rssi(input__q input__rssi)
  ```

  **C implementation:** [agc.proto.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-278)

  Source: [liquid.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-767) · [LMX adapter: audio.lm2:9836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9836) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:9836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9836)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_32ba7fe768e33f7c).

  <a id="reading-method-capi_32ba7fe768e33f7c"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\agc_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L9858)

  Set the agc object's output scaling (linear). Note that this does affect the response of the AGC. _gain : gain to apply to input signal, _gain > 0

  **Call shape [`agc_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L9858):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_set_scale(input__q input__scale)
  ```

  **C implementation:** [agc.proto.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-320)

  Source: [liquid.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-787) · [LMX adapter: audio.lm2:9849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9849) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:9849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9849)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f1e84fd68142d9a0).

  <a id="reading-method-capi_f1e84fd68142d9a0"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\agc_rrrf_set_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L9883)

  Set the agc object's estimate of the input signal by specifying an explicit linear value. This is useful for initializing the agc object with a preliminary estimate of the signal level to help gain convergence.

  **Call shape [`agc_rrrf_set_signal_level`](../../docs/core_catalog/bindings/audio.lm2#L9883):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_set_signal_level(input__q input__x2)
  ```

  **C implementation:** [agc.proto.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-255)

  Source: [liquid.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-752) · [LMX adapter: audio.lm2:9874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9874) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:9874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9874)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e997616d6cbb8a4f).

  <a id="reading-method-capi_e997616d6cbb8a4f"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\agc_rrrf_squelch_disable`](../../docs/core_catalog/bindings/audio.lm2#L5127)

  Disable squelch mode.

  **Call shape [`agc_rrrf_squelch_disable`](../../docs/core_catalog/bindings/audio.lm2#L5127):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_squelch_disable(input__q)
  ```

  **C implementation:** [agc.proto.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-367)

  Source: [liquid.h:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-806) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5080) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5080)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_74970463b67504b9).

  <a id="reading-method-capi_74970463b67504b9"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\agc_rrrf_squelch_enable`](../../docs/core_catalog/bindings/audio.lm2#L5134)

  Enable squelch mode.

  **Call shape [`agc_rrrf_squelch_enable`](../../docs/core_catalog/bindings/audio.lm2#L5134):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_squelch_enable(input__q)
  ```

  **C implementation:** [agc.proto.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-360)

  Source: [liquid.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-803) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5080) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5080)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d2e18ec32ee035df).

  <a id="reading-method-capi_d2e18ec32ee035df"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\agc_rrrf_squelch_get_status`](../../docs/core_catalog/bindings/audio.lm2#L5141)

  Get squelch status (e.g. LIQUID_AGC_SQUELCH_TIMEOUT)

  **Call shape [`agc_rrrf_squelch_get_status`](../../docs/core_catalog/bindings/audio.lm2#L5141):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_squelch_get_status(input__q)
  ```

  **C implementation:** [agc.proto.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-412)

  Source: [liquid.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-830) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5080) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5080)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ad0d7a66bf21d06a).

  <a id="reading-method-capi_ad0d7a66bf21d06a"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\agc_rrrf_squelch_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L5076)

  Get squelch threshold (value in dB)

  **Call shape [`agc_rrrf_squelch_get_threshold`](../../docs/core_catalog/bindings/audio.lm2#L5076):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_squelch_get_threshold(input__q)
  ```

  **C implementation:** [agc.proto.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-390)

  Source: [liquid.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-818) · [LMX adapter: audio.lm2:5033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5033) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5033)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_11bac9c61c2d598e).

  <a id="reading-method-capi_11bac9c61c2d598e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\agc_rrrf_squelch_get_timeout`](../../docs/core_catalog/bindings/audio.lm2#L5166)

  Get squelch timeout (number of samples)

  **Call shape [`agc_rrrf_squelch_get_timeout`](../../docs/core_catalog/bindings/audio.lm2#L5166):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_squelch_get_timeout(input__q)
  ```

  **C implementation:** [agc.proto.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-406)

  Source: [liquid.h:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-827) · [LMX adapter: audio.lm2:5159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5159) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5159)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1a6bc5958137d657).

  <a id="reading-method-capi_1a6bc5958137d657"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\agc_rrrf_squelch_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L5148)

  Return flag indicating if squelch is enabled or not.

  **Call shape [`agc_rrrf_squelch_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L5148):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_squelch_is_enabled(input__q)
  ```

  **C implementation:** [agc.proto.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-374)

  Source: [liquid.h:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-809) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5080) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5080)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c14ddc5668e61563).

  <a id="reading-method-capi_c14ddc5668e61563"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\agc_rrrf_squelch_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L9870)

  Set threshold for enabling/disabling squelch.

  **Call shape [`agc_rrrf_squelch_set_threshold`](../../docs/core_catalog/bindings/audio.lm2#L9870):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_squelch_set_threshold(input__q input__thresh)
  ```

  **C implementation:** [agc.proto.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-382)

  Source: [liquid.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-812) · [LMX adapter: audio.lm2:9862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9862) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:9862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9862)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_50ad8a0705f6f857).

  <a id="reading-method-capi_50ad8a0705f6f857"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\agc_rrrf_squelch_set_timeout`](../../docs/core_catalog/bindings/audio.lm2#L9944)

  Set timeout before enabling squelch.

  **Call shape [`agc_rrrf_squelch_set_timeout`](../../docs/core_catalog/bindings/audio.lm2#L9944):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_squelch_set_timeout(input__q input__timeout)
  ```

  **C implementation:** [agc.proto.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-398)

  Source: [liquid.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-821) · [LMX adapter: audio.lm2:9936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9936) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:9936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9936)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1634f84769b59f14).

  <a id="reading-method-capi_1634f84769b59f14"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\agc_rrrf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L5155)

  Unlock agc object, and allow amplitude correction to resume.

  **Call shape [`agc_rrrf_unlock`](../../docs/core_catalog/bindings/audio.lm2#L5155):**

  ```lm2
  audio.dsp\liquid_dsp\agc_rrrf_unlock(input__q)
  ```

  **C implementation:** [agc.proto.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fagc%2Fsrc%2Fagc.proto.c&lang=en#line-209)

  Source: [liquid.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-734) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5080) · [liquid.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-835) · [LMX adapter: audio.lm2:5080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5080)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0daa6ddfafebe3e0).

  <a id="reading-method-capi_0daa6ddfafebe3e0"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

<a id="family-dsp-compand"></a>
### μ-law compression and expansion

| Arguments | Meaning and use |
| --- | --- |
| `_x`, `_y` | Input value and complex-result destination; real-valued forms return the result by value. |
| `_mu` | Compander parameter μ controlling compression/expansion nonlinearity. |

- [`audio.dsp\compress_cf_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L16370)

  **Call shape [`compress_cf_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L16370):**

  ```lm2
  audio.dsp\liquid_dsp\compress_cf_mulaw(input__x input__mu input__y)
  ```

  **C implementation:** [compand.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fcompand.c&lang=en#line-59)

  Source: [liquid.h:10408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10408) · [LMX adapter: audio.lm2:16361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16361)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2410bc30ed192fc0).

  <a id="reading-method-capi_2410bc30ed192fc0"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\compress_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L8380)

  MODULE : quantization

  **Call shape [`compress_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L8380):**

  ```lm2
  audio.dsp\liquid_dsp\compress_mulaw(input__x input__mu)
  ```

  <a id="worked-capi_bf76420926511032"></a>
  **LMX example · `compress_mulaw`**

  Measure how far the result of `compress_mulaw` lies from `reference`.

  ```lm2
  float:
      observed := audio.dsp\liquid_dsp\compress_mulaw(_x _mu)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [compand.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fcompand.c&lang=en#line-35)

  Source: [liquid.h:10401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10401) · [LMX adapter: audio.lm2:8373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8373) · [liquid.h:10405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10405) · [LMX adapter: audio.lm2:8373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8373)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bf76420926511032).

  <a id="reading-method-capi_bf76420926511032"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\expand_cf_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L16383)

  **Call shape [`expand_cf_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L16383):**

  ```lm2
  audio.dsp\liquid_dsp\expand_cf_mulaw(input__y input__mu input__x)
  ```

  **C implementation:** [compand.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fcompand.c&lang=en#line-69)

  Source: [liquid.h:10409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10409) · [LMX adapter: audio.lm2:16374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16374)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6142dbba148af47c).

  <a id="reading-method-capi_6142dbba148af47c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\expand_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L8386)

  **Call shape [`expand_mulaw`](../../docs/core_catalog/bindings/audio.lm2#L8386):**

  ```lm2
  audio.dsp\liquid_dsp\expand_mulaw(input__x input__mu)
  ```

  **C implementation:** [compand.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fquantization%2Fsrc%2Fcompand.c&lang=en#line-47)

  Source: [liquid.h:10406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10406) · [LMX adapter: audio.lm2:8373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8373)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5067ee5f67e17c2d).

  <a id="reading-method-capi_5067ee5f67e17c2d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

<a id="family-dsp-polynomial"></a>
### Polynomials

| Arguments | Meaning and use |
| --- | --- |
| `_n`, `_m`, `_k` | Number of factors used to construct the polynomial. For `(1+x)^_m(1−x)^_k`, degree is `_m+_k`. |
| `_r`, `_a`, `_b` | Roots or coefficients of factors `x×_b[i]−_a[i]`. |
| `_p` | Output coefficients in ascending powers; their count is one greater than the polynomial degree. |

- [`audio.dsp\poly_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L25057)

  Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n (coefficients has length n+1)

  **Call shape [`poly_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L25057):**

  ```lm2
  audio.dsp\liquid_dsp\poly_expandbinomial(input__n input__p)
  ```

  <a id="worked-capi_65c9d73b858c37f4"></a>
  **LMX example · `poly_expandbinomial`**

  Compare the result of `poly_expandbinomial` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := audio.dsp\liquid_dsp\poly_expandbinomial(_n _p)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [poly.expand.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-37)

  Source: [liquid.h:8065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8065) · [LMX adapter: audio.lm2:25048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25048) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:25048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25048)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_65c9d73b858c37f4).

  <a id="reading-method-capi_65c9d73b858c37f4"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\poly_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L26080)

  Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n=m+k (array is length n+1)

  **Call shape [`poly_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L26080):**

  ```lm2
  audio.dsp\liquid_dsp\poly_expandbinomial_pm(input__m input__k input__p)
  ```

  **C implementation:** [poly.expand.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-66)

  Source: [liquid.h:8075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8075) · [LMX adapter: audio.lm2:26070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26070) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:26070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26070)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cf31fcc409ae8deb).

  <a id="reading-method-capi_cf31fcc409ae8deb"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\poly_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L18625)

  Perform root expansion on the polynomial \( P_n(x) = (x-r[0]) (x-r[1]) ... (x-r[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) where \( r[0],r[1],...,r[n-1]\) are the roots of \( P_n(x) \). NOTE: _p has order _n (array is length _n+1)

  **Call shape [`poly_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L18625):**

  ```lm2
  audio.dsp\liquid_dsp\poly_expandroots(input__r input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-152)

  Source: [liquid.h:8087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8087) · [LMX adapter: audio.lm2:18613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18613) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:18613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18613)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2912f5c7a38aea1d).

  <a id="reading-method-capi_2912f5c7a38aea1d"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\poly_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L18532)

  Perform root expansion on the polynomial \( P_n(x) = (xb[0]-a[0]) (xb[1]-a[1])...(xb[n-1]-a[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) NOTE: _p has order _n (array is length _n+1)

  **Call shape [`poly_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L18532):**

  ```lm2
  audio.dsp\liquid_dsp\poly_expandroots2(input__a input__b input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-189)

  Source: [liquid.h:8100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8100) · [LMX adapter: audio.lm2:18520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18520) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:18520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-18520)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9aeb8e442ba028e8).

  <a id="reading-method-capi_9aeb8e442ba028e8"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\polyc_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L25335)

  Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n (coefficients has length n+1)

  **Call shape [`polyc_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L25335):**

  ```lm2
  audio.dsp\liquid_dsp\polyc_expandbinomial(input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-37)

  Source: [liquid.h:8065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8065) · [LMX adapter: audio.lm2:25326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25326) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:25326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25326)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8c49fca7860a932c).

  <a id="reading-method-capi_8c49fca7860a932c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\polyc_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L26203)

  Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n=m+k (array is length n+1)

  **Call shape [`polyc_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L26203):**

  ```lm2
  audio.dsp\liquid_dsp\polyc_expandbinomial_pm(input__m input__k input__p)
  ```

  **C implementation:** [poly.expand.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-66)

  Source: [liquid.h:8075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8075) · [LMX adapter: audio.lm2:26193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26193) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:26193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26193)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3b74d266d1865e67).

  <a id="reading-method-capi_3b74d266d1865e67"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\polyc_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L20347)

  Perform root expansion on the polynomial \( P_n(x) = (x-r[0]) (x-r[1]) ... (x-r[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) where \( r[0],r[1],...,r[n-1]\) are the roots of \( P_n(x) \). NOTE: _p has order _n (array is length _n+1)

  **Call shape [`polyc_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L20347):**

  ```lm2
  audio.dsp\liquid_dsp\polyc_expandroots(input__r input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-152)

  Source: [liquid.h:8087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8087) · [LMX adapter: audio.lm2:20335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20335) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:20335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20335)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3202440e92879b4c).

  <a id="reading-method-capi_3202440e92879b4c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\polyc_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L20258)

  Perform root expansion on the polynomial \( P_n(x) = (xb[0]-a[0]) (xb[1]-a[1])...(xb[n-1]-a[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) NOTE: _p has order _n (array is length _n+1)

  **Call shape [`polyc_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L20258):**

  ```lm2
  audio.dsp\liquid_dsp\polyc_expandroots2(input__a input__b input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-189)

  Source: [liquid.h:8100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8100) · [LMX adapter: audio.lm2:20246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20246) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:20246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20246)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_46f522c4d41695c9).

  <a id="reading-method-capi_46f522c4d41695c9"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\polycf_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L25349)

  Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n (coefficients has length n+1)

  **Call shape [`polycf_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L25349):**

  ```lm2
  audio.dsp\liquid_dsp\polycf_expandbinomial(input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-37)

  Source: [liquid.h:8065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8065) · [LMX adapter: audio.lm2:25340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25340) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:25340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25340)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3833e64c650c9ba2).

  <a id="reading-method-capi_3833e64c650c9ba2"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\polycf_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L26218)

  Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n=m+k (array is length n+1)

  **Call shape [`polycf_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L26218):**

  ```lm2
  audio.dsp\liquid_dsp\polycf_expandbinomial_pm(input__m input__k input__p)
  ```

  **C implementation:** [poly.expand.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-66)

  Source: [liquid.h:8075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8075) · [LMX adapter: audio.lm2:26208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26208) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:26208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26208)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d9cf475e4b6015cb).

  <a id="reading-method-capi_d9cf475e4b6015cb"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\polycf_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L21336)

  Perform root expansion on the polynomial \( P_n(x) = (x-r[0]) (x-r[1]) ... (x-r[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) where \( r[0],r[1],...,r[n-1]\) are the roots of \( P_n(x) \). NOTE: _p has order _n (array is length _n+1)

  **Call shape [`polycf_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L21336):**

  ```lm2
  audio.dsp\liquid_dsp\polycf_expandroots(input__r input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-152)

  Source: [liquid.h:8087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8087) · [LMX adapter: audio.lm2:21324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21324) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:21324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21324)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c0d20a0fecb7d73b).

  <a id="reading-method-capi_c0d20a0fecb7d73b"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\polycf_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L20909)

  Perform root expansion on the polynomial \( P_n(x) = (xb[0]-a[0]) (xb[1]-a[1])...(xb[n-1]-a[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) NOTE: _p has order _n (array is length _n+1)

  **Call shape [`polycf_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L20909):**

  ```lm2
  audio.dsp\liquid_dsp\polycf_expandroots2(input__a input__b input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-189)

  Source: [liquid.h:8100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8100) · [LMX adapter: audio.lm2:20897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20897) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:20897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20897)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_59d942ac2f4f6003).

  <a id="reading-method-capi_59d942ac2f4f6003"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\polyf_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L25071)

  Perform binomial expansion on the polynomial \( P_n(x) = (1+x)^n \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n (coefficients has length n+1)

  **Call shape [`polyf_expandbinomial`](../../docs/core_catalog/bindings/audio.lm2#L25071):**

  ```lm2
  audio.dsp\liquid_dsp\polyf_expandbinomial(input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-37)

  Source: [liquid.h:8065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8065) · [LMX adapter: audio.lm2:25062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25062) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:25062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25062)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d1d5b5ac77b5e85c).

  <a id="reading-method-capi_d1d5b5ac77b5e85c"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\polyf_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L26095)

  Perform positive/negative binomial expansion on the polynomial \( P_n(x) = (1+x)^m (1-x)^k \) as \( P_n(x) = p[0] + p[1]x + p[2]x^2 + ... + p[n]x^n \) NOTE: _p has order n=m+k (array is length n+1)

  **Call shape [`polyf_expandbinomial_pm`](../../docs/core_catalog/bindings/audio.lm2#L26095):**

  ```lm2
  audio.dsp\liquid_dsp\polyf_expandbinomial_pm(input__m input__k input__p)
  ```

  **C implementation:** [poly.expand.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-66)

  Source: [liquid.h:8075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8075) · [LMX adapter: audio.lm2:26085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26085) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:26085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26085)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b889dc0fa3eae69a).

  <a id="reading-method-capi_b889dc0fa3eae69a"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\polyf_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L19549)

  Perform root expansion on the polynomial \( P_n(x) = (x-r[0]) (x-r[1]) ... (x-r[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) where \( r[0],r[1],...,r[n-1]\) are the roots of \( P_n(x) \). NOTE: _p has order _n (array is length _n+1)

  **Call shape [`polyf_expandroots`](../../docs/core_catalog/bindings/audio.lm2#L19549):**

  ```lm2
  audio.dsp\liquid_dsp\polyf_expandroots(input__r input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-152)

  Source: [liquid.h:8087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8087) · [LMX adapter: audio.lm2:19537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19537) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:19537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19537)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5dd83397f7fa8c02).

  <a id="reading-method-capi_5dd83397f7fa8c02"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\polyf_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L19143)

  Perform root expansion on the polynomial \( P_n(x) = (xb[0]-a[0]) (xb[1]-a[1])...(xb[n-1]-a[n-1]) \) as \( P_n(x) = p[0] + p[1]x + ... + p[n]x^n \) NOTE: _p has order _n (array is length _n+1)

  **Call shape [`polyf_expandroots2`](../../docs/core_catalog/bindings/audio.lm2#L19143):**

  ```lm2
  audio.dsp\liquid_dsp\polyf_expandroots2(input__a input__b input__n input__p)
  ```

  **C implementation:** [poly.expand.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-189)

  Source: [liquid.h:8100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8100) · [LMX adapter: audio.lm2:19131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19131) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:19131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19131)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dc05b6d59a6e1fde).

  <a id="reading-method-capi_dc05b6d59a6e1fde"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

<a id="family-dsp-smatrix"></a>
### Sparse matrices

**Arguments:** `_q` — Processing object with current settings and history; `copy` takes the original object, `reset` resets its state.

- [`audio.dsp\smatrixb_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L29241)

  Print sparse matrix in expanded form to stdout

  **Call shape [`smatrixb_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L29241):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixb_print_expanded(input__q)
  ```

  <a id="worked-capi_6196b710f0dd35ce"></a>
  **LMX example · `smatrixb_print_expanded`**

  Compare the result of `smatrixb_print_expanded` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := audio.dsp\liquid_dsp\smatrixb_print_expanded(_q)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [smatrix.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-221)

  Source: [liquid.h:8617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8617) · [LMX adapter: audio.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29210) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:29210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29210)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6196b710f0dd35ce).

  <a id="reading-method-capi_6196b710f0dd35ce"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\smatrixf_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L29295)

  Print sparse matrix in expanded form to stdout

  **Call shape [`smatrixf_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L29295):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixf_print_expanded(input__q)
  ```

  **C implementation:** [smatrix.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-221)

  Source: [liquid.h:8617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8617) · [LMX adapter: audio.lm2:29264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29264) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:29264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29264)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cd854f18266a9ebf).

  <a id="reading-method-capi_cd854f18266a9ebf"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\smatrixi_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L29349)

  Print sparse matrix in expanded form to stdout

  **Call shape [`smatrixi_print_expanded`](../../docs/core_catalog/bindings/audio.lm2#L29349):**

  ```lm2
  audio.dsp\liquid_dsp\smatrixi_print_expanded(input__q)
  ```

  **C implementation:** [smatrix.proto.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-221)

  Source: [liquid.h:8617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8617) · [LMX adapter: audio.lm2:29318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29318) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:29318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29318)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c0c1be50d5c8e567).

  <a id="reading-method-capi_c0c1be50d5c8e567"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
