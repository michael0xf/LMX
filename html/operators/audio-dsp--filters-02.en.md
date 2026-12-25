# Filters — 2

Filters — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio.dsp`.

An IIR filter uses feedback and retains internal state. SOS variants represent it as a cascade of second-order sections; order-statistic filters select a result from a sample window. Prepare an object once for successive processing of a stream.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4719) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-filters"></a>
## Filters

Design filters and process sample sequences.


<a id="family-dsp-iirdecim"></a>
### IIR decimation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | One output sample requires M input samples. In `execute_block`, `_n` counts outputs: input `_n×M`, output `_n`. |
| `_b`, `_nb`, `_a`, `_na` | IIR numerator and denominator coefficients with separate lengths `_nb` and `_na`. |
| `_M` | Integer sample-rate change factor. |
| `_ftype` | Prototype type; for pulse-shaping filters, `_k` is samples per symbol, `_m` delay in symbols, `_beta` roll-off, and `_dt`/`_mu` a fractional-sample offset. |
| `_fc`, `_f0`, `_as`, `_ap` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |

- [`audio.dsp\iirdecim_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L8997)

  Copy object including all internal objects and state

  **Call shape [`iirdecim_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L8997):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_cccf_copy(input__q)
  ```

  <a id="worked-capi_f951827394502537"></a>
  **LMX example · `iirdecim_cccf_copy`**

  Collect the inputs of `iirdecim_cccf_copy` in one method description.

  ```lm2
  ReadIirdecimCccfCopy:
      _q :audio.dsp\liquid_dsp\iirdecim_cccf
      return: audio.dsp\liquid_dsp\iirdecim_cccf
      run:
          return: audio.dsp\liquid_dsp\iirdecim_cccf_copy(_q)
  ```

  Calling `run` yields a `iirdecim_cccf` value that another method of the same input type can receive.

  **C implementation:** [iirdecim.proto.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-113)

  Source: [liquid.h:4704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4704) · [LMX adapter: audio.lm2:8991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8991) · [liquid.h:4750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4750) · [LMX adapter: audio.lm2:8991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8991)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f951827394502537).

  <a id="reading-method-capi_f951827394502537"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdecim_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25508)

  Create infinite impulse response decimator from external coefficients. Note that the number of feed-forward and feed-back coefficients do not need to be equal, but they do need to be non-zero. Furthermore, the first feed-back coefficient \(a_0\) cannot be equal to zero, otherwise the filter will be invalid as this value is factored out from all coefficients. For stability reasons the number of coefficients should reasonably not exceed about 8 for single-precision floating-point.

  **Call shape [`iirdecim_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25508):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_cccf_create(input__M input__b input__nb input__a input__na)
  ```

  **C implementation:** [iirdecim.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-47)

  Source: [liquid.h:4657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4657) · [LMX adapter: audio.lm2:25491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25491) · [liquid.h:4750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4750) · [LMX adapter: audio.lm2:25491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25491)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0d0772737af82254).

  <a id="reading-method-capi_0d0772737af82254"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdecim_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30363)

  Create decimator object with default Butterworth prototype

  **Call shape [`iirdecim_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30363):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_cccf_create_default(input__M input__order)
  ```

  **C implementation:** [iirdecim.proto.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-71)

  Source: [liquid.h:4677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4677) · [LMX adapter: audio.lm2:30356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30356) · [liquid.h:4750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4750) · [LMX adapter: audio.lm2:30356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30356)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ec41918f1e88f498).

  <a id="reading-method-capi_ec41918f1e88f498"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdecim_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L24928)

  Create IIR decimator from prototype

  **Call shape [`iirdecim_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L24928):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_cccf_create_prototype(input__M input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  **C implementation:** [iirdecim.proto.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-87)

  Source: [liquid.h:4683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4683) · [LMX adapter: audio.lm2:24909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24909) · [liquid.h:4750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4750) · [LMX adapter: audio.lm2:24909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24909)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ead4581a7806ead8).

  <a id="reading-method-capi_ead4581a7806ead8"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdecim_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9007)

  Destroy decimator object and free internal memory

  **Call shape [`iirdecim_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9007):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_cccf_destroy(input__q)
  ```

  **C implementation:** [iirdecim.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-129)

  Source: [liquid.h:4707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4707) · [LMX adapter: audio.lm2:9001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9001) · [liquid.h:4750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4750) · [LMX adapter: audio.lm2:9001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9001)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_184e465fd2afb17e).

  <a id="reading-method-capi_184e465fd2afb17e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdecim_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14839)

  Execute decimator on _M input samples

  **Call shape [`iirdecim_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14839):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_cccf_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirdecim.proto.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-154)

  Source: [liquid.h:4716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4716) · [LMX adapter: audio.lm2:14830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14830) · [liquid.h:4750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4750) · [LMX adapter: audio.lm2:14830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14830)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f4b8b1a51f239353).

  <a id="reading-method-capi_f4b8b1a51f239353"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdecim_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14856)

  Execute decimator on block of _n*_M input samples

  **Call shape [`iirdecim_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14856):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_cccf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [iirdecim.proto.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-176)

  Source: [liquid.h:4724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4724) · [LMX adapter: audio.lm2:14844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14844) · [liquid.h:4750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4750) · [LMX adapter: audio.lm2:14844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14844)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_50a3c8ab8e5e21d3).

  <a id="reading-method-capi_50a3c8ab8e5e21d3"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdecim_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L14825)

  Compute and return group delay of object

  **Call shape [`iirdecim_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L14825):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_cccf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [iirdecim.proto.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-192)

  Source: [liquid.h:4734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4734) · [LMX adapter: audio.lm2:14817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14817) · [liquid.h:4750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4750) · [LMX adapter: audio.lm2:14817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14817)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_75589827200d679b).

  <a id="reading-method-capi_75589827200d679b"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdecim_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L9013)

  Print decimator object internals

  **Call shape [`iirdecim_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L9013):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_cccf_print(input__q)
  ```

  **C implementation:** [iirdecim.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-137)

  Source: [liquid.h:4710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4710) · [LMX adapter: audio.lm2:9001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9001) · [liquid.h:4750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4750) · [LMX adapter: audio.lm2:9001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9001)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_35416d1127c0cc83).

  <a id="reading-method-capi_35416d1127c0cc83"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdecim_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9019)

  Reset decimator object

  **Call shape [`iirdecim_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9019):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_cccf_reset(input__q)
  ```

  **C implementation:** [iirdecim.proto.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-144)

  Source: [liquid.h:4713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4713) · [LMX adapter: audio.lm2:9001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9001) · [liquid.h:4750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4750) · [LMX adapter: audio.lm2:9001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9001)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_99141d900c87ef16).

  <a id="reading-method-capi_99141d900c87ef16"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdecim_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9030)

  Copy object including all internal objects and state

  **Call shape [`iirdecim_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9030):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_crcf_copy(input__q)
  ```

  **C implementation:** [iirdecim.proto.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-113)

  Source: [liquid.h:4704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4704) · [LMX adapter: audio.lm2:9024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9024) · [liquid.h:4745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4745) · [LMX adapter: audio.lm2:9024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9024)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aec6f13b9db4b728).

  <a id="reading-method-capi_aec6f13b9db4b728"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdecim_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L25258)

  Create infinite impulse response decimator from external coefficients. Note that the number of feed-forward and feed-back coefficients do not need to be equal, but they do need to be non-zero. Furthermore, the first feed-back coefficient \(a_0\) cannot be equal to zero, otherwise the filter will be invalid as this value is factored out from all coefficients. For stability reasons the number of coefficients should reasonably not exceed about 8 for single-precision floating-point.

  **Call shape [`iirdecim_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L25258):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_crcf_create(input__M input__b input__nb input__a input__na)
  ```

  **C implementation:** [iirdecim.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-47)

  Source: [liquid.h:4657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4657) · [LMX adapter: audio.lm2:25241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25241) · [liquid.h:4745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4745) · [LMX adapter: audio.lm2:25241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25241)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_94d93cf139439260).

  <a id="reading-method-capi_94d93cf139439260"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdecim_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30374)

  Create decimator object with default Butterworth prototype

  **Call shape [`iirdecim_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30374):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_crcf_create_default(input__M input__order)
  ```

  **C implementation:** [iirdecim.proto.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-71)

  Source: [liquid.h:4677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4677) · [LMX adapter: audio.lm2:30367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30367) · [liquid.h:4745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4745) · [LMX adapter: audio.lm2:30367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30367)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2301fa36b7b77765).

  <a id="reading-method-capi_2301fa36b7b77765"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdecim_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L24951)

  Create IIR decimator from prototype

  **Call shape [`iirdecim_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L24951):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_crcf_create_prototype(input__M input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  **C implementation:** [iirdecim.proto.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-87)

  Source: [liquid.h:4683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4683) · [LMX adapter: audio.lm2:24932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24932) · [liquid.h:4745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4745) · [LMX adapter: audio.lm2:24932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24932)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0c9fcfc89d8415d).

  <a id="reading-method-capi_f0c9fcfc89d8415d"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdecim_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9040)

  Destroy decimator object and free internal memory

  **Call shape [`iirdecim_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9040):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_crcf_destroy(input__q)
  ```

  **C implementation:** [iirdecim.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-129)

  Source: [liquid.h:4707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4707) · [LMX adapter: audio.lm2:9034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9034) · [liquid.h:4745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4745) · [LMX adapter: audio.lm2:9034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9034)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2dd7368f7fbcf799).

  <a id="reading-method-capi_2dd7368f7fbcf799"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdecim_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14883)

  Execute decimator on _M input samples

  **Call shape [`iirdecim_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14883):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_crcf_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirdecim.proto.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-154)

  Source: [liquid.h:4716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4716) · [LMX adapter: audio.lm2:14874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14874) · [liquid.h:4745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4745) · [LMX adapter: audio.lm2:14874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14874)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2da1f1a086111c60).

  <a id="reading-method-capi_2da1f1a086111c60"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdecim_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14900)

  Execute decimator on block of _n*_M input samples

  **Call shape [`iirdecim_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14900):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [iirdecim.proto.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-176)

  Source: [liquid.h:4724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4724) · [LMX adapter: audio.lm2:14888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14888) · [liquid.h:4745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4745) · [LMX adapter: audio.lm2:14888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14888)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8d5dc8833e3c50c3).

  <a id="reading-method-capi_8d5dc8833e3c50c3"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdecim_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L14869)

  Compute and return group delay of object

  **Call shape [`iirdecim_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L14869):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_crcf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [iirdecim.proto.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-192)

  Source: [liquid.h:4734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4734) · [LMX adapter: audio.lm2:14861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14861) · [liquid.h:4745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4745) · [LMX adapter: audio.lm2:14861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14861)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4cb0d2ae4522a265).

  <a id="reading-method-capi_4cb0d2ae4522a265"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdecim_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L9046)

  Print decimator object internals

  **Call shape [`iirdecim_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L9046):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_crcf_print(input__q)
  ```

  **C implementation:** [iirdecim.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-137)

  Source: [liquid.h:4710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4710) · [LMX adapter: audio.lm2:9034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9034) · [liquid.h:4745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4745) · [LMX adapter: audio.lm2:9034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9034)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6730cd7820fc7297).

  <a id="reading-method-capi_6730cd7820fc7297"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdecim_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9052)

  Reset decimator object

  **Call shape [`iirdecim_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9052):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_crcf_reset(input__q)
  ```

  **C implementation:** [iirdecim.proto.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-144)

  Source: [liquid.h:4713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4713) · [LMX adapter: audio.lm2:9034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9034) · [liquid.h:4745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4745) · [LMX adapter: audio.lm2:9034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9034)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_491ff575ab335059).

  <a id="reading-method-capi_491ff575ab335059"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdecim_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9063)

  Copy object including all internal objects and state

  **Call shape [`iirdecim_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9063):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_rrrf_copy(input__q)
  ```

  **C implementation:** [iirdecim.proto.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-113)

  Source: [liquid.h:4704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4704) · [LMX adapter: audio.lm2:9057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9057) · [liquid.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4740) · [LMX adapter: audio.lm2:9057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9057)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_65c0b428e5056b2e).

  <a id="reading-method-capi_65c0b428e5056b2e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdecim_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L25279)

  Create infinite impulse response decimator from external coefficients. Note that the number of feed-forward and feed-back coefficients do not need to be equal, but they do need to be non-zero. Furthermore, the first feed-back coefficient \(a_0\) cannot be equal to zero, otherwise the filter will be invalid as this value is factored out from all coefficients. For stability reasons the number of coefficients should reasonably not exceed about 8 for single-precision floating-point.

  **Call shape [`iirdecim_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L25279):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_rrrf_create(input__M input__b input__nb input__a input__na)
  ```

  **C implementation:** [iirdecim.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-47)

  Source: [liquid.h:4657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4657) · [LMX adapter: audio.lm2:25262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25262) · [liquid.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4740) · [LMX adapter: audio.lm2:25262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25262)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_39a1032aae981347).

  <a id="reading-method-capi_39a1032aae981347"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdecim_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30385)

  Create decimator object with default Butterworth prototype

  **Call shape [`iirdecim_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30385):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_rrrf_create_default(input__M input__order)
  ```

  **C implementation:** [iirdecim.proto.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-71)

  Source: [liquid.h:4677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4677) · [LMX adapter: audio.lm2:30378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30378) · [liquid.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4740) · [LMX adapter: audio.lm2:30378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30378)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d384a5881b24bd97).

  <a id="reading-method-capi_d384a5881b24bd97"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdecim_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L24974)

  Create IIR decimator from prototype

  **Call shape [`iirdecim_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L24974):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_rrrf_create_prototype(input__M input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  **C implementation:** [iirdecim.proto.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-87)

  Source: [liquid.h:4683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4683) · [LMX adapter: audio.lm2:24955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24955) · [liquid.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4740) · [LMX adapter: audio.lm2:24955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24955)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a4b9e6947a2ca7f4).

  <a id="reading-method-capi_a4b9e6947a2ca7f4"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdecim_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9073)

  Destroy decimator object and free internal memory

  **Call shape [`iirdecim_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9073):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_rrrf_destroy(input__q)
  ```

  **C implementation:** [iirdecim.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-129)

  Source: [liquid.h:4707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4707) · [LMX adapter: audio.lm2:9067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9067) · [liquid.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4740) · [LMX adapter: audio.lm2:9067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9067)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a6ec964eb0fe8c82).

  <a id="reading-method-capi_a6ec964eb0fe8c82"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdecim_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14927)

  Execute decimator on _M input samples

  **Call shape [`iirdecim_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14927):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_rrrf_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirdecim.proto.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-154)

  Source: [liquid.h:4716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4716) · [LMX adapter: audio.lm2:14918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14918) · [liquid.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4740) · [LMX adapter: audio.lm2:14918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14918)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c1aaced5cf8586ce).

  <a id="reading-method-capi_c1aaced5cf8586ce"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdecim_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14944)

  Execute decimator on block of _n*_M input samples

  **Call shape [`iirdecim_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14944):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [iirdecim.proto.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-176)

  Source: [liquid.h:4724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4724) · [LMX adapter: audio.lm2:14932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14932) · [liquid.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4740) · [LMX adapter: audio.lm2:14932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14932)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9385b807a84d862c).

  <a id="reading-method-capi_9385b807a84d862c"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdecim_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L14913)

  Compute and return group delay of object

  **Call shape [`iirdecim_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L14913):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_rrrf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [iirdecim.proto.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-192)

  Source: [liquid.h:4734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4734) · [LMX adapter: audio.lm2:14905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14905) · [liquid.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4740) · [LMX adapter: audio.lm2:14905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14905)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_92e04c2b85da27f9).

  <a id="reading-method-capi_92e04c2b85da27f9"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdecim_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L9079)

  Print decimator object internals

  **Call shape [`iirdecim_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L9079):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_rrrf_print(input__q)
  ```

  **C implementation:** [iirdecim.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-137)

  Source: [liquid.h:4710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4710) · [LMX adapter: audio.lm2:9067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9067) · [liquid.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4740) · [LMX adapter: audio.lm2:9067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9067)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b13eb93c5a3ce2ef).

  <a id="reading-method-capi_b13eb93c5a3ce2ef"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdecim_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9085)

  Reset decimator object

  **Call shape [`iirdecim_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9085):**

  ```lm2
  audio.dsp\liquid_dsp\iirdecim_rrrf_reset(input__q)
  ```

  **C implementation:** [iirdecim.proto.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-144)

  Source: [liquid.h:4713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4713) · [LMX adapter: audio.lm2:9067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9067) · [liquid.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4740) · [LMX adapter: audio.lm2:9067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9067)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ad6553d58e3b6ec1).

  <a id="reading-method-capi_ad6553d58e3b6ec1"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

<a id="family-dsp-design"></a>
### Filter coefficients and prototypes

| Arguments | Meaning and use |
| --- | --- |
| `_h`, `_k`, `_m`, `_beta`, `_dt` | Pulse-filter coefficients; `_k` is samples per symbol, `_m` delay in symbols, `_beta` roll-off and `_dt` fractional offset. |
| `_b`, `_a`, `_n` | Numerator/denominator coefficients and filter order. |
| `_zd`, `_pd`, `_kd`, `_zdt`, `_pdt` | Digital zeros, poles and gain before/after prototype transformation. |
| `_fc`, `_f0`, `_as`, `_ap` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |
| `_w`, `_zeta`, `_K` | Frequency, damping ratio and gain for PLL-loop design. |

- [`audio.dsp\iirdes_dzpk2sosf`](../../docs/core_catalog/bindings/audio.lm2#L20830)

  convert discrete z/p/k form to second-order sections where r = _n%2, L = (_n-r)/2

  **Call shape [`iirdes_dzpk2sosf`](../../docs/core_catalog/bindings/audio.lm2#L20830):**

  ```lm2
  audio.dsp\liquid_dsp\iirdes_dzpk2sosf(input__zd input__pd input__n input__kd input__b input__a)
  ```

  **C implementation:** [iirdes.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=en#line-415)

  Source: [liquid.h:3122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3122) · [LMX adapter: audio.lm2:20816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20816) · [liquid.h:3130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3130) · [LMX adapter: audio.lm2:20816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20816)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c91a32cf67c3a4ba).

  <a id="reading-method-capi_c91a32cf67c3a4ba"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdes_dzpk2tff`](../../docs/core_catalog/bindings/audio.lm2#L20841)

  convert discrete z/p/k form to transfer function

  **Call shape [`iirdes_dzpk2tff`](../../docs/core_catalog/bindings/audio.lm2#L20841):**

  ```lm2
  audio.dsp\liquid_dsp\iirdes_dzpk2tff(input__zd input__pd input__n input__kd input__b input__a)
  ```

  **C implementation:** [iirdes.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=en#line-376)

  Source: [liquid.h:3108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3108) · [LMX adapter: audio.lm2:20816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20816) · [liquid.h:3115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3115) · [LMX adapter: audio.lm2:20816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20816)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6e19cdb17c0ca886).

  <a id="reading-method-capi_6e19cdb17c0ca886"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdes_dzpk_lp2bp`](../../docs/core_catalog/bindings/audio.lm2#L20811)

  digital z/p/k low-pass to band-pass

  **Call shape [`iirdes_dzpk_lp2bp`](../../docs/core_catalog/bindings/audio.lm2#L20811):**

  ```lm2
  audio.dsp\liquid_dsp\iirdes_dzpk_lp2bp(input__zd input__pd input__n input__f0 input__zdt input__pdt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  digital z/p/k low-pass to band-pass transformation

  </details>

  **C implementation:** [iirdes.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=en#line-546)

  Source: [iirdes.c:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=en#line-539) · [liquid.h:3094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3094) · [LMX adapter: audio.lm2:20797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20797)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9ec41cdfc1ae417d).

  <a id="reading-method-capi_9ec41cdfc1ae417d"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdes_dzpk_lp2hp`](../../docs/core_catalog/bindings/audio.lm2#L20874)

  digital z/p/k low-pass to high-pass

  **Call shape [`iirdes_dzpk_lp2hp`](../../docs/core_catalog/bindings/audio.lm2#L20874):**

  ```lm2
  audio.dsp\liquid_dsp\iirdes_dzpk_lp2hp(input__zd input__pd input__n input__zdt input__pdt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  digital z/p/k low-pass to high-pass transformation

  </details>

  **C implementation:** [iirdes.c:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=en#line-524)

  Source: [iirdes.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=en#line-518) · [liquid.h:3082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3082) · [LMX adapter: audio.lm2:20862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20862)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e0507fc001c40d8b).

  <a id="reading-method-capi_e0507fc001c40d8b"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdes_freqprewarp`](../../docs/core_catalog/bindings/audio.lm2#L16397)

  compute frequency pre-warping factor

  **Call shape [`iirdes_freqprewarp`](../../docs/core_catalog/bindings/audio.lm2#L16397):**

  ```lm2
  audio.dsp\liquid_dsp\iirdes_freqprewarp(input__btype input__fc input__f0)
  ```

  <a id="worked-capi_8ebe600ae186a43e"></a>
  **LMX example · `iirdes_freqprewarp`**

  Measure how far the result of `iirdes_freqprewarp` lies from `reference`.

  ```lm2
  float:
      observed := audio.dsp\liquid_dsp\iirdes_freqprewarp(_btype _fc _f0)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  <details>
  <summary>Details from the library documentation</summary>

  new IIR design

  Compute frequency pre-warping factor.  See [Constantinides:1967]

  </details>

  **C implementation:** [iirdes.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=en#line-191)

  Source: [iirdes.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=en#line-183) · [liquid.h:3030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3030) · [LMX adapter: audio.lm2:16388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16388)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8ebe600ae186a43e).

  <a id="reading-method-capi_8ebe600ae186a43e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdes_isstable`](../../docs/core_catalog/bindings/audio.lm2#L19084)

  checks stability of iir filter

  **Call shape [`iirdes_isstable`](../../docs/core_catalog/bindings/audio.lm2#L19084):**

  ```lm2
  audio.dsp\liquid_dsp\iirdes_isstable(input__b input__a input__n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  checks stability of iir filter

  </details>

  **C implementation:** [iirdes.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=en#line-769)

  Source: [iirdes.c:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=en#line-765) · [liquid.h:3171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3171) · [LMX adapter: audio.lm2:19075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19075)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bff475880c477dad).

  <a id="reading-method-capi_bff475880c477dad"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdes_pll_active_PI`](../../docs/core_catalog/bindings/audio.lm2#L14042)

  design 2nd-order IIR filter (active PI) 1 + t2 * s F(s) = ------------ t1 * s

  **Call shape [`iirdes_pll_active_PI`](../../docs/core_catalog/bindings/audio.lm2#L14042):**

  ```lm2
  audio.dsp\liquid_dsp\iirdes_pll_active_PI(input__w input__zeta input__K input__b input__a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  design 2nd-order IIR filter (active PI)
  1 + t2 * s
  F(s) = ------------
  t1 * s

  </details>

  **C implementation:** [iirdes.pll.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.pll.c&lang=en#line-87)

  Source: [iirdes.pll.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.pll.c&lang=en#line-77) · [liquid.h:3155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3155) · [LMX adapter: audio.lm2:14032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14032)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aaa7fd3b0520dc24).

  <a id="reading-method-capi_aaa7fd3b0520dc24"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirdes_pll_active_lag`](../../docs/core_catalog/bindings/audio.lm2#L14052)

  additional IIR filter design templates

  **Call shape [`iirdes_pll_active_lag`](../../docs/core_catalog/bindings/audio.lm2#L14052):**

  ```lm2
  audio.dsp\liquid_dsp\iirdes_pll_active_lag(input__w input__zeta input__K input__b input__a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  design 2nd-order IIR filter (active lag)
  1 + t2 * s
  F(s) = ------------
  1 + t1 * s

  design 2nd-order IIR filter (active lag)
  1 + t2 * s
  F(s) = ------------
  1 + t1 * s

  </details>

  **C implementation:** [iirdes.pll.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.pll.c&lang=en#line-46)

  Source: [iirdes.pll.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.pll.c&lang=en#line-36) · [liquid.h:3137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3137) · [LMX adapter: audio.lm2:14032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14032)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ba1079866259537c).

  <a id="reading-method-capi_ba1079866259537c"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\liquid_firdes_arkaiser`](../../docs/core_catalog/bindings/audio.lm2#L25878)

  Design (approximate) root-Nyquist Kaiser filter

  **Call shape [`liquid_firdes_arkaiser`](../../docs/core_catalog/bindings/audio.lm2#L25878):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_arkaiser(input__k input__m input__beta input__dt input__h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Design frequency-shifted root-Nyquist filter based on
  the Kaiser-windowed sinc using approximation for rho.

  </details>

  **C implementation:** [rkaiser.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frkaiser.c&lang=en#line-76)

  Source: [rkaiser.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frkaiser.c&lang=en#line-68) · [liquid.h:2836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2836) · [LMX adapter: audio.lm2:25866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25866)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0015becbddabcf01).

  <a id="reading-method-capi_0015becbddabcf01"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\liquid_firdes_doppler`](../../docs/core_catalog/bindings/audio.lm2#L24621)

  Design FIR doppler filter

  **Call shape [`liquid_firdes_doppler`](../../docs/core_catalog/bindings/audio.lm2#L24621):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_doppler(input__n input__fd input__K input__theta input__h)
  ```

  **C implementation:** [firdes.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-460)

  Source: [firdes.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-454) · [liquid.h:2805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2805) · [LMX adapter: audio.lm2:24609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24609)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_430fd4734ea9b9a7).

  <a id="reading-method-capi_430fd4734ea9b9a7"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\liquid_firdes_farcsech`](../../docs/core_catalog/bindings/audio.lm2#L25888)

  Design flipped arc-hyperbolic secant Nyquist/root-Nyquist filters

  **Call shape [`liquid_firdes_farcsech`](../../docs/core_catalog/bindings/audio.lm2#L25888):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_farcsech(input__k input__m input__beta input__dt input__h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Design farcsech Nyquist filter

  </details>

  **C implementation:** [fnyquist.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=en#line-260)

  Source: [fnyquist.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=en#line-254) · [liquid.h:2854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2854) · [LMX adapter: audio.lm2:25866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25866)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bb80220de0b7c500).

  <a id="reading-method-capi_bb80220de0b7c500"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\liquid_firdes_fexp`](../../docs/core_catalog/bindings/audio.lm2#L25898)

  Design flipped exponential Nyquist/root-Nyquist filters

  **Call shape [`liquid_firdes_fexp`](../../docs/core_catalog/bindings/audio.lm2#L25898):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_fexp(input__k input__m input__beta input__dt input__h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Design fexp Nyquist filter

  </details>

  **C implementation:** [fnyquist.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=en#line-106)

  Source: [fnyquist.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=en#line-100) · [liquid.h:2846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2846) · [LMX adapter: audio.lm2:25866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25866)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f62e6bf6ab77ef09).

  <a id="reading-method-capi_f62e6bf6ab77ef09"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\liquid_firdes_fsech`](../../docs/core_catalog/bindings/audio.lm2#L25908)

  Design flipped hyperbolic secant Nyquist/root-Nyquist filters

  **Call shape [`liquid_firdes_fsech`](../../docs/core_catalog/bindings/audio.lm2#L25908):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_fsech(input__k input__m input__beta input__dt input__h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Design fsech Nyquist filter

  </details>

  **C implementation:** [fnyquist.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=en#line-183)

  Source: [fnyquist.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=en#line-177) · [liquid.h:2850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2850) · [LMX adapter: audio.lm2:25866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25866)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c4c0bc94f155402e).

  <a id="reading-method-capi_c4c0bc94f155402e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\liquid_firdes_gmskrx`](../../docs/core_catalog/bindings/audio.lm2#L25918)

  Design GMSK receive filter

  **Call shape [`liquid_firdes_gmskrx`](../../docs/core_catalog/bindings/audio.lm2#L25918):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_gmskrx(input__k input__m input__beta input__dt input__h)
  ```

  **C implementation:** [gmsk.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fgmsk.c&lang=en#line-86)

  Source: [gmsk.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fgmsk.c&lang=en#line-80) · [liquid.h:2844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2844) · [LMX adapter: audio.lm2:25866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25866)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9a62f9d1f507ba65).

  <a id="reading-method-capi_9a62f9d1f507ba65"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\liquid_firdes_gmsktx`](../../docs/core_catalog/bindings/audio.lm2#L25928)

  Design GMSK transmit and receive filters

  **Call shape [`liquid_firdes_gmsktx`](../../docs/core_catalog/bindings/audio.lm2#L25928):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_gmsktx(input__k input__m input__beta input__dt input__h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Design GMSK transmit filter

  </details>

  **C implementation:** [gmsk.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fgmsk.c&lang=en#line-40)

  Source: [gmsk.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fgmsk.c&lang=en#line-34) · [liquid.h:2842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2842) · [LMX adapter: audio.lm2:25866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25866)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_29a82d61c31d8c32).

  <a id="reading-method-capi_29a82d61c31d8c32"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\liquid_firdes_hM3`](../../docs/core_catalog/bindings/audio.lm2#L25938)

  Design root-Nyquist harris-Moerder filter

  **Call shape [`liquid_firdes_hM3`](../../docs/core_catalog/bindings/audio.lm2#L25938):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_hM3(input__k input__m input__beta input__dt input__h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Design root-Nyquist harris-Moerder filter using Parks-McClellan
  algorithm

  </details>

  **C implementation:** [hM3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2FhM3.c&lang=en#line-49)

  Source: [hM3.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2FhM3.c&lang=en#line-41) · [liquid.h:2839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2839) · [LMX adapter: audio.lm2:25866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25866)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e1d29d2c16f16363).

  <a id="reading-method-capi_e1d29d2c16f16363"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\liquid_firdes_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L24605)

  Design FIR using Kaiser window

  **Call shape [`liquid_firdes_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L24605):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_kaiser(input__n input__fc input__as input__mu input__h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Design FIR using kaiser window

  </details>

  **C implementation:** [firdes.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-309)

  Source: [firdes.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-303) · [liquid.h:2783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2783) · [LMX adapter: audio.lm2:24583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24583)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7718a7c4d3756d1a).

  <a id="reading-method-capi_7718a7c4d3756d1a"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\liquid_firdes_notch`](../../docs/core_catalog/bindings/audio.lm2#L24637)

  Design finite impulse response notch filter

  **Call shape [`liquid_firdes_notch`](../../docs/core_catalog/bindings/audio.lm2#L24637):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_notch(input__m input__f0 input__as input__h)
  ```

  **C implementation:** [firdes.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-353)

  Source: [firdes.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-348) · [liquid.h:2795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2795) · [LMX adapter: audio.lm2:24626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24626)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d6ff549c2fadf57f).

  <a id="reading-method-capi_d6ff549c2fadf57f"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\liquid_firdes_prototype`](../../docs/core_catalog/bindings/audio.lm2#L16356)

  Design (root-)Nyquist filter from prototype

  **Call shape [`liquid_firdes_prototype`](../../docs/core_catalog/bindings/audio.lm2#L16356):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_prototype(input__type input__k input__m input__beta input__dt input__h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Design (root-)Nyquist filter from prototype

  </details>

  **C implementation:** [firdes.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-403)

  Source: [firdes.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-396) · [liquid.h:2607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2607) · [LMX adapter: audio.lm2:16342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16342)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1f4d171844c3cdcf).

  <a id="reading-method-capi_1f4d171844c3cdcf"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\liquid_firdes_rcos`](../../docs/core_catalog/bindings/audio.lm2#L25948)

  Design Nyquist raised-cosine filter

  **Call shape [`liquid_firdes_rcos`](../../docs/core_catalog/bindings/audio.lm2#L25948):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_rcos(input__k input__m input__beta input__dt input__h)
  ```

  **C implementation:** [rcos.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frcos.c&lang=en#line-39)

  Source: [rcos.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frcos.c&lang=en#line-33) · [liquid.h:2818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2818) · [LMX adapter: audio.lm2:25866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25866)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fecc6f1a6d309eb2).

  <a id="reading-method-capi_fecc6f1a6d309eb2"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\liquid_firdes_rfarcsech`](../../docs/core_catalog/bindings/audio.lm2#L25958)

  Design farcsech square-root Nyquist filter

  **Call shape [`liquid_firdes_rfarcsech`](../../docs/core_catalog/bindings/audio.lm2#L25958):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_rfarcsech(input__k input__m input__beta input__dt input__h)
  ```

  **C implementation:** [fnyquist.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=en#line-276)

  Source: [fnyquist.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=en#line-270) · [liquid.h:2856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2856) · [LMX adapter: audio.lm2:25866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25866)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_54dc891aa32d13f3).

  <a id="reading-method-capi_54dc891aa32d13f3"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\liquid_firdes_rfexp`](../../docs/core_catalog/bindings/audio.lm2#L25968)

  Design fexp square-root Nyquist filter

  **Call shape [`liquid_firdes_rfexp`](../../docs/core_catalog/bindings/audio.lm2#L25968):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_rfexp(input__k input__m input__beta input__dt input__h)
  ```

  **C implementation:** [fnyquist.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=en#line-122)

  Source: [fnyquist.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=en#line-116) · [liquid.h:2848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2848) · [LMX adapter: audio.lm2:25866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25866)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8e3cfe2538de6f0c).

  <a id="reading-method-capi_8e3cfe2538de6f0c"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\liquid_firdes_rfsech`](../../docs/core_catalog/bindings/audio.lm2#L25978)

  Design fsech square-root Nyquist filter

  **Call shape [`liquid_firdes_rfsech`](../../docs/core_catalog/bindings/audio.lm2#L25978):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_rfsech(input__k input__m input__beta input__dt input__h)
  ```

  **C implementation:** [fnyquist.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=en#line-199)

  Source: [fnyquist.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=en#line-193) · [liquid.h:2852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2852) · [LMX adapter: audio.lm2:25866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25866)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7e9230425ca3c622).

  <a id="reading-method-capi_7e9230425ca3c622"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\liquid_firdes_rkaiser`](../../docs/core_catalog/bindings/audio.lm2#L25988)

  Design root-Nyquist Kaiser filter

  **Call shape [`liquid_firdes_rkaiser`](../../docs/core_catalog/bindings/audio.lm2#L25988):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_rkaiser(input__k input__m input__beta input__dt input__h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Design frequency-shifted root-Nyquist filter based on
  the Kaiser-windowed sinc.

  </details>

  **C implementation:** [rkaiser.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frkaiser.c&lang=en#line-47)

  Source: [rkaiser.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frkaiser.c&lang=en#line-39) · [liquid.h:2833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2833) · [LMX adapter: audio.lm2:25866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25866)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fad5b9dca22a8f23).

  <a id="reading-method-capi_fad5b9dca22a8f23"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\liquid_firdes_rrcos`](../../docs/core_catalog/bindings/audio.lm2#L25998)

  Design root-Nyquist raised-cosine filter

  **Call shape [`liquid_firdes_rrcos`](../../docs/core_catalog/bindings/audio.lm2#L25998):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_rrcos(input__k input__m input__beta input__dt input__h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Design root-Nyquist raised-cosine filter

  </details>

  **C implementation:** [rrcos.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frrcos.c&lang=en#line-38)

  Source: [rrcos.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frrcos.c&lang=en#line-32) · [liquid.h:2830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2830) · [LMX adapter: audio.lm2:25866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25866)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a82d0a21670df0e1).

  <a id="reading-method-capi_a82d0a21670df0e1"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\liquid_firdes_windowf`](../../docs/core_catalog/bindings/audio.lm2#L15738)

  Design FIR filter using generic window/taper method

  **Call shape [`liquid_firdes_windowf`](../../docs/core_catalog/bindings/audio.lm2#L15738):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdes_windowf(input__wtype input__n input__fc input__arg input__h)
  ```

  **C implementation:** [firdes.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-272)

  Source: [firdes.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-266) · [liquid.h:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2771) · [LMX adapter: audio.lm2:15725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15725)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fb80f4fd7da1bed4).

  <a id="reading-method-capi_fb80f4fd7da1bed4"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\liquid_firdespm_halfband_as`](../../docs/core_catalog/bindings/audio.lm2#L24685)

  Design halfband filter using Parks-McClellan algorithm given the filter length and desired stop-band suppression

  **Call shape [`liquid_firdespm_halfband_as`](../../docs/core_catalog/bindings/audio.lm2#L24685):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdespm_halfband_as(input__m input__as input__h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  perform search to find optimal coefficients given stop-band suppression
  NOTE: this is accurate but slow as it must iterate over the search for
  a halfband filter design with a specific transition band

  </details>

  **C implementation:** [firdespm_halfband.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm_halfband.c&lang=en#line-218)

  Source: [firdespm_halfband.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm_halfband.c&lang=en#line-215) · [liquid.h:2762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2762) · [LMX adapter: audio.lm2:24675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24675)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1ab9f1ebb8a25063).

  <a id="reading-method-capi_1ab9f1ebb8a25063"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\liquid_firdespm_halfband_ft`](../../docs/core_catalog/bindings/audio.lm2#L24699)

  Design halfband filter using Parks-McClellan algorithm given the filter length and desired transition band

  **Call shape [`liquid_firdespm_halfband_ft`](../../docs/core_catalog/bindings/audio.lm2#L24699):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_firdespm_halfband_ft(input__m input__ft input__h)
  ```

  **C implementation — source variants:** [firdespm.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-989) · [firdespm_halfband.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm_halfband.c&lang=en#line-203)

  Source: [liquid.h:2753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2753) · [LMX adapter: audio.lm2:24689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24689) · [liquid.h:2758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2758) · [LMX adapter: audio.lm2:24689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24689)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a1914b89e43b1c5c).

  <a id="reading-method-capi_a1914b89e43b1c5c"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\liquid_iirdes`](../../docs/core_catalog/bindings/audio.lm2#L16486)

  IIR filter design template

  **Call shape [`liquid_iirdes`](../../docs/core_catalog/bindings/audio.lm2#L16486):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_iirdes(input__ftype input__btype input__format input__n input__fc input__f0 input__ap input__as input__b input__a)
  ```

  **C implementation:** [iirdes.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=en#line-581)

  Source: [iirdes.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=en#line-570) · [liquid.h:2982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2982) · [LMX adapter: audio.lm2:16466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16466)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_171472f8a094af4c).

  <a id="reading-method-capi_171472f8a094af4c"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

<a id="family-dsp-iirfilt"></a>
### IIR filters

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | Input `_x` and output `_y` samples; block forms process `_n` elements. |
| `_b`, `_nb`, `_a`, `_na` | Feed-forward/feed-back coefficient arrays and their separate lengths. |
| `_order`, `_ftype`, `_btype`, `_format` | IIR order, prototype/band type and coefficient representation. |
| `_fc`, `_f0`, `_as`, `_ap` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |
| `_scale` | Output-sample scale: a value for `set_scale`, a result location for `get_scale`. |
| `_w`, `_zeta`, `_K`, `_alpha` | PLL parameters or the DC-blocker coefficient, according to the constructor. |

- [`audio.dsp\iirfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9097)

  Copy object including all internal objects and state

  **Call shape [`iirfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9097):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_copy(input__q)
  ```

  **C implementation:** [iirfilt.proto.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-434)

  Source: [liquid.h:3968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3968) · [LMX adapter: audio.lm2:9090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9090) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:9090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9090)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6ab3ec7edfdaf895).

  <a id="reading-method-capi_6ab3ec7edfdaf895"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21412)

  Create infinite impulse response filter from external coefficients. Note that the number of feed-forward and feed-back coefficients do not need to be equal, but they do need to be non-zero. Furthermore, the first feed-back coefficient \(a_0\) cannot be equal to zero, otherwise the filter will be invalid as this value is factored out from all coefficients. For stability reasons the number of coefficients should reasonably not exceed about 8 for single-precision floating-point.

  **Call shape [`iirfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L21412):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_create(input__b input__nb input__a input__na)
  ```

  **C implementation:** [iirfilt.proto.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-95)

  Source: [liquid.h:3897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3897) · [LMX adapter: audio.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21397) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:21397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21397)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dba48ca4fe265ab9).

  <a id="reading-method-capi_dba48ca4fe265ab9"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_cccf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L7982)

  Create simple first-order DC-blocking filter with transfer function \( H(z) = \frac{1 - z^{-1}}{1 - (1-\alpha)z^{-1}} \)

  **Call shape [`iirfilt_cccf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L7982):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_create_dc_blocker(input__alpha)
  ```

  **C implementation:** [iirfilt.proto.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-382)

  Source: [liquid.h:3954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3954) · [LMX adapter: audio.lm2:7975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7975) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:7975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7975)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6d926da1205d20e8).

  <a id="reading-method-capi_6d926da1205d20e8"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_cccf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L27450)

  Create 8th-order differentiator filter

  **Call shape [`iirfilt_cccf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L27450):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_create_differentiator()
  ```

  **C implementation:** [iirfilt.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-329)

  Source: [liquid.h:3951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3951) · [LMX adapter: audio.lm2:27444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27444) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:27444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27444)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a97d52c632c80d33).

  <a id="reading-method-capi_a97d52c632c80d33"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_cccf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L27456)

  Create 8th-order integrator filter

  **Call shape [`iirfilt_cccf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L27456):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_create_integrator()
  ```

  **C implementation:** [iirfilt.proto.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-280)

  Source: [liquid.h:3948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3948) · [LMX adapter: audio.lm2:27444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27444) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:27444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27444)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a5f798f6b0fc3e80).

  <a id="reading-method-capi_a5f798f6b0fc3e80"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_cccf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L24351)

  Create simplified low-pass Butterworth IIR filter

  **Call shape [`iirfilt_cccf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L24351):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_create_lowpass(input__order input__fc)
  ```

  **C implementation:** [iirfilt.proto.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-267)

  Source: [liquid.h:3942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3942) · [LMX adapter: audio.lm2:24343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24343) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:24343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24343)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6cbba6e60e9e9186).

  <a id="reading-method-capi_6cbba6e60e9e9186"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_cccf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L8176)

  Create filter to operate as second-order integrating phase-locked loop (active lag design)

  **Call shape [`iirfilt_cccf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L8176):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_create_pll(input__w input__zeta input__K)
  ```

  **C implementation:** [iirfilt.proto.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-406)

  Source: [liquid.h:3959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3959) · [LMX adapter: audio.lm2:8168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8168) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:8168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8168)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_26b724349ef518af).

  <a id="reading-method-capi_26b724349ef518af"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L16419)

  Create IIR filter from design template

  **Call shape [`iirfilt_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L16419):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_create_prototype(input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  **C implementation:** [iirfilt.proto.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-213)

  Source: [liquid.h:3923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3923) · [LMX adapter: audio.lm2:16402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16402) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:16402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16402)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f9d8d2367545f094).

  <a id="reading-method-capi_f9d8d2367545f094"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_cccf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L20792)

  Create IIR filter using 2nd-order sections from external coefficients.

  **Call shape [`iirfilt_cccf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L20792):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_create_sos(input__b input__a input__nsos)
  ```

  **C implementation:** [iirfilt.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-164)

  Source: [liquid.h:3914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3914) · [LMX adapter: audio.lm2:20783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20783) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:20783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20783)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_887eea422096e200).

  <a id="reading-method-capi_887eea422096e200"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9108)

  Destroy iirfilt object, freeing all internal memory

  **Call shape [`iirfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9108):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_destroy(input__q)
  ```

  **C implementation:** [iirfilt.proto.c:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-481)

  Source: [liquid.h:3971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3971) · [LMX adapter: audio.lm2:9101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9101) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:9101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9101)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a02f879b182f8be8).

  <a id="reading-method-capi_a02f879b182f8be8"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15007)

  Compute filter output given a single input sample

  **Call shape [`iirfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15007):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirfilt.proto.c:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-636)

  Source: [liquid.h:3990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3990) · [LMX adapter: audio.lm2:14997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14997) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:14997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14997)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_15e469ad60f97c30).

  <a id="reading-method-capi_15e469ad60f97c30"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15038)

  Execute the filter on a block of input samples; in-place operation is permitted (the input and output buffers may be the same)

  **Call shape [`iirfilt_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15038):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [iirfilt.proto.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-654)

  Source: [liquid.h:3998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3998) · [LMX adapter: audio.lm2:15025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15025) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:15025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15025)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a75aa1265d7fa01d).

  <a id="reading-method-capi_a75aa1265d7fa01d"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_cccf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L14979)

  Compute complex frequency response of filter object

  **Call shape [`iirfilt_cccf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L14979):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_freqresponse(input__q input__fc input__H)
  ```

  **C implementation:** [iirfilt.proto.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-678)

  Source: [liquid.h:4015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4015) · [LMX adapter: audio.lm2:14969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14969) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:14969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14969)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fc62e576076cb6be).

  <a id="reading-method-capi_fc62e576076cb6be"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L9134)

  Return number of coefficients for iirfilt object (maximum between the feed-forward and feed-back coefficients). Note that the filter length = filter order + 1

  **Call shape [`iirfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L9134):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_get_length(input__q)
  ```

  <a id="worked-capi_66ee32d55eb0c8d7"></a>
  **LMX example · `iirfilt_cccf_get_length`**

  Compare the result of `iirfilt_cccf_get_length` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint audio.dsp\liquid_dsp\iirfilt_cccf_get_length(_q)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [iirfilt.proto.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-669)

  Source: [liquid.h:4010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4010) · [LMX adapter: audio.lm2:9126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9126) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:9126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9126)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_66ee32d55eb0c8d7).

  <a id="reading-method-capi_66ee32d55eb0c8d7"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_cccf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L14957)

  Compute power spectral density response of filter object in dB

  **Call shape [`iirfilt_cccf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L14957):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_get_psd(input__q input__fc)
  ```

  **C implementation:** [iirfilt.proto.c:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-723)

  Source: [liquid.h:4023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4023) · [LMX adapter: audio.lm2:14949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14949) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:14949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14949)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_04d73ba4e8339916).

  <a id="reading-method-capi_04d73ba4e8339916"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15020)

  Get output scaling for filter

  **Call shape [`iirfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15020):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_get_scale(input__q input__scale)
  ```

  **C implementation:** [iirfilt.proto.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-560)

  Source: [liquid.h:3985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3985) · [LMX adapter: audio.lm2:15012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15012) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:15012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15012)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cfa09b77684e7377).

  <a id="reading-method-capi_cfa09b77684e7377"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L14964)

  Compute and return group delay of filter object

  **Call shape [`iirfilt_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L14964):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [iirfilt.proto.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-733)

  Source: [liquid.h:4029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4029) · [LMX adapter: audio.lm2:14949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14949) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:14949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14949)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1f30d12a1fa77694).

  <a id="reading-method-capi_1f30d12a1fa77694"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L9115)

  Print iirfilt object properties to stdout

  **Call shape [`iirfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L9115):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_print(input__q)
  ```

  **C implementation:** [iirfilt.proto.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-506)

  Source: [liquid.h:3974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3974) · [LMX adapter: audio.lm2:9101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9101) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:9101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9101)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0b73af12654e1306).

  <a id="reading-method-capi_0b73af12654e1306"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9122)

  Reset iirfilt object internals

  **Call shape [`iirfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9122):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_reset(input__q)
  ```

  **C implementation:** [iirfilt.proto.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-535)

  Source: [liquid.h:3977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3977) · [LMX adapter: audio.lm2:9101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9101) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:9101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9101)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5c4b0ab87b37c522).

  <a id="reading-method-capi_5c4b0ab87b37c522"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14992)

  Set output scaling for filter

  **Call shape [`iirfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L14992):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_cccf_set_scale(input__q input__scale)
  ```

  **C implementation:** [iirfilt.proto.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-553)

  Source: [liquid.h:3980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3980) · [LMX adapter: audio.lm2:14984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14984) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:14984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-14984)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_84d4f0536c5d227c).

  <a id="reading-method-capi_84d4f0536c5d227c"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9146)

  Copy object including all internal objects and state

  **Call shape [`iirfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9146):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_copy(input__q)
  ```

  **C implementation:** [iirfilt.proto.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-434)

  Source: [liquid.h:3968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3968) · [LMX adapter: audio.lm2:9139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9139) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:9139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9139)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_efebcb997acb682a).

  <a id="reading-method-capi_efebcb997acb682a"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L19675)

  Create infinite impulse response filter from external coefficients. Note that the number of feed-forward and feed-back coefficients do not need to be equal, but they do need to be non-zero. Furthermore, the first feed-back coefficient \(a_0\) cannot be equal to zero, otherwise the filter will be invalid as this value is factored out from all coefficients. For stability reasons the number of coefficients should reasonably not exceed about 8 for single-precision floating-point.

  **Call shape [`iirfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L19675):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_create(input__b input__nb input__a input__na)
  ```

  **C implementation:** [iirfilt.proto.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-95)

  Source: [liquid.h:3897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3897) · [LMX adapter: audio.lm2:19660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19660) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:19660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19660)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c5213c569938aae3).

  <a id="reading-method-capi_c5213c569938aae3"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_crcf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L7993)

  Create simple first-order DC-blocking filter with transfer function \( H(z) = \frac{1 - z^{-1}}{1 - (1-\alpha)z^{-1}} \)

  **Call shape [`iirfilt_crcf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L7993):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_create_dc_blocker(input__alpha)
  ```

  **C implementation:** [iirfilt.proto.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-382)

  Source: [liquid.h:3954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3954) · [LMX adapter: audio.lm2:7986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7986) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:7986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7986)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_87a943702ac10584).

  <a id="reading-method-capi_87a943702ac10584"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_crcf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L27465)

  Create 8th-order differentiator filter

  **Call shape [`iirfilt_crcf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L27465):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_create_differentiator()
  ```

  **C implementation:** [iirfilt.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-329)

  Source: [liquid.h:3951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3951) · [LMX adapter: audio.lm2:27459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27459) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:27459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27459)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_266f00211ca19cc9).

  <a id="reading-method-capi_266f00211ca19cc9"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_crcf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L27471)

  Create 8th-order integrator filter

  **Call shape [`iirfilt_crcf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L27471):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_create_integrator()
  ```

  **C implementation:** [iirfilt.proto.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-280)

  Source: [liquid.h:3948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3948) · [LMX adapter: audio.lm2:27459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27459) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:27459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27459)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3eceada3c7eb7c0b).

  <a id="reading-method-capi_3eceada3c7eb7c0b"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_crcf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L24363)

  Create simplified low-pass Butterworth IIR filter

  **Call shape [`iirfilt_crcf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L24363):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_create_lowpass(input__order input__fc)
  ```

  **C implementation:** [iirfilt.proto.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-267)

  Source: [liquid.h:3942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3942) · [LMX adapter: audio.lm2:24355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24355) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:24355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24355)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6a9246dac4002952).

  <a id="reading-method-capi_6a9246dac4002952"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_crcf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L8188)

  Create filter to operate as second-order integrating phase-locked loop (active lag design)

  **Call shape [`iirfilt_crcf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L8188):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_create_pll(input__w input__zeta input__K)
  ```

  **C implementation:** [iirfilt.proto.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-406)

  Source: [liquid.h:3959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3959) · [LMX adapter: audio.lm2:8180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8180) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:8180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8180)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3675e6b82de432e6).

  <a id="reading-method-capi_3675e6b82de432e6"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L16440)

  Create IIR filter from design template

  **Call shape [`iirfilt_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L16440):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_create_prototype(input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  **C implementation:** [iirfilt.proto.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-213)

  Source: [liquid.h:3923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3923) · [LMX adapter: audio.lm2:16423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16423) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:16423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16423)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bab63380b5ed3fd9).

  <a id="reading-method-capi_bab63380b5ed3fd9"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_crcf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L19097)

  Create IIR filter using 2nd-order sections from external coefficients.

  **Call shape [`iirfilt_crcf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L19097):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_create_sos(input__b input__a input__nsos)
  ```

  **C implementation:** [iirfilt.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-164)

  Source: [liquid.h:3914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3914) · [LMX adapter: audio.lm2:19088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19088) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:19088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19088)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b2f9166f12aa60d6).

  <a id="reading-method-capi_b2f9166f12aa60d6"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9157)

  Destroy iirfilt object, freeing all internal memory

  **Call shape [`iirfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9157):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_destroy(input__q)
  ```

  **C implementation:** [iirfilt.proto.c:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-481)

  Source: [liquid.h:3971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3971) · [LMX adapter: audio.lm2:9150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9150) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:9150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9150)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_89e519f21c706367).

  <a id="reading-method-capi_89e519f21c706367"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15100)

  Compute filter output given a single input sample

  **Call shape [`iirfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15100):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirfilt.proto.c:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-636)

  Source: [liquid.h:3990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3990) · [LMX adapter: audio.lm2:15090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15090) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:15090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15090)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3114fb1ee36e83eb).

  <a id="reading-method-capi_3114fb1ee36e83eb"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15131)

  Execute the filter on a block of input samples; in-place operation is permitted (the input and output buffers may be the same)

  **Call shape [`iirfilt_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15131):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [iirfilt.proto.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-654)

  Source: [liquid.h:3998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3998) · [LMX adapter: audio.lm2:15118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15118) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:15118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15118)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d3a6b76d983157a5).

  <a id="reading-method-capi_d3a6b76d983157a5"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L15085)

  Compute complex frequency response of filter object

  **Call shape [`iirfilt_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L15085):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_freqresponse(input__q input__fc input__H)
  ```

  **C implementation:** [iirfilt.proto.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-678)

  Source: [liquid.h:4015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4015) · [LMX adapter: audio.lm2:15075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15075) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:15075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15075)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5205f1e584292267).

  <a id="reading-method-capi_5205f1e584292267"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L9183)

  Return number of coefficients for iirfilt object (maximum between the feed-forward and feed-back coefficients). Note that the filter length = filter order + 1

  **Call shape [`iirfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L9183):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_get_length(input__q)
  ```

  **C implementation:** [iirfilt.proto.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-669)

  Source: [liquid.h:4010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4010) · [LMX adapter: audio.lm2:9175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9175) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:9175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9175)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4865e593d72cfdb1).

  <a id="reading-method-capi_4865e593d72cfdb1"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_crcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L15051)

  Compute power spectral density response of filter object in dB

  **Call shape [`iirfilt_crcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L15051):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_get_psd(input__q input__fc)
  ```

  **C implementation:** [iirfilt.proto.c:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-723)

  Source: [liquid.h:4023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4023) · [LMX adapter: audio.lm2:15043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15043) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:15043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15043)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2bde63e499122739).

  <a id="reading-method-capi_2bde63e499122739"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15113)

  Get output scaling for filter

  **Call shape [`iirfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15113):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_get_scale(input__q input__scale)
  ```

  **C implementation:** [iirfilt.proto.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-560)

  Source: [liquid.h:3985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3985) · [LMX adapter: audio.lm2:15105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15105) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:15105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15105)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f6a697807dce48f1).

  <a id="reading-method-capi_f6a697807dce48f1"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15058)

  Compute and return group delay of filter object

  **Call shape [`iirfilt_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15058):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [iirfilt.proto.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-733)

  Source: [liquid.h:4029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4029) · [LMX adapter: audio.lm2:15043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15043) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:15043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15043)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_465409cdb8485d86).

  <a id="reading-method-capi_465409cdb8485d86"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L9164)

  Print iirfilt object properties to stdout

  **Call shape [`iirfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L9164):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_print(input__q)
  ```

  **C implementation:** [iirfilt.proto.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-506)

  Source: [liquid.h:3974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3974) · [LMX adapter: audio.lm2:9150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9150) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:9150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9150)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_10a35d770f21b6f5).

  <a id="reading-method-capi_10a35d770f21b6f5"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9171)

  Reset iirfilt object internals

  **Call shape [`iirfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9171):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_reset(input__q)
  ```

  **C implementation:** [iirfilt.proto.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-535)

  Source: [liquid.h:3977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3977) · [LMX adapter: audio.lm2:9150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9150) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:9150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9150)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4d2a8e49214cdcc7).

  <a id="reading-method-capi_4d2a8e49214cdcc7"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L15070)

  Set output scaling for filter

  **Call shape [`iirfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L15070):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_crcf_set_scale(input__q input__scale)
  ```

  **C implementation:** [iirfilt.proto.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-553)

  Source: [liquid.h:3980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3980) · [LMX adapter: audio.lm2:15062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15062) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:15062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15062)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_62795bb12f7bcb12).

  <a id="reading-method-capi_62795bb12f7bcb12"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9195)

  Copy object including all internal objects and state

  **Call shape [`iirfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9195):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_copy(input__q)
  ```

  **C implementation:** [iirfilt.proto.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-434)

  Source: [liquid.h:3968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3968) · [LMX adapter: audio.lm2:9188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9188) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:9188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9188)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_57be17301121f636).

  <a id="reading-method-capi_57be17301121f636"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L19694)

  Create infinite impulse response filter from external coefficients. Note that the number of feed-forward and feed-back coefficients do not need to be equal, but they do need to be non-zero. Furthermore, the first feed-back coefficient \(a_0\) cannot be equal to zero, otherwise the filter will be invalid as this value is factored out from all coefficients. For stability reasons the number of coefficients should reasonably not exceed about 8 for single-precision floating-point.

  **Call shape [`iirfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L19694):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_create(input__b input__nb input__a input__na)
  ```

  **C implementation:** [iirfilt.proto.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-95)

  Source: [liquid.h:3897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3897) · [LMX adapter: audio.lm2:19679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19679) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:19679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19679)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4ba8fd4ac877e768).

  <a id="reading-method-capi_4ba8fd4ac877e768"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_rrrf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L8004)

  Create simple first-order DC-blocking filter with transfer function \( H(z) = \frac{1 - z^{-1}}{1 - (1-\alpha)z^{-1}} \)

  **Call shape [`iirfilt_rrrf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L8004):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_create_dc_blocker(input__alpha)
  ```

  **C implementation:** [iirfilt.proto.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-382)

  Source: [liquid.h:3954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3954) · [LMX adapter: audio.lm2:7997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7997) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:7997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-7997)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_089cb1bc2b113e79).

  <a id="reading-method-capi_089cb1bc2b113e79"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_rrrf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L27480)

  Create 8th-order differentiator filter

  **Call shape [`iirfilt_rrrf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L27480):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_create_differentiator()
  ```

  **C implementation:** [iirfilt.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-329)

  Source: [liquid.h:3951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3951) · [LMX adapter: audio.lm2:27474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27474) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:27474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27474)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_683c778a487d46ef).

  <a id="reading-method-capi_683c778a487d46ef"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_rrrf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L27486)

  Create 8th-order integrator filter

  **Call shape [`iirfilt_rrrf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L27486):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_create_integrator()
  ```

  **C implementation:** [iirfilt.proto.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-280)

  Source: [liquid.h:3948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3948) · [LMX adapter: audio.lm2:27474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27474) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:27474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27474)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c0a7653a277ed27f).

  <a id="reading-method-capi_c0a7653a277ed27f"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_rrrf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L24375)

  Create simplified low-pass Butterworth IIR filter

  **Call shape [`iirfilt_rrrf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L24375):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_create_lowpass(input__order input__fc)
  ```

  **C implementation:** [iirfilt.proto.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-267)

  Source: [liquid.h:3942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3942) · [LMX adapter: audio.lm2:24367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24367) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:24367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24367)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4ceaccffb4d6697c).

  <a id="reading-method-capi_4ceaccffb4d6697c"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_rrrf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L8200)

  Create filter to operate as second-order integrating phase-locked loop (active lag design)

  **Call shape [`iirfilt_rrrf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L8200):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_create_pll(input__w input__zeta input__K)
  ```

  **C implementation:** [iirfilt.proto.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-406)

  Source: [liquid.h:3959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3959) · [LMX adapter: audio.lm2:8192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8192) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:8192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8192)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5031cfb7a1bb3d5e).

  <a id="reading-method-capi_5031cfb7a1bb3d5e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L16461)

  Create IIR filter from design template

  **Call shape [`iirfilt_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L16461):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_create_prototype(input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  **C implementation:** [iirfilt.proto.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-213)

  Source: [liquid.h:3923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3923) · [LMX adapter: audio.lm2:16444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16444) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:16444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16444)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_01a8e5d8be610d9f).

  <a id="reading-method-capi_01a8e5d8be610d9f"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_rrrf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L19110)

  Create IIR filter using 2nd-order sections from external coefficients.

  **Call shape [`iirfilt_rrrf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L19110):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_create_sos(input__b input__a input__nsos)
  ```

  **C implementation:** [iirfilt.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-164)

  Source: [liquid.h:3914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3914) · [LMX adapter: audio.lm2:19101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19101) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:19101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19101)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_abbc5c457af66e6e).

  <a id="reading-method-capi_abbc5c457af66e6e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9206)

  Destroy iirfilt object, freeing all internal memory

  **Call shape [`iirfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9206):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_destroy(input__q)
  ```

  **C implementation:** [iirfilt.proto.c:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-481)

  Source: [liquid.h:3971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3971) · [LMX adapter: audio.lm2:9199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9199) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:9199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9199)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c7a376c026621be2).

  <a id="reading-method-capi_c7a376c026621be2"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15178)

  Compute filter output given a single input sample

  **Call shape [`iirfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15178):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirfilt.proto.c:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-636)

  Source: [liquid.h:3990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3990) · [LMX adapter: audio.lm2:15168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15168) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:15168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15168)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ab7a009bdc485393).

  <a id="reading-method-capi_ab7a009bdc485393"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15224)

  Execute the filter on a block of input samples; in-place operation is permitted (the input and output buffers may be the same)

  **Call shape [`iirfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15224):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [iirfilt.proto.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-654)

  Source: [liquid.h:3998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3998) · [LMX adapter: audio.lm2:15211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15211) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:15211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15211)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d2102cbe2dcd8ec).

  <a id="reading-method-capi_2d2102cbe2dcd8ec"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L15193)

  Compute complex frequency response of filter object

  **Call shape [`iirfilt_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L15193):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_freqresponse(input__q input__fc input__H)
  ```

  **C implementation:** [iirfilt.proto.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-678)

  Source: [liquid.h:4015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4015) · [LMX adapter: audio.lm2:15183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15183) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:15183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15183)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_77c1d1ee1e0928d8).

  <a id="reading-method-capi_77c1d1ee1e0928d8"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L9232)

  Return number of coefficients for iirfilt object (maximum between the feed-forward and feed-back coefficients). Note that the filter length = filter order + 1

  **Call shape [`iirfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L9232):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_get_length(input__q)
  ```

  **C implementation:** [iirfilt.proto.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-669)

  Source: [liquid.h:4010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4010) · [LMX adapter: audio.lm2:9224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9224) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:9224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9224)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_924eec9d76327512).

  <a id="reading-method-capi_924eec9d76327512"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_rrrf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L15144)

  Compute power spectral density response of filter object in dB

  **Call shape [`iirfilt_rrrf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L15144):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_get_psd(input__q input__fc)
  ```

  **C implementation:** [iirfilt.proto.c:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-723)

  Source: [liquid.h:4023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4023) · [LMX adapter: audio.lm2:15136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15136) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:15136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15136)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_48b63c57d0c3cc95).

  <a id="reading-method-capi_48b63c57d0c3cc95"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15206)

  Get output scaling for filter

  **Call shape [`iirfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15206):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_get_scale(input__q input__scale)
  ```

  **C implementation:** [iirfilt.proto.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-560)

  Source: [liquid.h:3985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3985) · [LMX adapter: audio.lm2:15198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15198) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:15198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15198)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cc6d34676772b74e).

  <a id="reading-method-capi_cc6d34676772b74e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15151)

  Compute and return group delay of filter object

  **Call shape [`iirfilt_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15151):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [iirfilt.proto.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-733)

  Source: [liquid.h:4029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4029) · [LMX adapter: audio.lm2:15136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15136) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:15136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15136)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4dd5ff2a8644f794).

  <a id="reading-method-capi_4dd5ff2a8644f794"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L9213)

  Print iirfilt object properties to stdout

  **Call shape [`iirfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L9213):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_print(input__q)
  ```

  **C implementation:** [iirfilt.proto.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-506)

  Source: [liquid.h:3974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3974) · [LMX adapter: audio.lm2:9199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9199) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:9199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9199)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4155ed582496446b).

  <a id="reading-method-capi_4155ed582496446b"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9220)

  Reset iirfilt object internals

  **Call shape [`iirfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9220):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_reset(input__q)
  ```

  **C implementation:** [iirfilt.proto.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-535)

  Source: [liquid.h:3977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3977) · [LMX adapter: audio.lm2:9199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9199) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:9199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9199)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a9d2210b31c5cb54).

  <a id="reading-method-capi_a9d2210b31c5cb54"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L15163)

  Set output scaling for filter

  **Call shape [`iirfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L15163):**

  ```lm2
  audio.dsp\liquid_dsp\iirfilt_rrrf_set_scale(input__q input__scale)
  ```

  **C implementation:** [iirfilt.proto.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-553)

  Source: [liquid.h:3980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3980) · [LMX adapter: audio.lm2:15155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15155) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:15155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15155)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_84431ba189449465).

  <a id="reading-method-capi_84431ba189449465"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

<a id="family-dsp-iirfiltsos"></a>
### Second-order sections

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_b`, `_a` | Three numerator and three denominator coefficients of the second-order section. |
| `_x`, `_y` | One input sample and destination for one output sample. |
| `_fc` | Normalized frequency for evaluating group delay. |

- [`audio.dsp\iirfiltsos_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9243)

  Copy object including all internal objects and state

  **Call shape [`iirfiltsos_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9243):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_cccf_copy(input__q)
  ```

  <a id="worked-capi_bed88f9e91f5635b"></a>
  **LMX example · `iirfiltsos_cccf_copy`**

  Collect the inputs of `iirfiltsos_cccf_copy` in one method description.

  ```lm2
  ReadIirfiltsosCccfCopy:
      _q :audio.dsp\liquid_dsp\iirfiltsos_cccf
      return: audio.dsp\liquid_dsp\iirfiltsos_cccf
      run:
          return: audio.dsp\liquid_dsp\iirfiltsos_cccf_copy(_q)
  ```

  Calling `run` yields a `iirfiltsos_cccf` value that another method of the same input type can receive.

  **C implementation:** [iirfiltsos.proto.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-103)

  Source: [liquid.h:4068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4068) · [LMX adapter: audio.lm2:9237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9237) · [liquid.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4128) · [LMX adapter: audio.lm2:9237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9237)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bed88f9e91f5635b).

  <a id="reading-method-capi_bed88f9e91f5635b"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfiltsos_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L28568)

  create 2nd-order infinite impulse response filter

  **Call shape [`iirfiltsos_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L28568):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_cccf_create(input__b input__a)
  ```

  **C implementation:** [iirfiltsos.proto.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-57)

  Source: [liquid.h:4062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4062) · [LMX adapter: audio.lm2:28561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28561) · [liquid.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4128) · [LMX adapter: audio.lm2:28561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28561)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f55f85fe4cf86041).

  <a id="reading-method-capi_f55f85fe4cf86041"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfiltsos_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9253)

  destroy iirfiltsos object, freeing all internal memory

  **Call shape [`iirfiltsos_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9253):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_cccf_destroy(input__q)
  ```

  **C implementation:** [iirfiltsos.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-124)

  Source: [liquid.h:4079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4079) · [LMX adapter: audio.lm2:9247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9247) · [liquid.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4128) · [LMX adapter: audio.lm2:9247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9247)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6133e279589d5e7f).

  <a id="reading-method-capi_6133e279589d5e7f"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfiltsos_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15252)

  compute filter output

  **Call shape [`iirfiltsos_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15252):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_cccf_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirfiltsos.proto.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-175)

  Source: [liquid.h:4088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4088) · [LMX adapter: audio.lm2:15242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15242) · [liquid.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4128) · [LMX adapter: audio.lm2:15242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15242)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3655d19fe2cf4cee).

  <a id="reading-method-capi_3655d19fe2cf4cee"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfiltsos_cccf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L15260)

  compute filter output, direct-form I method

  **Call shape [`iirfiltsos_cccf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L15260):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_cccf_execute_df1(input__q input__x input__y)
  ```

  **C implementation:** [iirfiltsos.proto.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-188)

  Source: [liquid.h:4096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4096) · [LMX adapter: audio.lm2:15242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15242) · [liquid.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4128) · [LMX adapter: audio.lm2:15242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15242)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_707ef84f525a8088).

  <a id="reading-method-capi_707ef84f525a8088"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfiltsos_cccf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L15268)

  compute filter output, direct-form II method

  **Call shape [`iirfiltsos_cccf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L15268):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_cccf_execute_df2(input__q input__x input__y)
  ```

  **C implementation:** [iirfiltsos.proto.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-232)

  Source: [liquid.h:4104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4104) · [LMX adapter: audio.lm2:15242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15242) · [liquid.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4128) · [LMX adapter: audio.lm2:15242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15242)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_85e026624dc21bbf).

  <a id="reading-method-capi_85e026624dc21bbf"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfiltsos_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15237)

  compute and return group delay of filter object

  **Call shape [`iirfiltsos_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15237):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_cccf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [iirfiltsos.proto.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-267)

  Source: [liquid.h:4112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4112) · [LMX adapter: audio.lm2:15229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15229) · [liquid.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4128) · [LMX adapter: audio.lm2:15229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15229)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3c303501ffa97df1).

  <a id="reading-method-capi_3c303501ffa97df1"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfiltsos_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L9259)

  print iirfiltsos object properties to stdout

  **Call shape [`iirfiltsos_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L9259):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_cccf_print(input__q)
  ```

  **C implementation:** [iirfiltsos.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-135)

  Source: [liquid.h:4082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4082) · [LMX adapter: audio.lm2:9247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9247) · [liquid.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4128) · [LMX adapter: audio.lm2:9247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9247)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_22fda9da52eff7e4).

  <a id="reading-method-capi_22fda9da52eff7e4"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfiltsos_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9265)

  clear/reset iirfiltsos object internals

  **Call shape [`iirfiltsos_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9265):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_cccf_reset(input__q)
  ```

  **C implementation:** [iirfiltsos.proto.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-154)

  Source: [liquid.h:4085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4085) · [LMX adapter: audio.lm2:9247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9247) · [liquid.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4128) · [LMX adapter: audio.lm2:9247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9247)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4ddc69b5c4a3f0f7).

  <a id="reading-method-capi_4ddc69b5c4a3f0f7"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfiltsos_cccf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L15282)

  explicitly set 2nd-order IIR filter coefficients

  **Call shape [`iirfiltsos_cccf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L15282):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_cccf_set_coefficients(input__q input__b input__a)
  ```

  **C implementation:** [iirfiltsos.proto.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-78)

  Source: [liquid.h:4071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4071) · [LMX adapter: audio.lm2:15273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15273) · [liquid.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4128) · [LMX adapter: audio.lm2:15273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15273)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f47b2e483746ab68).

  <a id="reading-method-capi_f47b2e483746ab68"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfiltsos_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9276)

  Copy object including all internal objects and state

  **Call shape [`iirfiltsos_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9276):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_crcf_copy(input__q)
  ```

  **C implementation:** [iirfiltsos.proto.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-103)

  Source: [liquid.h:4068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4068) · [LMX adapter: audio.lm2:9270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9270) · [liquid.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4123) · [LMX adapter: audio.lm2:9270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9270)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_980f2a134890dd46).

  <a id="reading-method-capi_980f2a134890dd46"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfiltsos_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L28498)

  create 2nd-order infinite impulse response filter

  **Call shape [`iirfiltsos_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L28498):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_crcf_create(input__b input__a)
  ```

  **C implementation:** [iirfiltsos.proto.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-57)

  Source: [liquid.h:4062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4062) · [LMX adapter: audio.lm2:28491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28491) · [liquid.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4123) · [LMX adapter: audio.lm2:28491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28491)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9f17d2dce2861778).

  <a id="reading-method-capi_9f17d2dce2861778"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfiltsos_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9286)

  destroy iirfiltsos object, freeing all internal memory

  **Call shape [`iirfiltsos_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9286):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_crcf_destroy(input__q)
  ```

  **C implementation:** [iirfiltsos.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-124)

  Source: [liquid.h:4079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4079) · [LMX adapter: audio.lm2:9280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9280) · [liquid.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4123) · [LMX adapter: audio.lm2:9280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9280)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8b390ba193fd8ac).

  <a id="reading-method-capi_f8b390ba193fd8ac"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfiltsos_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15310)

  compute filter output

  **Call shape [`iirfiltsos_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15310):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_crcf_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirfiltsos.proto.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-175)

  Source: [liquid.h:4088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4088) · [LMX adapter: audio.lm2:15300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15300) · [liquid.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4123) · [LMX adapter: audio.lm2:15300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15300)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_418de1b6e64c269e).

  <a id="reading-method-capi_418de1b6e64c269e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfiltsos_crcf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L15318)

  compute filter output, direct-form I method

  **Call shape [`iirfiltsos_crcf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L15318):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_crcf_execute_df1(input__q input__x input__y)
  ```

  **C implementation:** [iirfiltsos.proto.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-188)

  Source: [liquid.h:4096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4096) · [LMX adapter: audio.lm2:15300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15300) · [liquid.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4123) · [LMX adapter: audio.lm2:15300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15300)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c786075b4689b505).

  <a id="reading-method-capi_c786075b4689b505"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfiltsos_crcf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L15326)

  compute filter output, direct-form II method

  **Call shape [`iirfiltsos_crcf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L15326):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_crcf_execute_df2(input__q input__x input__y)
  ```

  **C implementation:** [iirfiltsos.proto.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-232)

  Source: [liquid.h:4104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4104) · [LMX adapter: audio.lm2:15300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15300) · [liquid.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4123) · [LMX adapter: audio.lm2:15300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15300)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_51332b59f045d3c1).

  <a id="reading-method-capi_51332b59f045d3c1"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfiltsos_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15295)

  compute and return group delay of filter object

  **Call shape [`iirfiltsos_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15295):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_crcf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [iirfiltsos.proto.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-267)

  Source: [liquid.h:4112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4112) · [LMX adapter: audio.lm2:15287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15287) · [liquid.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4123) · [LMX adapter: audio.lm2:15287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15287)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4d12711665afd291).

  <a id="reading-method-capi_4d12711665afd291"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfiltsos_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L9292)

  print iirfiltsos object properties to stdout

  **Call shape [`iirfiltsos_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L9292):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_crcf_print(input__q)
  ```

  **C implementation:** [iirfiltsos.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-135)

  Source: [liquid.h:4082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4082) · [LMX adapter: audio.lm2:9280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9280) · [liquid.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4123) · [LMX adapter: audio.lm2:9280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9280)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_de4674e7119f09bd).

  <a id="reading-method-capi_de4674e7119f09bd"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfiltsos_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9298)

  clear/reset iirfiltsos object internals

  **Call shape [`iirfiltsos_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9298):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_crcf_reset(input__q)
  ```

  **C implementation:** [iirfiltsos.proto.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-154)

  Source: [liquid.h:4085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4085) · [LMX adapter: audio.lm2:9280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9280) · [liquid.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4123) · [LMX adapter: audio.lm2:9280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9280)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e857547d35264866).

  <a id="reading-method-capi_e857547d35264866"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfiltsos_crcf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L15340)

  explicitly set 2nd-order IIR filter coefficients

  **Call shape [`iirfiltsos_crcf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L15340):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_crcf_set_coefficients(input__q input__b input__a)
  ```

  **C implementation:** [iirfiltsos.proto.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-78)

  Source: [liquid.h:4071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4071) · [LMX adapter: audio.lm2:15331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15331) · [liquid.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4123) · [LMX adapter: audio.lm2:15331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15331)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f991b26970849b7f).

  <a id="reading-method-capi_f991b26970849b7f"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfiltsos_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9309)

  Copy object including all internal objects and state

  **Call shape [`iirfiltsos_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9309):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_rrrf_copy(input__q)
  ```

  **C implementation:** [iirfiltsos.proto.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-103)

  Source: [liquid.h:4068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4068) · [LMX adapter: audio.lm2:9303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9303) · [liquid.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4118) · [LMX adapter: audio.lm2:9303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9303)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cc0a5b69d097f2f3).

  <a id="reading-method-capi_cc0a5b69d097f2f3"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfiltsos_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L28509)

  create 2nd-order infinite impulse response filter

  **Call shape [`iirfiltsos_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L28509):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_rrrf_create(input__b input__a)
  ```

  **C implementation:** [iirfiltsos.proto.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-57)

  Source: [liquid.h:4062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4062) · [LMX adapter: audio.lm2:28502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28502) · [liquid.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4118) · [LMX adapter: audio.lm2:28502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-28502)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_df596f096cf070e0).

  <a id="reading-method-capi_df596f096cf070e0"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfiltsos_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9319)

  destroy iirfiltsos object, freeing all internal memory

  **Call shape [`iirfiltsos_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9319):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_rrrf_destroy(input__q)
  ```

  **C implementation:** [iirfiltsos.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-124)

  Source: [liquid.h:4079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4079) · [LMX adapter: audio.lm2:9313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9313) · [liquid.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4118) · [LMX adapter: audio.lm2:9313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9313)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_612427eb2f9af6c2).

  <a id="reading-method-capi_612427eb2f9af6c2"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfiltsos_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15368)

  compute filter output

  **Call shape [`iirfiltsos_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15368):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_rrrf_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirfiltsos.proto.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-175)

  Source: [liquid.h:4088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4088) · [LMX adapter: audio.lm2:15358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15358) · [liquid.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4118) · [LMX adapter: audio.lm2:15358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15358)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_46a5b54d11316a16).

  <a id="reading-method-capi_46a5b54d11316a16"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfiltsos_rrrf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L15376)

  compute filter output, direct-form I method

  **Call shape [`iirfiltsos_rrrf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L15376):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_rrrf_execute_df1(input__q input__x input__y)
  ```

  **C implementation:** [iirfiltsos.proto.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-188)

  Source: [liquid.h:4096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4096) · [LMX adapter: audio.lm2:15358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15358) · [liquid.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4118) · [LMX adapter: audio.lm2:15358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15358)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1fd470a31396f526).

  <a id="reading-method-capi_1fd470a31396f526"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfiltsos_rrrf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L15384)

  compute filter output, direct-form II method

  **Call shape [`iirfiltsos_rrrf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L15384):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_rrrf_execute_df2(input__q input__x input__y)
  ```

  **C implementation:** [iirfiltsos.proto.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-232)

  Source: [liquid.h:4104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4104) · [LMX adapter: audio.lm2:15358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15358) · [liquid.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4118) · [LMX adapter: audio.lm2:15358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15358)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e509f1f28a0cf488).

  <a id="reading-method-capi_e509f1f28a0cf488"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfiltsos_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15353)

  compute and return group delay of filter object

  **Call shape [`iirfiltsos_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15353):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_rrrf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [iirfiltsos.proto.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-267)

  Source: [liquid.h:4112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4112) · [LMX adapter: audio.lm2:15345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15345) · [liquid.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4118) · [LMX adapter: audio.lm2:15345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15345)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a221c7613609bc8a).

  <a id="reading-method-capi_a221c7613609bc8a"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfiltsos_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L9325)

  print iirfiltsos object properties to stdout

  **Call shape [`iirfiltsos_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L9325):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_rrrf_print(input__q)
  ```

  **C implementation:** [iirfiltsos.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-135)

  Source: [liquid.h:4082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4082) · [LMX adapter: audio.lm2:9313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9313) · [liquid.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4118) · [LMX adapter: audio.lm2:9313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9313)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f64d11be41a7c085).

  <a id="reading-method-capi_f64d11be41a7c085"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfiltsos_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9331)

  clear/reset iirfiltsos object internals

  **Call shape [`iirfiltsos_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9331):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_rrrf_reset(input__q)
  ```

  **C implementation:** [iirfiltsos.proto.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-154)

  Source: [liquid.h:4085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4085) · [LMX adapter: audio.lm2:9313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9313) · [liquid.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4118) · [LMX adapter: audio.lm2:9313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9313)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b20b8ef1fe89ecf3).

  <a id="reading-method-capi_b20b8ef1fe89ecf3"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirfiltsos_rrrf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L15398)

  explicitly set 2nd-order IIR filter coefficients

  **Call shape [`iirfiltsos_rrrf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L15398):**

  ```lm2
  audio.dsp\liquid_dsp\iirfiltsos_rrrf_set_coefficients(input__q input__b input__a)
  ```

  **C implementation:** [iirfiltsos.proto.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-78)

  Source: [liquid.h:4071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4071) · [LMX adapter: audio.lm2:15389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15389) · [liquid.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4118) · [LMX adapter: audio.lm2:15389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15389)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_53df9d715b13434a).

  <a id="reading-method-capi_53df9d715b13434a"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

<a id="family-dsp-hilbert"></a>
### Hilbert transforms

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | Hilbert decimator: `2×_n` real input samples → `_n` complex outputs. Interpolator: `_n` complex inputs → `2×_n` real outputs. |
| `_ftype`, `_as`, `_ap` | FIR semi-length or IIR prototype type; attenuation/ripple are in dB. |

- [`audio.dsp\iirhilbf_c2r_execute`](../../docs/core_catalog/bindings/audio.lm2#L15428)

  Execute Hilbert transform (complex to real)

  **Call shape [`iirhilbf_c2r_execute`](../../docs/core_catalog/bindings/audio.lm2#L15428):**

  ```lm2
  audio.dsp\liquid_dsp\iirhilbf_c2r_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirhilb.proto.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=en#line-190)

  Source: [liquid.h:3744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3744) · [LMX adapter: audio.lm2:15418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15418) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:15418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15418)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bbc86634a5a64948).

  <a id="reading-method-capi_bbc86634a5a64948"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirhilbf_c2r_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15494)

  Execute Hilbert transform (complex to real) on a block of samples

  **Call shape [`iirhilbf_c2r_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15494):**

  ```lm2
  audio.dsp\liquid_dsp\iirhilbf_c2r_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [iirhilb.proto.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=en#line-226)

  Source: [liquid.h:3752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3752) · [LMX adapter: audio.lm2:15482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15482) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:15482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15482)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d47842fb32c8b4a5).

  <a id="reading-method-capi_d47842fb32c8b4a5"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirhilbf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9342)

  Copy object including all internal objects and state

  **Call shape [`iirhilbf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9342):**

  ```lm2
  audio.dsp\liquid_dsp\iirhilbf_copy(input__q)
  ```

  <a id="worked-capi_06031fdb66c1548b"></a>
  **LMX example · `iirhilbf_copy`**

  Collect the inputs of `iirhilbf_copy` in one method description.

  ```lm2
  ReadIirhilbfCopy:
      _q :audio.dsp\liquid_dsp\iirhilbf
      return: audio.dsp\liquid_dsp\iirhilbf
      run:
          return: audio.dsp\liquid_dsp\iirhilbf_copy(_q)
  ```

  Calling `run` yields a `iirhilbf` value that another method of the same input type can receive.

  **C implementation:** [iirhilb.proto.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=en#line-81)

  Source: [liquid.h:3709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3709) · [LMX adapter: audio.lm2:9336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9336) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:9336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9336)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_06031fdb66c1548b).

  <a id="reading-method-capi_06031fdb66c1548b"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirhilbf_create`](../../docs/core_catalog/bindings/audio.lm2#L16502)

  Create a iirhilb object with a particular filter type, order, and desired pass- and stop-band attenuation.

  **Call shape [`iirhilbf_create`](../../docs/core_catalog/bindings/audio.lm2#L16502):**

  ```lm2
  audio.dsp\liquid_dsp\iirhilbf_create(input__ftype input__n input__ap input__as)
  ```

  **C implementation:** [iirhilb.proto.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=en#line-42)

  Source: [liquid.h:3698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3698) · [LMX adapter: audio.lm2:16491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16491) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:16491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16491)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_56b053aa2803171d).

  <a id="reading-method-capi_56b053aa2803171d"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirhilbf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30940)

  Create a default iirhilb object with a particular filter order.

  **Call shape [`iirhilbf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30940):**

  ```lm2
  audio.dsp\liquid_dsp\iirhilbf_create_default(input__n)
  ```

  **C implementation:** [iirhilb.proto.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=en#line-69)

  Source: [liquid.h:3712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3712) · [LMX adapter: audio.lm2:30934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30934) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:30934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30934)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0f9e1651450232d2).

  <a id="reading-method-capi_0f9e1651450232d2"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirhilbf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L15451)

  Execute Hilbert transform decimator (real to complex)

  **Call shape [`iirhilbf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L15451):**

  ```lm2
  audio.dsp\liquid_dsp\iirhilbf_decim_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirhilb.proto.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=en#line-241)

  Source: [liquid.h:3762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3762) · [LMX adapter: audio.lm2:15441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15441) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:15441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15441)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_13686fc3217d9321).

  <a id="reading-method-capi_13686fc3217d9321"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirhilbf_decim_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15468)

  Execute Hilbert transform decimator (real to complex) on a block of samples

  **Call shape [`iirhilbf_decim_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15468):**

  ```lm2
  audio.dsp\liquid_dsp\iirhilbf_decim_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [iirhilb.proto.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=en#line-273)

  Source: [liquid.h:3770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3770) · [LMX adapter: audio.lm2:15456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15456) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:15456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15456)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ebb354da26f926ed).

  <a id="reading-method-capi_ebb354da26f926ed"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirhilbf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9352)

  Destroy finite impulse response Hilbert transform, freeing all internally-allocated memory and objects.

  **Call shape [`iirhilbf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9352):**

  ```lm2
  audio.dsp\liquid_dsp\iirhilbf_destroy(input__q)
  ```

  **C implementation:** [iirhilb.proto.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=en#line-99)

  Source: [liquid.h:3716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3716) · [LMX adapter: audio.lm2:9346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9346) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:9346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9346)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0148bb9754f390ab).

  <a id="reading-method-capi_0148bb9754f390ab"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirhilbf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L15436)

  Execute Hilbert transform interpolator (real to complex)

  **Call shape [`iirhilbf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L15436):**

  ```lm2
  audio.dsp\liquid_dsp\iirhilbf_interp_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirhilb.proto.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=en#line-289)

  Source: [liquid.h:3781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3781) · [LMX adapter: audio.lm2:15418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15418) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:15418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15418)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eaaf6621cd9f57ff).

  <a id="reading-method-capi_eaaf6621cd9f57ff"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirhilbf_interp_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15503)

  Execute Hilbert transform interpolator (complex to real) on a block of samples

  **Call shape [`iirhilbf_interp_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15503):**

  ```lm2
  audio.dsp\liquid_dsp\iirhilbf_interp_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [iirhilb.proto.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=en#line-321)

  Source: [liquid.h:3789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3789) · [LMX adapter: audio.lm2:15482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15482) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:15482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15482)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_431343c1135cae17).

  <a id="reading-method-capi_431343c1135cae17"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirhilbf_print`](../../docs/core_catalog/bindings/audio.lm2#L9358)

  Print iirhilb object internals to stdout

  **Call shape [`iirhilbf_print`](../../docs/core_catalog/bindings/audio.lm2#L9358):**

  ```lm2
  audio.dsp\liquid_dsp\iirhilbf_print(input__q)
  ```

  **C implementation:** [iirhilb.proto.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=en#line-114)

  Source: [liquid.h:3720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3720) · [LMX adapter: audio.lm2:9346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9346) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:9346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9346)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_86d392ab90bbca34).

  <a id="reading-method-capi_86d392ab90bbca34"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirhilbf_r2c_execute`](../../docs/core_catalog/bindings/audio.lm2#L15413)

  Execute Hilbert transform (real to complex)

  **Call shape [`iirhilbf_r2c_execute`](../../docs/core_catalog/bindings/audio.lm2#L15413):**

  ```lm2
  audio.dsp\liquid_dsp\iirhilbf_r2c_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirhilb.proto.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=en#line-138)

  Source: [liquid.h:3726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3726) · [LMX adapter: audio.lm2:15403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15403) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:15403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15403)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d93e5dc257ad87be).

  <a id="reading-method-capi_d93e5dc257ad87be"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirhilbf_r2c_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15477)

  Execute Hilbert transform (real to complex) on a block of samples

  **Call shape [`iirhilbf_r2c_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15477):**

  ```lm2
  audio.dsp\liquid_dsp\iirhilbf_r2c_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [iirhilb.proto.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=en#line-175)

  Source: [liquid.h:3734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3734) · [LMX adapter: audio.lm2:15456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15456) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:15456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15456)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_92e5103f2b16e543).

  <a id="reading-method-capi_92e5103f2b16e543"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirhilbf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9364)

  Reset iirhilb object internal state

  **Call shape [`iirhilbf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9364):**

  ```lm2
  audio.dsp\liquid_dsp\iirhilbf_reset(input__q)
  ```

  **C implementation:** [iirhilb.proto.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=en#line-121)

  Source: [liquid.h:3723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3723) · [LMX adapter: audio.lm2:9346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9346) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:9346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9346)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5b5b21be41b7a071).

  <a id="reading-method-capi_5b5b21be41b7a071"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

<a id="family-dsp-iirinterp"></a>
### IIR interpolation

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | One input sample produces M outputs. In `execute_block`, the input has `_n` elements and the output `_n×M`. |
| `_b`, `_nb`, `_a`, `_na` | IIR numerator and denominator coefficients with separate lengths `_nb` and `_na`. |
| `_M` | Integer sample-rate change factor. |
| `_ftype` | Prototype type; for pulse-shaping filters, `_k` is samples per symbol, `_m` delay in symbols, `_beta` roll-off, and `_dt`/`_mu` a fractional-sample offset. |
| `_fc`, `_f0`, `_as`, `_ap` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |

- [`audio.dsp\iirinterp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9375)

  Copy object including all internal objects and state

  **Call shape [`iirinterp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9375):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_cccf_copy(input__q)
  ```

  <a id="worked-capi_b832d9d742c8849e"></a>
  **LMX example · `iirinterp_cccf_copy`**

  Collect the inputs of `iirinterp_cccf_copy` in one method description.

  ```lm2
  ReadIirinterpCccfCopy:
      _q :audio.dsp\liquid_dsp\iirinterp_cccf
      return: audio.dsp\liquid_dsp\iirinterp_cccf
      run:
          return: audio.dsp\liquid_dsp\iirinterp_cccf_copy(_q)
  ```

  Calling `run` yields a `iirinterp_cccf` value that another method of the same input type can receive.

  **C implementation:** [iirinterp.proto.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-115)

  Source: [liquid.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4482) · [LMX adapter: audio.lm2:9369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9369) · [liquid.h:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4529) · [LMX adapter: audio.lm2:9369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9369)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b832d9d742c8849e).

  <a id="reading-method-capi_b832d9d742c8849e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirinterp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25529)

  Create infinite impulse response interpolator from external coefficients. Note that the number of feed-forward and feed-back coefficients do not need to be equal, but they do need to be non-zero. Furthermore, the first feed-back coefficient \(a_0\) cannot be equal to zero, otherwise the filter will be invalid as this value is factored out from all coefficients. For stability reasons the number of coefficients should reasonably not exceed about 8 for single-precision floating-point.

  **Call shape [`iirinterp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25529):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_cccf_create(input__M input__b input__nb input__a input__na)
  ```

  **C implementation:** [iirinterp.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-45)

  Source: [liquid.h:4435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4435) · [LMX adapter: audio.lm2:25512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25512) · [liquid.h:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4529) · [LMX adapter: audio.lm2:25512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25512)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3b2fb7f3966b13e4).

  <a id="reading-method-capi_3b2fb7f3966b13e4"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirinterp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30396)

  Create interpolator object with default Butterworth prototype

  **Call shape [`iirinterp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30396):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_cccf_create_default(input__M input__order)
  ```

  **C implementation:** [iirinterp.proto.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-69)

  Source: [liquid.h:4455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4455) · [LMX adapter: audio.lm2:30389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30389) · [liquid.h:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4529) · [LMX adapter: audio.lm2:30389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30389)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a756881d3259e3f2).

  <a id="reading-method-capi_a756881d3259e3f2"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirinterp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L24997)

  Create IIR interpolator from prototype

  **Call shape [`iirinterp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L24997):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_cccf_create_prototype(input__M input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  **C implementation:** [iirinterp.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-85)

  Source: [liquid.h:4461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4461) · [LMX adapter: audio.lm2:24978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24978) · [liquid.h:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4529) · [LMX adapter: audio.lm2:24978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24978)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cdaf7a2859bf96bb).

  <a id="reading-method-capi_cdaf7a2859bf96bb"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirinterp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9385)

  Destroy interpolator object and free internal memory

  **Call shape [`iirinterp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9385):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_cccf_destroy(input__q)
  ```

  **C implementation:** [iirinterp.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-131)

  Source: [liquid.h:4485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4485) · [LMX adapter: audio.lm2:9379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9379) · [liquid.h:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4529) · [LMX adapter: audio.lm2:9379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9379)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4374b2abdbd66b38).

  <a id="reading-method-capi_4374b2abdbd66b38"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirinterp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15531)

  Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)

  **Call shape [`iirinterp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15531):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_cccf_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirinterp.proto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-155)

  Source: [liquid.h:4494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4494) · [LMX adapter: audio.lm2:15521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15521) · [liquid.h:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4529) · [LMX adapter: audio.lm2:15521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15521)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_30a5a57e160e1db5).

  <a id="reading-method-capi_30a5a57e160e1db5"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirinterp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15548)

  Execute interpolation on block of input samples

  **Call shape [`iirinterp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15548):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_cccf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [iirinterp.proto.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-171)

  Source: [liquid.h:4503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4503) · [LMX adapter: audio.lm2:15536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15536) · [liquid.h:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4529) · [LMX adapter: audio.lm2:15536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15536)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_140f302dfb0e1077).

  <a id="reading-method-capi_140f302dfb0e1077"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirinterp_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15516)

  Compute and return group delay of object

  **Call shape [`iirinterp_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15516):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_cccf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [iirinterp.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-187)

  Source: [liquid.h:4513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4513) · [LMX adapter: audio.lm2:15508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15508) · [liquid.h:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4529) · [LMX adapter: audio.lm2:15508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15508)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a33249ad7ff16934).

  <a id="reading-method-capi_a33249ad7ff16934"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirinterp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L9391)

  Print interpolator object internals to stdout

  **Call shape [`iirinterp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L9391):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_cccf_print(input__q)
  ```

  **C implementation:** [iirinterp.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-139)

  Source: [liquid.h:4488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4488) · [LMX adapter: audio.lm2:9379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9379) · [liquid.h:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4529) · [LMX adapter: audio.lm2:9379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9379)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e58def10e6c8a86c).

  <a id="reading-method-capi_e58def10e6c8a86c"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirinterp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9397)

  Reset interpolator object

  **Call shape [`iirinterp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9397):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_cccf_reset(input__q)
  ```

  **C implementation:** [iirinterp.proto.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-146)

  Source: [liquid.h:4491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4491) · [LMX adapter: audio.lm2:9379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9379) · [liquid.h:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4529) · [LMX adapter: audio.lm2:9379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9379)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b4fa7cb3f75932ae).

  <a id="reading-method-capi_b4fa7cb3f75932ae"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirinterp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9408)

  Copy object including all internal objects and state

  **Call shape [`iirinterp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9408):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_crcf_copy(input__q)
  ```

  **C implementation:** [iirinterp.proto.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-115)

  Source: [liquid.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4482) · [LMX adapter: audio.lm2:9402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9402) · [liquid.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4524) · [LMX adapter: audio.lm2:9402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9402)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ec932455b6464e3f).

  <a id="reading-method-capi_ec932455b6464e3f"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirinterp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L25300)

  Create infinite impulse response interpolator from external coefficients. Note that the number of feed-forward and feed-back coefficients do not need to be equal, but they do need to be non-zero. Furthermore, the first feed-back coefficient \(a_0\) cannot be equal to zero, otherwise the filter will be invalid as this value is factored out from all coefficients. For stability reasons the number of coefficients should reasonably not exceed about 8 for single-precision floating-point.

  **Call shape [`iirinterp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L25300):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_crcf_create(input__M input__b input__nb input__a input__na)
  ```

  **C implementation:** [iirinterp.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-45)

  Source: [liquid.h:4435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4435) · [LMX adapter: audio.lm2:25283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25283) · [liquid.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4524) · [LMX adapter: audio.lm2:25283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25283)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9793eefb841489d2).

  <a id="reading-method-capi_9793eefb841489d2"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirinterp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30407)

  Create interpolator object with default Butterworth prototype

  **Call shape [`iirinterp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30407):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_crcf_create_default(input__M input__order)
  ```

  **C implementation:** [iirinterp.proto.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-69)

  Source: [liquid.h:4455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4455) · [LMX adapter: audio.lm2:30400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30400) · [liquid.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4524) · [LMX adapter: audio.lm2:30400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30400)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e583350925eddc4d).

  <a id="reading-method-capi_e583350925eddc4d"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirinterp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L25020)

  Create IIR interpolator from prototype

  **Call shape [`iirinterp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L25020):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_crcf_create_prototype(input__M input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  **C implementation:** [iirinterp.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-85)

  Source: [liquid.h:4461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4461) · [LMX adapter: audio.lm2:25001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25001) · [liquid.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4524) · [LMX adapter: audio.lm2:25001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25001)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d6663cc2a424d91).

  <a id="reading-method-capi_2d6663cc2a424d91"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirinterp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9418)

  Destroy interpolator object and free internal memory

  **Call shape [`iirinterp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9418):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_crcf_destroy(input__q)
  ```

  **C implementation:** [iirinterp.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-131)

  Source: [liquid.h:4485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4485) · [LMX adapter: audio.lm2:9412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9412) · [liquid.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4524) · [LMX adapter: audio.lm2:9412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9412)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bdca21278ea09bd1).

  <a id="reading-method-capi_bdca21278ea09bd1"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirinterp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15576)

  Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)

  **Call shape [`iirinterp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15576):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_crcf_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirinterp.proto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-155)

  Source: [liquid.h:4494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4494) · [LMX adapter: audio.lm2:15566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15566) · [liquid.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4524) · [LMX adapter: audio.lm2:15566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15566)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_723d944c0614b79a).

  <a id="reading-method-capi_723d944c0614b79a"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirinterp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15593)

  Execute interpolation on block of input samples

  **Call shape [`iirinterp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15593):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [iirinterp.proto.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-171)

  Source: [liquid.h:4503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4503) · [LMX adapter: audio.lm2:15581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15581) · [liquid.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4524) · [LMX adapter: audio.lm2:15581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_781885c46e2b9b8a).

  <a id="reading-method-capi_781885c46e2b9b8a"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirinterp_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15561)

  Compute and return group delay of object

  **Call shape [`iirinterp_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15561):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_crcf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [iirinterp.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-187)

  Source: [liquid.h:4513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4513) · [LMX adapter: audio.lm2:15553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15553) · [liquid.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4524) · [LMX adapter: audio.lm2:15553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15553)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d332240456ae23e2).

  <a id="reading-method-capi_d332240456ae23e2"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirinterp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L9424)

  Print interpolator object internals to stdout

  **Call shape [`iirinterp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L9424):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_crcf_print(input__q)
  ```

  **C implementation:** [iirinterp.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-139)

  Source: [liquid.h:4488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4488) · [LMX adapter: audio.lm2:9412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9412) · [liquid.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4524) · [LMX adapter: audio.lm2:9412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9412)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_97871099d92dbec7).

  <a id="reading-method-capi_97871099d92dbec7"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirinterp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9430)

  Reset interpolator object

  **Call shape [`iirinterp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9430):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_crcf_reset(input__q)
  ```

  **C implementation:** [iirinterp.proto.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-146)

  Source: [liquid.h:4491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4491) · [LMX adapter: audio.lm2:9412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9412) · [liquid.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4524) · [LMX adapter: audio.lm2:9412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9412)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3ffb3685db6520de).

  <a id="reading-method-capi_3ffb3685db6520de"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirinterp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9441)

  Copy object including all internal objects and state

  **Call shape [`iirinterp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L9441):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_rrrf_copy(input__q)
  ```

  **C implementation:** [iirinterp.proto.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-115)

  Source: [liquid.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4482) · [LMX adapter: audio.lm2:9435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9435) · [liquid.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4519) · [LMX adapter: audio.lm2:9435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9435)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_604977bb147f2ecf).

  <a id="reading-method-capi_604977bb147f2ecf"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirinterp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L25321)

  Create infinite impulse response interpolator from external coefficients. Note that the number of feed-forward and feed-back coefficients do not need to be equal, but they do need to be non-zero. Furthermore, the first feed-back coefficient \(a_0\) cannot be equal to zero, otherwise the filter will be invalid as this value is factored out from all coefficients. For stability reasons the number of coefficients should reasonably not exceed about 8 for single-precision floating-point.

  **Call shape [`iirinterp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L25321):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_rrrf_create(input__M input__b input__nb input__a input__na)
  ```

  **C implementation:** [iirinterp.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-45)

  Source: [liquid.h:4435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4435) · [LMX adapter: audio.lm2:25304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25304) · [liquid.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4519) · [LMX adapter: audio.lm2:25304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25304)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0cdfc5a18edfb57d).

  <a id="reading-method-capi_0cdfc5a18edfb57d"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirinterp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30418)

  Create interpolator object with default Butterworth prototype

  **Call shape [`iirinterp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30418):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_rrrf_create_default(input__M input__order)
  ```

  **C implementation:** [iirinterp.proto.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-69)

  Source: [liquid.h:4455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4455) · [LMX adapter: audio.lm2:30411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30411) · [liquid.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4519) · [LMX adapter: audio.lm2:30411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30411)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_691eb069a440f3f6).

  <a id="reading-method-capi_691eb069a440f3f6"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirinterp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L25043)

  Create IIR interpolator from prototype

  **Call shape [`iirinterp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L25043):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_rrrf_create_prototype(input__M input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  **C implementation:** [iirinterp.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-85)

  Source: [liquid.h:4461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4461) · [LMX adapter: audio.lm2:25024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25024) · [liquid.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4519) · [LMX adapter: audio.lm2:25024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25024)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_71538ce751a1b8f4).

  <a id="reading-method-capi_71538ce751a1b8f4"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirinterp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9451)

  Destroy interpolator object and free internal memory

  **Call shape [`iirinterp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9451):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_rrrf_destroy(input__q)
  ```

  **C implementation:** [iirinterp.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-131)

  Source: [liquid.h:4485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4485) · [LMX adapter: audio.lm2:9445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9445) · [liquid.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4519) · [LMX adapter: audio.lm2:9445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9445)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_12245c799040fe02).

  <a id="reading-method-capi_12245c799040fe02"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirinterp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15621)

  Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)

  **Call shape [`iirinterp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L15621):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_rrrf_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirinterp.proto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-155)

  Source: [liquid.h:4494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4494) · [LMX adapter: audio.lm2:15611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15611) · [liquid.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4519) · [LMX adapter: audio.lm2:15611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15611)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dd04a1b8c86e9d05).

  <a id="reading-method-capi_dd04a1b8c86e9d05"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirinterp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15638)

  Execute interpolation on block of input samples

  **Call shape [`iirinterp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L15638):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [iirinterp.proto.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-171)

  Source: [liquid.h:4503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4503) · [LMX adapter: audio.lm2:15626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15626) · [liquid.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4519) · [LMX adapter: audio.lm2:15626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15626)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bd9f37ed3dceaf5a).

  <a id="reading-method-capi_bd9f37ed3dceaf5a"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirinterp_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15606)

  Compute and return group delay of object

  **Call shape [`iirinterp_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L15606):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_rrrf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [iirinterp.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-187)

  Source: [liquid.h:4513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4513) · [LMX adapter: audio.lm2:15598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15598) · [liquid.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4519) · [LMX adapter: audio.lm2:15598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15598)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0691e72cc69a7942).

  <a id="reading-method-capi_0691e72cc69a7942"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirinterp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L9457)

  Print interpolator object internals to stdout

  **Call shape [`iirinterp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L9457):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_rrrf_print(input__q)
  ```

  **C implementation:** [iirinterp.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-139)

  Source: [liquid.h:4488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4488) · [LMX adapter: audio.lm2:9445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9445) · [liquid.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4519) · [LMX adapter: audio.lm2:9445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9445)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4639f9321fde3eaf).

  <a id="reading-method-capi_4639f9321fde3eaf"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\iirinterp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9463)

  Reset interpolator object

  **Call shape [`iirinterp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L9463):**

  ```lm2
  audio.dsp\liquid_dsp\iirinterp_rrrf_reset(input__q)
  ```

  **C implementation:** [iirinterp.proto.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-146)

  Source: [liquid.h:4491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4491) · [LMX adapter: audio.lm2:9445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9445) · [liquid.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4519) · [LMX adapter: audio.lm2:9445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9445)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_640bbc83219e6102).

  <a id="reading-method-capi_640bbc83219e6102"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

<a id="family-dsp-filter-analysis"></a>
### Filter characteristics

| Arguments | Meaning and use |
| --- | --- |
| `_h`, `_h_len` | Filter coefficients and their count. |
| `_g`, `_g_len`, `_lag` | Second filter and its length for correlation; `_lag` is a sample offset. |
| `_fc`, `_H`, `_nfft` | Normalized frequency, complex-response destination and FFT size for response evaluation. |
| `_rms`, `_max` | Output RMS and maximum values of the characteristic computed by the selected function. |

- [`audio.dsp\liquid_filter_autocorr`](../../docs/core_catalog/bindings/audio.lm2#L19517)

  liquid_filter_autocorr()

  **Call shape [`liquid_filter_autocorr`](../../docs/core_catalog/bindings/audio.lm2#L19517):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_filter_autocorr(input__h input__h_len input__lag)
  ```

  <a id="worked-capi_bb3d0c17aae3734f"></a>
  **LMX example · `liquid_filter_autocorr`**

  Measure how far the result of `liquid_filter_autocorr` lies from `reference`.

  ```lm2
  float:
      observed := audio.dsp\liquid_dsp\liquid_filter_autocorr(_h _h_len _lag)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  <details>
  <summary>Details from the library documentation</summary>

  Compute auto-correlation of filter at a specific lag.

  filter analysis

  liquid_filter_autocorr()

  Compute auto-correlation of filter at a specific lag.

  </details>

  **C implementation:** [firdes.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-503)

  Source: [firdes.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-492) · [liquid.h:2879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2879) · [LMX adapter: audio.lm2:19507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19507)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bb3d0c17aae3734f).

  <a id="reading-method-capi_bb3d0c17aae3734f"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\liquid_filter_crosscorr`](../../docs/core_catalog/bindings/audio.lm2#L19732)

  liquid_filter_crosscorr()

  **Call shape [`liquid_filter_crosscorr`](../../docs/core_catalog/bindings/audio.lm2#L19732):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_filter_crosscorr(input__h input__h_len input__g input__g_len input__lag)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Compute cross-correlation of two filters at a specific lag.

  liquid_filter_crosscorr()

  Compute cross-correlation of two filters at a specific lag.

  </details>

  **C implementation:** [firdes.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-531)

  Source: [firdes.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-522) · [liquid.h:2890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2890) · [LMX adapter: audio.lm2:19718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19718)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bc5bc098c9c19d9e).

  <a id="reading-method-capi_bc5bc098c9c19d9e"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\liquid_filter_energy`](../../docs/core_catalog/bindings/audio.lm2#L19502)

  Compute relative out-of-band energy

  **Call shape [`liquid_filter_energy`](../../docs/core_catalog/bindings/audio.lm2#L19502):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_filter_energy(input__h input__h_len input__fc input__nfft)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Compute relative out-of-band energy

  </details>

  **C implementation:** [firdes.c:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-621)

  Source: [firdes.c:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-615) · [liquid.h:2921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2921) · [LMX adapter: audio.lm2:19490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19490)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c8364b87c175e8a7).

  <a id="reading-method-capi_c8364b87c175e8a7"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\liquid_filter_isi`](../../docs/core_catalog/bindings/audio.lm2#L20005)

  liquid_filter_isi()

  **Call shape [`liquid_filter_isi`](../../docs/core_catalog/bindings/audio.lm2#L20005):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_filter_isi(input__h input__k input__m input__rms input__max)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Compute inter-symbol interference (ISI)--both RMS and
  maximum--for the filter _h.

  liquid_filter_isi()

  Compute inter-symbol interference (ISI)--both RMS and
  maximum--for the filter _h.

  </details>

  **C implementation:** [firdes.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-585)

  Source: [firdes.c:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-575) · [liquid.h:2905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2905) · [LMX adapter: audio.lm2:19994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19994)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_530fbdcccb9f56fe).

  <a id="reading-method-capi_530fbdcccb9f56fe"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\liquid_freqrespcf`](../../docs/core_catalog/bindings/audio.lm2#L21145)

  Get static frequency response from filter coefficients at particular frequency with complex coefficients

  **Call shape [`liquid_freqrespcf`](../../docs/core_catalog/bindings/audio.lm2#L21145):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_freqrespcf(input__h input__h_len input__fc input__H)
  ```

  **C implementation:** [firdes.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-702)

  Source: [liquid.h:2943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2943) · [LMX adapter: audio.lm2:21133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21133) · [liquid.h:2949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2949) · [LMX adapter: audio.lm2:21133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21133)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_16e5e76aae4d02ac).

  <a id="reading-method-capi_16e5e76aae4d02ac"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_freqrespf`](../../docs/core_catalog/bindings/audio.lm2#L19485)

  Get static frequency response from filter coefficients at particular frequency with real-valued coefficients

  **Call shape [`liquid_freqrespf`](../../docs/core_catalog/bindings/audio.lm2#L19485):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_freqrespf(input__h input__h_len input__fc input__H)
  ```

  **C implementation:** [firdes.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-680)

  Source: [liquid.h:2932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2932) · [LMX adapter: audio.lm2:19473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19473) · [liquid.h:2938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2938) · [LMX adapter: audio.lm2:19473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19473)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6d6666447cca4f27).

  <a id="reading-method-capi_6d6666447cca4f27"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_levinson`](../../docs/core_catalog/bindings/audio.lm2#L19627)

  solve the Yule-Walker equations using Levinson-Durbin recursion for _symmetric_ autocorrelation

  **Call shape [`liquid_levinson`](../../docs/core_catalog/bindings/audio.lm2#L19627):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_levinson(input__r input__p input__a input__e)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTES:
  By definition _a[0] = 1.0

  solve the Yule-Walker equations using Levinson-Durbin recursion
  for _symmetric_ autocorrelation

  NOTES:
  By definition _a[0] = 1.0

  </details>

  **C implementation:** [lpc.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Flpc.c&lang=en#line-78)

  Source: [lpc.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Flpc.c&lang=en#line-69) · [liquid.h:3195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3195) · [LMX adapter: audio.lm2:19617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19617)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a6c9fe3fefa004f6).

  <a id="reading-method-capi_a6c9fe3fefa004f6"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\liquid_lpc`](../../docs/core_catalog/bindings/audio.lm2#L20021)

  linear prediction

  **Call shape [`liquid_lpc`](../../docs/core_catalog/bindings/audio.lm2#L20021):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_lpc(input__x input__n input__p input__a input__g)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  compute the linear prediction coefficients for an input signal _x
  _e      :   prediction error variance, [size: _p+1 x 1]

  compute the linear prediction coefficients for an input signal _x
  _e      :   prediction error variance [size: _p+1 x 1]

  </details>

  **C implementation:** [lpc.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Flpc.c&lang=en#line-39)

  Source: [lpc.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Flpc.c&lang=en#line-34) · [liquid.h:3179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3179) · [LMX adapter: audio.lm2:20009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20009)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f02b66c8a16d644b).

  <a id="reading-method-capi_f02b66c8a16d644b"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

<a id="family-dsp-ordfilt"></a>
### Order statistics

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_n`, `_k`, `_m` | Window length and selected rank; the constructor specifies a window of `_n` or `2×_m+1`. |
| `_x`, `_y`, `_n` | Input `_x` and output `_y` samples; block forms process `_n` elements. |

- [`audio.dsp\ordfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27749)

  Copy object including all internal objects and state

  **Call shape [`ordfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L27749):**

  ```lm2
  audio.dsp\liquid_dsp\ordfilt_rrrf_copy(input__q)
  ```

  <a id="worked-capi_b6d2ad944d6ef065"></a>
  **LMX example · `ordfilt_rrrf_copy`**

  Collect the inputs of `ordfilt_rrrf_copy` in one method description.

  ```lm2
  ReadOrdfiltRrrfCopy:
      _q :audio.dsp\liquid_dsp\ordfilt_rrrf
      return: audio.dsp\liquid_dsp\ordfilt_rrrf
      run:
          return: audio.dsp\liquid_dsp\ordfilt_rrrf_copy(_q)
  ```

  Calling `run` yields a `ordfilt_rrrf` value that another method of the same input type can receive.

  **C implementation:** [ordfilt.proto.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=en#line-100)

  Source: [liquid.h:5687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5687) · [LMX adapter: audio.lm2:27743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27743) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:27743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27743)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b6d2ad944d6ef065).

  <a id="reading-method-capi_b6d2ad944d6ef065"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\ordfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L30890)

  Create a order-statistic filter (ordfilt) object by specifying the buffer size and appropriate sample index of order statistic.

  **Call shape [`ordfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L30890):**

  ```lm2
  audio.dsp\liquid_dsp\ordfilt_rrrf_create(input__n input__k)
  ```

  **C implementation:** [ordfilt.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=en#line-66)

  Source: [liquid.h:5676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5676) · [LMX adapter: audio.lm2:30882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30882) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:30882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30882)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e63ea472b822ee87).

  <a id="reading-method-capi_e63ea472b822ee87"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\ordfilt_rrrf_create_medfilt`](../../docs/core_catalog/bindings/audio.lm2#L30801)

  Create a median filter by specifying buffer semi-length.

  **Call shape [`ordfilt_rrrf_create_medfilt`](../../docs/core_catalog/bindings/audio.lm2#L30801):**

  ```lm2
  audio.dsp\liquid_dsp\ordfilt_rrrf_create_medfilt(input__m)
  ```

  **C implementation:** [ordfilt.proto.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=en#line-94)

  Source: [liquid.h:5683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5683) · [LMX adapter: audio.lm2:30795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30795) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:30795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30795)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d92ffab98b3a9b0f).

  <a id="reading-method-capi_d92ffab98b3a9b0f"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\ordfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27759)

  Destroy filter object and free all internal memory

  **Call shape [`ordfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L27759):**

  ```lm2
  audio.dsp\liquid_dsp\ordfilt_rrrf_destroy(input__q)
  ```

  **C implementation:** [ordfilt.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=en#line-124)

  Source: [liquid.h:5690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5690) · [LMX adapter: audio.lm2:27753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27753) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:27753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27753)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_99b54beec7d06f1b).

  <a id="reading-method-capi_99b54beec7d06f1b"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\ordfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17734)

  Execute on the filter's internal buffer

  **Call shape [`ordfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17734):**

  ```lm2
  audio.dsp\liquid_dsp\ordfilt_rrrf_execute(input__q input__y)
  ```

  **C implementation:** [ordfilt.proto.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=en#line-183)

  Source: [liquid.h:5713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5713) · [LMX adapter: audio.lm2:17726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17726) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:17726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17726)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3295943aae9b33bc).

  <a id="reading-method-capi_3295943aae9b33bc"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\ordfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17767)

  Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`ordfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17767):**

  ```lm2
  audio.dsp\liquid_dsp\ordfilt_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [ordfilt.proto.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=en#line-222)

  Source: [liquid.h:5727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5727) · [LMX adapter: audio.lm2:17754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17754) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:17754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17754)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2726d7cbb51a2897).

  <a id="reading-method-capi_2726d7cbb51a2897"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\ordfilt_rrrf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L17721)

  Execute filter on one sample, equivalent to push() and execute()

  **Call shape [`ordfilt_rrrf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L17721):**

  ```lm2
  audio.dsp\liquid_dsp\ordfilt_rrrf_execute_one(input__q input__x input__y)
  ```

  **C implementation:** [ordfilt.proto.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=en#line-208)

  Source: [liquid.h:5719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5719) · [LMX adapter: audio.lm2:17711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17711) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:17711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17711)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8f3b2709397e6fef).

  <a id="reading-method-capi_8f3b2709397e6fef"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\ordfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L27765)

  Print filter object information to stdout

  **Call shape [`ordfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L27765):**

  ```lm2
  audio.dsp\liquid_dsp\ordfilt_rrrf_print(input__q)
  ```

  **C implementation:** [ordfilt.proto.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=en#line-146)

  Source: [liquid.h:5696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5696) · [LMX adapter: audio.lm2:27753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27753) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:27753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27753)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c9edd97f126cf422).

  <a id="reading-method-capi_c9edd97f126cf422"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\ordfilt_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L17706)

  Push sample into filter object's internal buffer

  **Call shape [`ordfilt_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L17706):**

  ```lm2
  audio.dsp\liquid_dsp\ordfilt_rrrf_push(input__q input__x)
  ```

  **C implementation:** [ordfilt.proto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=en#line-155)

  Source: [liquid.h:5699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5699) · [LMX adapter: audio.lm2:17698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17698) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:17698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17698)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2e334bd17d4312a8).

  <a id="reading-method-capi_2e334bd17d4312a8"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\ordfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27771)

  Reset filter object's internal buffer

  **Call shape [`ordfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L27771):**

  ```lm2
  audio.dsp\liquid_dsp\ordfilt_rrrf_reset(input__q)
  ```

  **C implementation:** [ordfilt.proto.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=en#line-136)

  Source: [liquid.h:5693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5693) · [LMX adapter: audio.lm2:27753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27753) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:27753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27753)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b437fcc5cdbf9753).

  <a id="reading-method-capi_b437fcc5cdbf9753"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

- [`audio.dsp\ordfilt_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L17749)

  Write block of samples into object's internal buffer

  **Call shape [`ordfilt_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L17749):**

  ```lm2
  audio.dsp\liquid_dsp\ordfilt_rrrf_write(input__q input__x input__n)
  ```

  **C implementation:** [ordfilt.proto.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=en#line-169)

  Source: [liquid.h:5705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5705) · [LMX adapter: audio.lm2:17739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17739) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:17739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17739)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3523466aba4fbc7).

  <a id="reading-method-capi_f3523466aba4fbc7"></a>

  [Explore: How frequency and scale reveal the structure of a signal](../read.html?doc=html/reading/fourier.en.md&lang=en)

<a id="family-dsp-resamp2"></a>
### Factor-of-two rate changes

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y0`, `_y1` | Two input samples `_x` and the bank’s low-pass `_y0` and high-pass `_y1` outputs. |

- [`audio.dsp\resamp2_cccf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L22155)

  Execute resampler as half-band filter for a single input sample \(x\) where \(y_0\) is the output of the effective low-pass filter, and \(y_1\) is the output of the effective high-pass filter.

  **Call shape [`resamp2_cccf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L22155):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_cccf_filter_execute(input__q input__x input__y0 input__y1)
  ```

  <a id="worked-capi_5fa3003f71bfeae4"></a>
  **LMX example · `resamp2_cccf_filter_execute`**

  Compare the result of `resamp2_cccf_filter_execute` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := audio.dsp\liquid_dsp\resamp2_cccf_filter_execute(_q _x _y0 _y1)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [resamp2.proto.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-250)

  Source: [liquid.h:4815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4815) · [LMX adapter: audio.lm2:22143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22143) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:22143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22143)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5fa3003f71bfeae4).

  <a id="reading-method-capi_5fa3003f71bfeae4"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_crcf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L22262)

  Execute resampler as half-band filter for a single input sample \(x\) where \(y_0\) is the output of the effective low-pass filter, and \(y_1\) is the output of the effective high-pass filter.

  **Call shape [`resamp2_crcf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L22262):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_crcf_filter_execute(input__q input__x input__y0 input__y1)
  ```

  **C implementation:** [resamp2.proto.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-250)

  Source: [liquid.h:4815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4815) · [LMX adapter: audio.lm2:22250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22250) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:22250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22250)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_57460425a7c8ca2b).

  <a id="reading-method-capi_57460425a7c8ca2b"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

- [`audio.dsp\resamp2_rrrf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L22369)

  Execute resampler as half-band filter for a single input sample \(x\) where \(y_0\) is the output of the effective low-pass filter, and \(y_1\) is the output of the effective high-pass filter.

  **Call shape [`resamp2_rrrf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L22369):**

  ```lm2
  audio.dsp\liquid_dsp\resamp2_rrrf_filter_execute(input__q input__x input__y0 input__y1)
  ```

  **C implementation:** [resamp2.proto.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-250)

  Source: [liquid.h:4815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4815) · [LMX adapter: audio.lm2:22357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22357) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:22357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22357)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4e7e437a0ab37ed2).

  <a id="reading-method-capi_4e7e437a0ab37ed2"></a>

  [Explore: How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
