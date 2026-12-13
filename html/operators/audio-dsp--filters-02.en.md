# Filters — 2

Filters — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

An IIR filter uses feedback and retains internal state. SOS variants represent it as a cascade of second-order sections; order-statistic filters select a result from a sample window. Prepare an object once for successive processing of a stream.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4873) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio\dsp\iirdecim_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10056)

  Copy object including all internal objects and state

  **Call shape [`iirdecim_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10056):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_cccf_copy(input__q)
  ```

  <a id="worked-capi_f951827394502537"></a>
  **LMX example · `iirdecim_cccf_copy`**

  Collect the inputs of `iirdecim_cccf_copy` in one method description.

  ```lm2
  ReadIirdecimCccfCopy:
      audio\dsp\liquid_dsp\iirdecim_cccf: _q
      return: audio\dsp\liquid_dsp\iirdecim_cccf
      run:
          return: audio\dsp\liquid_dsp\iirdecim_cccf_copy(_q)
  ```

  Calling `run` yields a `iirdecim_cccf` value that another method of the same input type can receive.

  **C implementation:** [iirdecim.proto.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-113)

  Source: [liquid.h:4704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4704) · [LMX adapter: audio.lm2:10050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10050) · [liquid.h:4750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4750) · [LMX adapter: audio.lm2:10050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10050)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f951827394502537).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4750 (liquid_dsp: iirdecim_cccf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4750) · [LMX adapter: audio.lm2:10050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10050)

- [`audio\dsp\iirdecim_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L26975)

  Create infinite impulse response decimator from external coefficients. Note that the number of feed-forward and feed-back coefficients do not need to be equal, but they do need to be non-zero. Furthermore, the first feed-back coefficient \(a_0\) cannot be equal to zero, otherwise the filter will be invalid as this value is factored out from all coefficients. For stability reasons the number of coefficients should reasonably not exceed about 8 for single-precision floating-point.

  **Call shape [`iirdecim_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L26975):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_cccf_create(input__M input__b input__nb input__a input__na)
  ```

  **C implementation:** [iirdecim.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-47)

  Source: [liquid.h:4657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4657) · [LMX adapter: audio.lm2:26958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26958) · [liquid.h:4750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4750) · [LMX adapter: audio.lm2:26958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26958)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0d0772737af82254).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4750 (liquid_dsp: iirdecim_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4750) · [LMX adapter: audio.lm2:26958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26958)

- [`audio\dsp\iirdecim_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L32514)

  Create decimator object with default Butterworth prototype

  **Call shape [`iirdecim_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L32514):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_cccf_create_default(input__M input__order)
  ```

  **C implementation:** [iirdecim.proto.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-71)

  Source: [liquid.h:4677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4677) · [LMX adapter: audio.lm2:32507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32507) · [liquid.h:4750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4750) · [LMX adapter: audio.lm2:32507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32507)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ec41918f1e88f498).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4750 (liquid_dsp: iirdecim_cccf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4750) · [LMX adapter: audio.lm2:32507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32507)

- [`audio\dsp\iirdecim_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L26395)

  Create IIR decimator from prototype

  **Call shape [`iirdecim_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L26395):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_cccf_create_prototype(input__M input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  **C implementation:** [iirdecim.proto.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-87)

  Source: [liquid.h:4683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4683) · [LMX adapter: audio.lm2:26376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26376) · [liquid.h:4750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4750) · [LMX adapter: audio.lm2:26376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26376)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ead4581a7806ead8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4750 (liquid_dsp: iirdecim_cccf_create_prototype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4750) · [LMX adapter: audio.lm2:26376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26376)

- [`audio\dsp\iirdecim_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10066)

  Destroy decimator object and free internal memory

  **Call shape [`iirdecim_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10066):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_cccf_destroy(input__q)
  ```

  **C implementation:** [iirdecim.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-129)

  Source: [liquid.h:4707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4707) · [LMX adapter: audio.lm2:10060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10060) · [liquid.h:4750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4750) · [LMX adapter: audio.lm2:10060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10060)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_184e465fd2afb17e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4750 (liquid_dsp: iirdecim_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4750) · [LMX adapter: audio.lm2:10060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10060)

- [`audio\dsp\iirdecim_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L16306)

  Execute decimator on _M input samples

  **Call shape [`iirdecim_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L16306):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_cccf_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirdecim.proto.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-154)

  Source: [liquid.h:4716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4716) · [LMX adapter: audio.lm2:16297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16297) · [liquid.h:4750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4750) · [LMX adapter: audio.lm2:16297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16297)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f4b8b1a51f239353).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4750 (liquid_dsp: iirdecim_cccf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4750) · [LMX adapter: audio.lm2:16297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16297)

- [`audio\dsp\iirdecim_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L16323)

  Execute decimator on block of _n*_M input samples

  **Call shape [`iirdecim_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L16323):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_cccf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [iirdecim.proto.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-176)

  Source: [liquid.h:4724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4724) · [LMX adapter: audio.lm2:16311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16311) · [liquid.h:4750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4750) · [LMX adapter: audio.lm2:16311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16311)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_50a3c8ab8e5e21d3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4750 (liquid_dsp: iirdecim_cccf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4750) · [LMX adapter: audio.lm2:16311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16311)

- [`audio\dsp\iirdecim_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L16292)

  Compute and return group delay of object

  **Call shape [`iirdecim_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L16292):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_cccf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [iirdecim.proto.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-192)

  Source: [liquid.h:4734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4734) · [LMX adapter: audio.lm2:16284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16284) · [liquid.h:4750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4750) · [LMX adapter: audio.lm2:16284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16284)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_75589827200d679b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4750 (liquid_dsp: iirdecim_cccf_groupdelay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4750) · [LMX adapter: audio.lm2:16284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16284)

- [`audio\dsp\iirdecim_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L10072)

  Print decimator object internals

  **Call shape [`iirdecim_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L10072):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_cccf_print(input__q)
  ```

  **C implementation:** [iirdecim.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-137)

  Source: [liquid.h:4710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4710) · [LMX adapter: audio.lm2:10060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10060) · [liquid.h:4750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4750) · [LMX adapter: audio.lm2:10060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10060)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_35416d1127c0cc83).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4750 (liquid_dsp: iirdecim_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4750) · [LMX adapter: audio.lm2:10060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10060)

- [`audio\dsp\iirdecim_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10078)

  Reset decimator object

  **Call shape [`iirdecim_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10078):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_cccf_reset(input__q)
  ```

  **C implementation:** [iirdecim.proto.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-144)

  Source: [liquid.h:4713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4713) · [LMX adapter: audio.lm2:10060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10060) · [liquid.h:4750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4750) · [LMX adapter: audio.lm2:10060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10060)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_99141d900c87ef16).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4750 (liquid_dsp: iirdecim_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4750) · [LMX adapter: audio.lm2:10060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10060)

- [`audio\dsp\iirdecim_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10101)

  Copy object including all internal objects and state

  **Call shape [`iirdecim_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10101):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_crcf_copy(input__q)
  ```

  **C implementation:** [iirdecim.proto.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-113)

  Source: [liquid.h:4704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4704) · [LMX adapter: audio.lm2:10095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10095) · [liquid.h:4745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4745) · [LMX adapter: audio.lm2:10095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10095)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aec6f13b9db4b728).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4745 (liquid_dsp: iirdecim_crcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4745) · [LMX adapter: audio.lm2:10095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10095)

- [`audio\dsp\iirdecim_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26725)

  Create infinite impulse response decimator from external coefficients. Note that the number of feed-forward and feed-back coefficients do not need to be equal, but they do need to be non-zero. Furthermore, the first feed-back coefficient \(a_0\) cannot be equal to zero, otherwise the filter will be invalid as this value is factored out from all coefficients. For stability reasons the number of coefficients should reasonably not exceed about 8 for single-precision floating-point.

  **Call shape [`iirdecim_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26725):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_crcf_create(input__M input__b input__nb input__a input__na)
  ```

  **C implementation:** [iirdecim.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-47)

  Source: [liquid.h:4657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4657) · [LMX adapter: audio.lm2:26708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26708) · [liquid.h:4745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4745) · [LMX adapter: audio.lm2:26708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26708)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_94d93cf139439260).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4745 (liquid_dsp: iirdecim_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4745) · [LMX adapter: audio.lm2:26708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26708)

- [`audio\dsp\iirdecim_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L32525)

  Create decimator object with default Butterworth prototype

  **Call shape [`iirdecim_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L32525):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_crcf_create_default(input__M input__order)
  ```

  **C implementation:** [iirdecim.proto.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-71)

  Source: [liquid.h:4677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4677) · [LMX adapter: audio.lm2:32518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32518) · [liquid.h:4745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4745) · [LMX adapter: audio.lm2:32518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32518)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2301fa36b7b77765).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4745 (liquid_dsp: iirdecim_crcf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4745) · [LMX adapter: audio.lm2:32518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32518)

- [`audio\dsp\iirdecim_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L26418)

  Create IIR decimator from prototype

  **Call shape [`iirdecim_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L26418):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_crcf_create_prototype(input__M input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  **C implementation:** [iirdecim.proto.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-87)

  Source: [liquid.h:4683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4683) · [LMX adapter: audio.lm2:26399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26399) · [liquid.h:4745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4745) · [LMX adapter: audio.lm2:26399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26399)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0c9fcfc89d8415d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4745 (liquid_dsp: iirdecim_crcf_create_prototype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4745) · [LMX adapter: audio.lm2:26399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26399)

- [`audio\dsp\iirdecim_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10111)

  Destroy decimator object and free internal memory

  **Call shape [`iirdecim_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10111):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_crcf_destroy(input__q)
  ```

  **C implementation:** [iirdecim.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-129)

  Source: [liquid.h:4707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4707) · [LMX adapter: audio.lm2:10105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10105) · [liquid.h:4745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4745) · [LMX adapter: audio.lm2:10105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10105)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2dd7368f7fbcf799).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4745 (liquid_dsp: iirdecim_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4745) · [LMX adapter: audio.lm2:10105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10105)

- [`audio\dsp\iirdecim_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L16350)

  Execute decimator on _M input samples

  **Call shape [`iirdecim_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L16350):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_crcf_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirdecim.proto.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-154)

  Source: [liquid.h:4716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4716) · [LMX adapter: audio.lm2:16341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16341) · [liquid.h:4745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4745) · [LMX adapter: audio.lm2:16341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16341)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2da1f1a086111c60).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4745 (liquid_dsp: iirdecim_crcf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4745) · [LMX adapter: audio.lm2:16341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16341)

- [`audio\dsp\iirdecim_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L16367)

  Execute decimator on block of _n*_M input samples

  **Call shape [`iirdecim_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L16367):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [iirdecim.proto.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-176)

  Source: [liquid.h:4724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4724) · [LMX adapter: audio.lm2:16355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16355) · [liquid.h:4745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4745) · [LMX adapter: audio.lm2:16355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16355)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8d5dc8833e3c50c3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4745 (liquid_dsp: iirdecim_crcf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4745) · [LMX adapter: audio.lm2:16355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16355)

- [`audio\dsp\iirdecim_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L16336)

  Compute and return group delay of object

  **Call shape [`iirdecim_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L16336):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_crcf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [iirdecim.proto.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-192)

  Source: [liquid.h:4734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4734) · [LMX adapter: audio.lm2:16328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16328) · [liquid.h:4745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4745) · [LMX adapter: audio.lm2:16328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16328)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4cb0d2ae4522a265).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4745 (liquid_dsp: iirdecim_crcf_groupdelay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4745) · [LMX adapter: audio.lm2:16328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16328)

- [`audio\dsp\iirdecim_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L10117)

  Print decimator object internals

  **Call shape [`iirdecim_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L10117):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_crcf_print(input__q)
  ```

  **C implementation:** [iirdecim.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-137)

  Source: [liquid.h:4710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4710) · [LMX adapter: audio.lm2:10105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10105) · [liquid.h:4745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4745) · [LMX adapter: audio.lm2:10105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10105)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6730cd7820fc7297).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4745 (liquid_dsp: iirdecim_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4745) · [LMX adapter: audio.lm2:10105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10105)

- [`audio\dsp\iirdecim_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10123)

  Reset decimator object

  **Call shape [`iirdecim_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10123):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_crcf_reset(input__q)
  ```

  **C implementation:** [iirdecim.proto.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-144)

  Source: [liquid.h:4713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4713) · [LMX adapter: audio.lm2:10105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10105) · [liquid.h:4745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4745) · [LMX adapter: audio.lm2:10105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10105)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_491ff575ab335059).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4745 (liquid_dsp: iirdecim_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4745) · [LMX adapter: audio.lm2:10105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10105)

- [`audio\dsp\iirdecim_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10146)

  Copy object including all internal objects and state

  **Call shape [`iirdecim_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10146):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_rrrf_copy(input__q)
  ```

  **C implementation:** [iirdecim.proto.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-113)

  Source: [liquid.h:4704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4704) · [LMX adapter: audio.lm2:10140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10140) · [liquid.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4740) · [LMX adapter: audio.lm2:10140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10140)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_65c0b428e5056b2e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4740 (liquid_dsp: iirdecim_rrrf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4740) · [LMX adapter: audio.lm2:10140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10140)

- [`audio\dsp\iirdecim_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26746)

  Create infinite impulse response decimator from external coefficients. Note that the number of feed-forward and feed-back coefficients do not need to be equal, but they do need to be non-zero. Furthermore, the first feed-back coefficient \(a_0\) cannot be equal to zero, otherwise the filter will be invalid as this value is factored out from all coefficients. For stability reasons the number of coefficients should reasonably not exceed about 8 for single-precision floating-point.

  **Call shape [`iirdecim_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26746):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_rrrf_create(input__M input__b input__nb input__a input__na)
  ```

  **C implementation:** [iirdecim.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-47)

  Source: [liquid.h:4657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4657) · [LMX adapter: audio.lm2:26729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26729) · [liquid.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4740) · [LMX adapter: audio.lm2:26729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26729)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_39a1032aae981347).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4740 (liquid_dsp: iirdecim_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4740) · [LMX adapter: audio.lm2:26729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26729)

- [`audio\dsp\iirdecim_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L32536)

  Create decimator object with default Butterworth prototype

  **Call shape [`iirdecim_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L32536):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_rrrf_create_default(input__M input__order)
  ```

  **C implementation:** [iirdecim.proto.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-71)

  Source: [liquid.h:4677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4677) · [LMX adapter: audio.lm2:32529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32529) · [liquid.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4740) · [LMX adapter: audio.lm2:32529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32529)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d384a5881b24bd97).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4740 (liquid_dsp: iirdecim_rrrf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4740) · [LMX adapter: audio.lm2:32529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32529)

- [`audio\dsp\iirdecim_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L26441)

  Create IIR decimator from prototype

  **Call shape [`iirdecim_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L26441):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_rrrf_create_prototype(input__M input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  **C implementation:** [iirdecim.proto.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-87)

  Source: [liquid.h:4683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4683) · [LMX adapter: audio.lm2:26422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26422) · [liquid.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4740) · [LMX adapter: audio.lm2:26422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26422)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a4b9e6947a2ca7f4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4740 (liquid_dsp: iirdecim_rrrf_create_prototype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4740) · [LMX adapter: audio.lm2:26422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26422)

- [`audio\dsp\iirdecim_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10156)

  Destroy decimator object and free internal memory

  **Call shape [`iirdecim_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10156):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_rrrf_destroy(input__q)
  ```

  **C implementation:** [iirdecim.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-129)

  Source: [liquid.h:4707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4707) · [LMX adapter: audio.lm2:10150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10150) · [liquid.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4740) · [LMX adapter: audio.lm2:10150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10150)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a6ec964eb0fe8c82).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4740 (liquid_dsp: iirdecim_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4740) · [LMX adapter: audio.lm2:10150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10150)

- [`audio\dsp\iirdecim_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L16394)

  Execute decimator on _M input samples

  **Call shape [`iirdecim_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L16394):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_rrrf_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirdecim.proto.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-154)

  Source: [liquid.h:4716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4716) · [LMX adapter: audio.lm2:16385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16385) · [liquid.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4740) · [LMX adapter: audio.lm2:16385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16385)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c1aaced5cf8586ce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4740 (liquid_dsp: iirdecim_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4740) · [LMX adapter: audio.lm2:16385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16385)

- [`audio\dsp\iirdecim_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L16411)

  Execute decimator on block of _n*_M input samples

  **Call shape [`iirdecim_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L16411):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [iirdecim.proto.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-176)

  Source: [liquid.h:4724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4724) · [LMX adapter: audio.lm2:16399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16399) · [liquid.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4740) · [LMX adapter: audio.lm2:16399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16399)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9385b807a84d862c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4740 (liquid_dsp: iirdecim_rrrf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4740) · [LMX adapter: audio.lm2:16399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16399)

- [`audio\dsp\iirdecim_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L16380)

  Compute and return group delay of object

  **Call shape [`iirdecim_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L16380):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_rrrf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [iirdecim.proto.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-192)

  Source: [liquid.h:4734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4734) · [LMX adapter: audio.lm2:16372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16372) · [liquid.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4740) · [LMX adapter: audio.lm2:16372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16372)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_92e04c2b85da27f9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4740 (liquid_dsp: iirdecim_rrrf_groupdelay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4740) · [LMX adapter: audio.lm2:16372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16372)

- [`audio\dsp\iirdecim_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L10162)

  Print decimator object internals

  **Call shape [`iirdecim_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L10162):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_rrrf_print(input__q)
  ```

  **C implementation:** [iirdecim.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-137)

  Source: [liquid.h:4710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4710) · [LMX adapter: audio.lm2:10150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10150) · [liquid.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4740) · [LMX adapter: audio.lm2:10150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10150)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b13eb93c5a3ce2ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4740 (liquid_dsp: iirdecim_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4740) · [LMX adapter: audio.lm2:10150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10150)

- [`audio\dsp\iirdecim_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10168)

  Reset decimator object

  **Call shape [`iirdecim_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10168):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_rrrf_reset(input__q)
  ```

  **C implementation:** [iirdecim.proto.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdecim.proto.c&lang=en#line-144)

  Source: [liquid.h:4713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4713) · [LMX adapter: audio.lm2:10150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10150) · [liquid.h:4740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4740) · [LMX adapter: audio.lm2:10150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10150)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ad6553d58e3b6ec1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4740 (liquid_dsp: iirdecim_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4740) · [LMX adapter: audio.lm2:10150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10150)

<a id="family-dsp-design"></a>
### Filter coefficients and prototypes

| Arguments | Meaning and use |
| --- | --- |
| `_h`, `_k`, `_m`, `_beta`, `_dt` | Pulse-filter coefficients; `_k` is samples per symbol, `_m` delay in symbols, `_beta` roll-off and `_dt` fractional offset. |
| `_b`, `_a`, `_n` | Numerator/denominator coefficients and filter order. |
| `_zd`, `_pd`, `_kd`, `_zdt`, `_pdt` | Digital zeros, poles and gain before/after prototype transformation. |
| `_fc`, `_f0`, `_as`, `_ap` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |
| `_w`, `_zeta`, `_K` | Frequency, damping ratio and gain for PLL-loop design. |

- [`audio\dsp\iirdes_dzpk2sosf`](../../docs/core_catalog/bindings/audio.lm2#L22297)

  convert discrete z/p/k form to second-order sections where r = _n%2, L = (_n-r)/2

  **Call shape [`iirdes_dzpk2sosf`](../../docs/core_catalog/bindings/audio.lm2#L22297):**

  ```lm2
  audio\dsp\liquid_dsp\iirdes_dzpk2sosf(input__zd input__pd input__n input__kd input__b input__a)
  ```

  **C implementation:** [iirdes.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=en#line-415)

  Source: [liquid.h:3122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3122) · [LMX adapter: audio.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22283) · [liquid.h:3130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3130) · [LMX adapter: audio.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22283)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c91a32cf67c3a4ba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3130 (liquid_dsp: iirdes_dzpk2sosf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3130) · [LMX adapter: audio.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22283)

- [`audio\dsp\iirdes_dzpk2tff`](../../docs/core_catalog/bindings/audio.lm2#L22308)

  convert discrete z/p/k form to transfer function

  **Call shape [`iirdes_dzpk2tff`](../../docs/core_catalog/bindings/audio.lm2#L22308):**

  ```lm2
  audio\dsp\liquid_dsp\iirdes_dzpk2tff(input__zd input__pd input__n input__kd input__b input__a)
  ```

  **C implementation:** [iirdes.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=en#line-376)

  Source: [liquid.h:3108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3108) · [LMX adapter: audio.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22283) · [liquid.h:3115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3115) · [LMX adapter: audio.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22283)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6e19cdb17c0ca886).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3115 (liquid_dsp: iirdes_dzpk2tff)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3115) · [LMX adapter: audio.lm2:22283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22283)

- [`audio\dsp\iirdes_dzpk_lp2bp`](../../docs/core_catalog/bindings/audio.lm2#L22278)

  digital z/p/k low-pass to band-pass

  **Call shape [`iirdes_dzpk_lp2bp`](../../docs/core_catalog/bindings/audio.lm2#L22278):**

  ```lm2
  audio\dsp\liquid_dsp\iirdes_dzpk_lp2bp(input__zd input__pd input__n input__f0 input__zdt input__pdt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  digital z/p/k low-pass to band-pass transformation

  </details>

  **C implementation:** [iirdes.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=en#line-546)

  Source: [iirdes.c:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=en#line-539) · [liquid.h:3094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3094) · [LMX adapter: audio.lm2:22264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22264)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9ec41cdfc1ae417d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3101 (liquid_dsp: iirdes_dzpk_lp2bp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3101) · [LMX adapter: audio.lm2:22264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22264)

- [`audio\dsp\iirdes_dzpk_lp2hp`](../../docs/core_catalog/bindings/audio.lm2#L22341)

  digital z/p/k low-pass to high-pass

  **Call shape [`iirdes_dzpk_lp2hp`](../../docs/core_catalog/bindings/audio.lm2#L22341):**

  ```lm2
  audio\dsp\liquid_dsp\iirdes_dzpk_lp2hp(input__zd input__pd input__n input__zdt input__pdt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  digital z/p/k low-pass to high-pass transformation

  </details>

  **C implementation:** [iirdes.c:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=en#line-524)

  Source: [iirdes.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=en#line-518) · [liquid.h:3082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3082) · [LMX adapter: audio.lm2:22329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22329)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e0507fc001c40d8b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3088 (liquid_dsp: iirdes_dzpk_lp2hp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3088) · [LMX adapter: audio.lm2:22329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22329)

- [`audio\dsp\iirdes_freqprewarp`](../../docs/core_catalog/bindings/audio.lm2#L17864)

  compute frequency pre-warping factor

  **Call shape [`iirdes_freqprewarp`](../../docs/core_catalog/bindings/audio.lm2#L17864):**

  ```lm2
  audio\dsp\liquid_dsp\iirdes_freqprewarp(input__btype input__fc input__f0)
  ```

  <a id="worked-capi_8ebe600ae186a43e"></a>
  **LMX example · `iirdes_freqprewarp`**

  Measure how far the result of `iirdes_freqprewarp` lies from `reference`.

  ```lm2
  float:
      observed := audio\dsp\liquid_dsp\iirdes_freqprewarp(_btype _fc _f0)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  <details>
  <summary>Details from the library documentation</summary>

  new IIR design

  Compute frequency pre-warping factor.  See [Constantinides:1967]

  </details>

  **C implementation:** [iirdes.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=en#line-191)

  Source: [iirdes.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=en#line-183) · [liquid.h:3030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3030) · [LMX adapter: audio.lm2:17855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17855)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8ebe600ae186a43e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3031 (liquid_dsp: iirdes_freqprewarp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3031) · [LMX adapter: audio.lm2:17855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17855)

- [`audio\dsp\iirdes_isstable`](../../docs/core_catalog/bindings/audio.lm2#L20551)

  checks stability of iir filter

  **Call shape [`iirdes_isstable`](../../docs/core_catalog/bindings/audio.lm2#L20551):**

  ```lm2
  audio\dsp\liquid_dsp\iirdes_isstable(input__b input__a input__n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  checks stability of iir filter

  </details>

  **C implementation:** [iirdes.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=en#line-769)

  Source: [iirdes.c:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=en#line-765) · [liquid.h:3171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3171) · [LMX adapter: audio.lm2:20542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20542)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bff475880c477dad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3175 (liquid_dsp: iirdes_isstable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3175) · [LMX adapter: audio.lm2:20542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20542)

- [`audio\dsp\iirdes_pll_active_PI`](../../docs/core_catalog/bindings/audio.lm2#L15509)

  design 2nd-order IIR filter (active PI) 1 + t2 * s F(s) = ------------ t1 * s

  **Call shape [`iirdes_pll_active_PI`](../../docs/core_catalog/bindings/audio.lm2#L15509):**

  ```lm2
  audio\dsp\liquid_dsp\iirdes_pll_active_PI(input__w input__zeta input__K input__b input__a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  design 2nd-order IIR filter (active PI)
  1 + t2 * s
  F(s) = ------------
  t1 * s

  </details>

  **C implementation:** [iirdes.pll.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.pll.c&lang=en#line-87)

  Source: [iirdes.pll.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.pll.c&lang=en#line-77) · [liquid.h:3155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3155) · [LMX adapter: audio.lm2:15499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15499)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aaa7fd3b0520dc24).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3165 (liquid_dsp: iirdes_pll_active_PI)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3165) · [LMX adapter: audio.lm2:15499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15499)

- [`audio\dsp\iirdes_pll_active_lag`](../../docs/core_catalog/bindings/audio.lm2#L15519)

  additional IIR filter design templates

  **Call shape [`iirdes_pll_active_lag`](../../docs/core_catalog/bindings/audio.lm2#L15519):**

  ```lm2
  audio\dsp\liquid_dsp\iirdes_pll_active_lag(input__w input__zeta input__K input__b input__a)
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

  Source: [iirdes.pll.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.pll.c&lang=en#line-36) · [liquid.h:3137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3137) · [LMX adapter: audio.lm2:15499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15499)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ba1079866259537c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3149 (liquid_dsp: iirdes_pll_active_lag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3149) · [LMX adapter: audio.lm2:15499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-15499)

- [`audio\dsp\liquid_firdes_arkaiser`](../../docs/core_catalog/bindings/audio.lm2#L27345)

  Design (approximate) root-Nyquist Kaiser filter

  **Call shape [`liquid_firdes_arkaiser`](../../docs/core_catalog/bindings/audio.lm2#L27345):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_arkaiser(input__k input__m input__beta input__dt input__h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Design frequency-shifted root-Nyquist filter based on
  the Kaiser-windowed sinc using approximation for rho.

  </details>

  **C implementation:** [rkaiser.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frkaiser.c&lang=en#line-76)

  Source: [rkaiser.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frkaiser.c&lang=en#line-68) · [liquid.h:2836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2836) · [LMX adapter: audio.lm2:27333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0015becbddabcf01).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2837 (liquid_dsp: liquid_firdes_arkaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2837) · [LMX adapter: audio.lm2:27333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27333)

- [`audio\dsp\liquid_firdes_doppler`](../../docs/core_catalog/bindings/audio.lm2#L26088)

  Design FIR doppler filter

  **Call shape [`liquid_firdes_doppler`](../../docs/core_catalog/bindings/audio.lm2#L26088):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_doppler(input__n input__fd input__K input__theta input__h)
  ```

  **C implementation:** [firdes.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-460)

  Source: [firdes.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-454) · [liquid.h:2805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2805) · [LMX adapter: audio.lm2:26076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26076)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_430fd4734ea9b9a7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2811 (liquid_dsp: liquid_firdes_doppler)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2811) · [LMX adapter: audio.lm2:26076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26076)

- [`audio\dsp\liquid_firdes_farcsech`](../../docs/core_catalog/bindings/audio.lm2#L27355)

  Design flipped arc-hyperbolic secant Nyquist/root-Nyquist filters

  **Call shape [`liquid_firdes_farcsech`](../../docs/core_catalog/bindings/audio.lm2#L27355):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_farcsech(input__k input__m input__beta input__dt input__h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Design farcsech Nyquist filter

  </details>

  **C implementation:** [fnyquist.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=en#line-260)

  Source: [fnyquist.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=en#line-254) · [liquid.h:2854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2854) · [LMX adapter: audio.lm2:27333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bb80220de0b7c500).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2855 (liquid_dsp: liquid_firdes_farcsech)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2855) · [LMX adapter: audio.lm2:27333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27333)

- [`audio\dsp\liquid_firdes_fexp`](../../docs/core_catalog/bindings/audio.lm2#L27365)

  Design flipped exponential Nyquist/root-Nyquist filters

  **Call shape [`liquid_firdes_fexp`](../../docs/core_catalog/bindings/audio.lm2#L27365):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_fexp(input__k input__m input__beta input__dt input__h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Design fexp Nyquist filter

  </details>

  **C implementation:** [fnyquist.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=en#line-106)

  Source: [fnyquist.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=en#line-100) · [liquid.h:2846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2846) · [LMX adapter: audio.lm2:27333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f62e6bf6ab77ef09).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2847 (liquid_dsp: liquid_firdes_fexp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2847) · [LMX adapter: audio.lm2:27333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27333)

- [`audio\dsp\liquid_firdes_fsech`](../../docs/core_catalog/bindings/audio.lm2#L27375)

  Design flipped hyperbolic secant Nyquist/root-Nyquist filters

  **Call shape [`liquid_firdes_fsech`](../../docs/core_catalog/bindings/audio.lm2#L27375):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_fsech(input__k input__m input__beta input__dt input__h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Design fsech Nyquist filter

  </details>

  **C implementation:** [fnyquist.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=en#line-183)

  Source: [fnyquist.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=en#line-177) · [liquid.h:2850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2850) · [LMX adapter: audio.lm2:27333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c4c0bc94f155402e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2851 (liquid_dsp: liquid_firdes_fsech)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2851) · [LMX adapter: audio.lm2:27333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27333)

- [`audio\dsp\liquid_firdes_gmskrx`](../../docs/core_catalog/bindings/audio.lm2#L27385)

  Design GMSK receive filter

  **Call shape [`liquid_firdes_gmskrx`](../../docs/core_catalog/bindings/audio.lm2#L27385):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_gmskrx(input__k input__m input__beta input__dt input__h)
  ```

  **C implementation:** [gmsk.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fgmsk.c&lang=en#line-86)

  Source: [gmsk.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fgmsk.c&lang=en#line-80) · [liquid.h:2844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2844) · [LMX adapter: audio.lm2:27333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9a62f9d1f507ba65).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2844 (liquid_dsp: liquid_firdes_gmskrx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2844) · [LMX adapter: audio.lm2:27333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27333)

- [`audio\dsp\liquid_firdes_gmsktx`](../../docs/core_catalog/bindings/audio.lm2#L27395)

  Design GMSK transmit and receive filters

  **Call shape [`liquid_firdes_gmsktx`](../../docs/core_catalog/bindings/audio.lm2#L27395):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_gmsktx(input__k input__m input__beta input__dt input__h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Design GMSK transmit filter

  </details>

  **C implementation:** [gmsk.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fgmsk.c&lang=en#line-40)

  Source: [gmsk.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fgmsk.c&lang=en#line-34) · [liquid.h:2842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2842) · [LMX adapter: audio.lm2:27333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_29a82d61c31d8c32).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2843 (liquid_dsp: liquid_firdes_gmsktx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2843) · [LMX adapter: audio.lm2:27333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27333)

- [`audio\dsp\liquid_firdes_hM3`](../../docs/core_catalog/bindings/audio.lm2#L27405)

  Design root-Nyquist harris-Moerder filter

  **Call shape [`liquid_firdes_hM3`](../../docs/core_catalog/bindings/audio.lm2#L27405):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_hM3(input__k input__m input__beta input__dt input__h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Design root-Nyquist harris-Moerder filter using Parks-McClellan
  algorithm

  </details>

  **C implementation:** [hM3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2FhM3.c&lang=en#line-49)

  Source: [hM3.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2FhM3.c&lang=en#line-41) · [liquid.h:2839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2839) · [LMX adapter: audio.lm2:27333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e1d29d2c16f16363).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2840 (liquid_dsp: liquid_firdes_hM3)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2840) · [LMX adapter: audio.lm2:27333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27333)

- [`audio\dsp\liquid_firdes_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26072)

  Design FIR using Kaiser window

  **Call shape [`liquid_firdes_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L26072):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_kaiser(input__n input__fc input__as input__mu input__h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Design FIR using kaiser window

  </details>

  **C implementation:** [firdes.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-309)

  Source: [firdes.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-303) · [liquid.h:2783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2783) · [LMX adapter: audio.lm2:26050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26050)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7718a7c4d3756d1a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2789 (liquid_dsp: liquid_firdes_kaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2789) · [LMX adapter: audio.lm2:26050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26050)

- [`audio\dsp\liquid_firdes_notch`](../../docs/core_catalog/bindings/audio.lm2#L26104)

  Design finite impulse response notch filter

  **Call shape [`liquid_firdes_notch`](../../docs/core_catalog/bindings/audio.lm2#L26104):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_notch(input__m input__f0 input__as input__h)
  ```

  **C implementation:** [firdes.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-353)

  Source: [firdes.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-348) · [liquid.h:2795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2795) · [LMX adapter: audio.lm2:26093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26093)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d6ff549c2fadf57f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2800 (liquid_dsp: liquid_firdes_notch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2800) · [LMX adapter: audio.lm2:26093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26093)

- [`audio\dsp\liquid_firdes_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17823)

  Design (root-)Nyquist filter from prototype

  **Call shape [`liquid_firdes_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17823):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_prototype(input__type input__k input__m input__beta input__dt input__h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Design (root-)Nyquist filter from prototype

  </details>

  **C implementation:** [firdes.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-403)

  Source: [firdes.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-396) · [liquid.h:2607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2607) · [LMX adapter: audio.lm2:17809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17809)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1f4d171844c3cdcf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2614 (liquid_dsp: liquid_firdes_prototype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2614) · [LMX adapter: audio.lm2:17809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17809)

- [`audio\dsp\liquid_firdes_rcos`](../../docs/core_catalog/bindings/audio.lm2#L27415)

  Design Nyquist raised-cosine filter

  **Call shape [`liquid_firdes_rcos`](../../docs/core_catalog/bindings/audio.lm2#L27415):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_rcos(input__k input__m input__beta input__dt input__h)
  ```

  **C implementation:** [rcos.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frcos.c&lang=en#line-39)

  Source: [rcos.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frcos.c&lang=en#line-33) · [liquid.h:2818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2818) · [LMX adapter: audio.lm2:27333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fecc6f1a6d309eb2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2824 (liquid_dsp: liquid_firdes_rcos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2824) · [LMX adapter: audio.lm2:27333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27333)

- [`audio\dsp\liquid_firdes_rfarcsech`](../../docs/core_catalog/bindings/audio.lm2#L27425)

  Design farcsech square-root Nyquist filter

  **Call shape [`liquid_firdes_rfarcsech`](../../docs/core_catalog/bindings/audio.lm2#L27425):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_rfarcsech(input__k input__m input__beta input__dt input__h)
  ```

  **C implementation:** [fnyquist.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=en#line-276)

  Source: [fnyquist.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=en#line-270) · [liquid.h:2856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2856) · [LMX adapter: audio.lm2:27333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_54dc891aa32d13f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2856 (liquid_dsp: liquid_firdes_rfarcsech)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2856) · [LMX adapter: audio.lm2:27333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27333)

- [`audio\dsp\liquid_firdes_rfexp`](../../docs/core_catalog/bindings/audio.lm2#L27435)

  Design fexp square-root Nyquist filter

  **Call shape [`liquid_firdes_rfexp`](../../docs/core_catalog/bindings/audio.lm2#L27435):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_rfexp(input__k input__m input__beta input__dt input__h)
  ```

  **C implementation:** [fnyquist.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=en#line-122)

  Source: [fnyquist.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=en#line-116) · [liquid.h:2848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2848) · [LMX adapter: audio.lm2:27333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8e3cfe2538de6f0c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2848 (liquid_dsp: liquid_firdes_rfexp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2848) · [LMX adapter: audio.lm2:27333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27333)

- [`audio\dsp\liquid_firdes_rfsech`](../../docs/core_catalog/bindings/audio.lm2#L27445)

  Design fsech square-root Nyquist filter

  **Call shape [`liquid_firdes_rfsech`](../../docs/core_catalog/bindings/audio.lm2#L27445):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_rfsech(input__k input__m input__beta input__dt input__h)
  ```

  **C implementation:** [fnyquist.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=en#line-199)

  Source: [fnyquist.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffnyquist.c&lang=en#line-193) · [liquid.h:2852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2852) · [LMX adapter: audio.lm2:27333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7e9230425ca3c622).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2852 (liquid_dsp: liquid_firdes_rfsech)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2852) · [LMX adapter: audio.lm2:27333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27333)

- [`audio\dsp\liquid_firdes_rkaiser`](../../docs/core_catalog/bindings/audio.lm2#L27455)

  Design root-Nyquist Kaiser filter

  **Call shape [`liquid_firdes_rkaiser`](../../docs/core_catalog/bindings/audio.lm2#L27455):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_rkaiser(input__k input__m input__beta input__dt input__h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Design frequency-shifted root-Nyquist filter based on
  the Kaiser-windowed sinc.

  </details>

  **C implementation:** [rkaiser.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frkaiser.c&lang=en#line-47)

  Source: [rkaiser.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frkaiser.c&lang=en#line-39) · [liquid.h:2833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2833) · [LMX adapter: audio.lm2:27333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fad5b9dca22a8f23).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2834 (liquid_dsp: liquid_firdes_rkaiser)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2834) · [LMX adapter: audio.lm2:27333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27333)

- [`audio\dsp\liquid_firdes_rrcos`](../../docs/core_catalog/bindings/audio.lm2#L27465)

  Design root-Nyquist raised-cosine filter

  **Call shape [`liquid_firdes_rrcos`](../../docs/core_catalog/bindings/audio.lm2#L27465):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_rrcos(input__k input__m input__beta input__dt input__h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Design root-Nyquist raised-cosine filter

  </details>

  **C implementation:** [rrcos.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frrcos.c&lang=en#line-38)

  Source: [rrcos.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Frrcos.c&lang=en#line-32) · [liquid.h:2830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2830) · [LMX adapter: audio.lm2:27333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a82d0a21670df0e1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2831 (liquid_dsp: liquid_firdes_rrcos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2831) · [LMX adapter: audio.lm2:27333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-27333)

- [`audio\dsp\liquid_firdes_windowf`](../../docs/core_catalog/bindings/audio.lm2#L17205)

  Design FIR filter using generic window/taper method

  **Call shape [`liquid_firdes_windowf`](../../docs/core_catalog/bindings/audio.lm2#L17205):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_windowf(input__wtype input__n input__fc input__arg input__h)
  ```

  **C implementation:** [firdes.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-272)

  Source: [firdes.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-266) · [liquid.h:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2771) · [LMX adapter: audio.lm2:17192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17192)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fb80f4fd7da1bed4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2777 (liquid_dsp: liquid_firdes_windowf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2777) · [LMX adapter: audio.lm2:17192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17192)

- [`audio\dsp\liquid_firdespm_halfband_as`](../../docs/core_catalog/bindings/audio.lm2#L26152)

  Design halfband filter using Parks-McClellan algorithm given the filter length and desired stop-band suppression

  **Call shape [`liquid_firdespm_halfband_as`](../../docs/core_catalog/bindings/audio.lm2#L26152):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdespm_halfband_as(input__m input__as input__h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  perform search to find optimal coefficients given stop-band suppression
  NOTE: this is accurate but slow as it must iterate over the search for
  a halfband filter design with a specific transition band

  </details>

  **C implementation:** [firdespm_halfband.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm_halfband.c&lang=en#line-218)

  Source: [firdespm_halfband.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm_halfband.c&lang=en#line-215) · [liquid.h:2762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2762) · [LMX adapter: audio.lm2:26142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26142)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1ab9f1ebb8a25063).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2767 (liquid_dsp: liquid_firdespm_halfband_as)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2767) · [LMX adapter: audio.lm2:26142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26142)

- [`audio\dsp\liquid_firdespm_halfband_ft`](../../docs/core_catalog/bindings/audio.lm2#L26166)

  Design halfband filter using Parks-McClellan algorithm given the filter length and desired transition band

  **Call shape [`liquid_firdespm_halfband_ft`](../../docs/core_catalog/bindings/audio.lm2#L26166):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdespm_halfband_ft(input__m input__ft input__h)
  ```

  **C implementation — source variants:** [firdespm.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm.c&lang=en#line-989) · [firdespm_halfband.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdespm_halfband.c&lang=en#line-203)

  Source: [liquid.h:2753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2753) · [LMX adapter: audio.lm2:26156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26156) · [liquid.h:2758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2758) · [LMX adapter: audio.lm2:26156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26156)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a1914b89e43b1c5c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Finite impulse response](https://en.wikipedia.org/wiki/Finite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2758 (liquid_dsp: liquid_firdespm_halfband_ft)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2758) · [LMX adapter: audio.lm2:26156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26156)

- [`audio\dsp\liquid_iirdes`](../../docs/core_catalog/bindings/audio.lm2#L17953)

  IIR filter design template

  **Call shape [`liquid_iirdes`](../../docs/core_catalog/bindings/audio.lm2#L17953):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_iirdes(input__ftype input__btype input__format input__n input__fc input__f0 input__ap input__as input__b input__a)
  ```

  **C implementation:** [iirdes.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=en#line-581)

  Source: [iirdes.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirdes.c&lang=en#line-570) · [liquid.h:2982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2982) · [LMX adapter: audio.lm2:17933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17933)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_171472f8a094af4c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2993 (liquid_dsp: liquid_iirdes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2993) · [LMX adapter: audio.lm2:17933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17933)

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

- [`audio\dsp\iirfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10192)

  Copy object including all internal objects and state

  **Call shape [`iirfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10192):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_copy(input__q)
  ```

  **C implementation:** [iirfilt.proto.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-434)

  Source: [liquid.h:3968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3968) · [LMX adapter: audio.lm2:10185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10185) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:10185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10185)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6ab3ec7edfdaf895).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4044 (liquid_dsp: iirfilt_cccf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:10185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10185)

- [`audio\dsp\iirfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22879)

  Create infinite impulse response filter from external coefficients. Note that the number of feed-forward and feed-back coefficients do not need to be equal, but they do need to be non-zero. Furthermore, the first feed-back coefficient \(a_0\) cannot be equal to zero, otherwise the filter will be invalid as this value is factored out from all coefficients. For stability reasons the number of coefficients should reasonably not exceed about 8 for single-precision floating-point.

  **Call shape [`iirfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22879):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_create(input__b input__nb input__a input__na)
  ```

  **C implementation:** [iirfilt.proto.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-95)

  Source: [liquid.h:3897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3897) · [LMX adapter: audio.lm2:22864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22864) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:22864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22864)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dba48ca4fe265ab9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4044 (liquid_dsp: iirfilt_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:22864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22864)

- [`audio\dsp\iirfilt_cccf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L8813)

  Create simple first-order DC-blocking filter with transfer function \( H(z) = \frac{1 - z^{-1}}{1 - (1-\alpha)z^{-1}} \)

  **Call shape [`iirfilt_cccf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L8813):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_create_dc_blocker(input__alpha)
  ```

  **C implementation:** [iirfilt.proto.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-382)

  Source: [liquid.h:3954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3954) · [LMX adapter: audio.lm2:8806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8806) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:8806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8806)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6d926da1205d20e8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4044 (liquid_dsp: iirfilt_cccf_create_dc_blocker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:8806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8806)

- [`audio\dsp\iirfilt_cccf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L29073)

  Create 8th-order differentiator filter

  **Call shape [`iirfilt_cccf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L29073):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_create_differentiator()
  ```

  **C implementation:** [iirfilt.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-329)

  Source: [liquid.h:3951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3951) · [LMX adapter: audio.lm2:29067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29067) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:29067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29067)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a97d52c632c80d33).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4044 (liquid_dsp: iirfilt_cccf_create_differentiator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:29067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29067)

- [`audio\dsp\iirfilt_cccf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L29079)

  Create 8th-order integrator filter

  **Call shape [`iirfilt_cccf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L29079):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_create_integrator()
  ```

  **C implementation:** [iirfilt.proto.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-280)

  Source: [liquid.h:3948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3948) · [LMX adapter: audio.lm2:29067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29067) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:29067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29067)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a5f798f6b0fc3e80).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4044 (liquid_dsp: iirfilt_cccf_create_integrator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:29067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29067)

- [`audio\dsp\iirfilt_cccf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L25818)

  Create simplified low-pass Butterworth IIR filter

  **Call shape [`iirfilt_cccf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L25818):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_create_lowpass(input__order input__fc)
  ```

  **C implementation:** [iirfilt.proto.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-267)

  Source: [liquid.h:3942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3942) · [LMX adapter: audio.lm2:25810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25810) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:25810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25810)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6cbba6e60e9e9186).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4044 (liquid_dsp: iirfilt_cccf_create_lowpass)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:25810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25810)

- [`audio\dsp\iirfilt_cccf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L9007)

  Create filter to operate as second-order integrating phase-locked loop (active lag design)

  **Call shape [`iirfilt_cccf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L9007):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_create_pll(input__w input__zeta input__K)
  ```

  **C implementation:** [iirfilt.proto.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-406)

  Source: [liquid.h:3959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3959) · [LMX adapter: audio.lm2:8999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8999) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:8999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8999)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_26b724349ef518af).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4044 (liquid_dsp: iirfilt_cccf_create_pll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:8999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8999)

- [`audio\dsp\iirfilt_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17886)

  Create IIR filter from design template

  **Call shape [`iirfilt_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17886):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_create_prototype(input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  **C implementation:** [iirfilt.proto.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-213)

  Source: [liquid.h:3923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3923) · [LMX adapter: audio.lm2:17869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17869) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:17869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17869)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f9d8d2367545f094).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4044 (liquid_dsp: iirfilt_cccf_create_prototype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:17869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17869)

- [`audio\dsp\iirfilt_cccf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L22259)

  Create IIR filter using 2nd-order sections from external coefficients.

  **Call shape [`iirfilt_cccf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L22259):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_create_sos(input__b input__a input__nsos)
  ```

  **C implementation:** [iirfilt.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-164)

  Source: [liquid.h:3914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3914) · [LMX adapter: audio.lm2:22250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22250) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:22250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22250)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_887eea422096e200).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4044 (liquid_dsp: iirfilt_cccf_create_sos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:22250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22250)

- [`audio\dsp\iirfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10203)

  Destroy iirfilt object, freeing all internal memory

  **Call shape [`iirfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10203):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_destroy(input__q)
  ```

  **C implementation:** [iirfilt.proto.c:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-481)

  Source: [liquid.h:3971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3971) · [LMX adapter: audio.lm2:10196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10196) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:10196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10196)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a02f879b182f8be8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4044 (liquid_dsp: iirfilt_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:10196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10196)

- [`audio\dsp\iirfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L16474)

  Compute filter output given a single input sample

  **Call shape [`iirfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L16474):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirfilt.proto.c:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-636)

  Source: [liquid.h:3990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3990) · [LMX adapter: audio.lm2:16464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16464) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:16464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16464)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_15e469ad60f97c30).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4044 (liquid_dsp: iirfilt_cccf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:16464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16464)

- [`audio\dsp\iirfilt_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L16505)

  Execute the filter on a block of input samples; in-place operation is permitted (the input and output buffers may be the same)

  **Call shape [`iirfilt_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L16505):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [iirfilt.proto.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-654)

  Source: [liquid.h:3998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3998) · [LMX adapter: audio.lm2:16492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16492) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:16492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16492)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a75aa1265d7fa01d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4044 (liquid_dsp: iirfilt_cccf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:16492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16492)

- [`audio\dsp\iirfilt_cccf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L16446)

  Compute complex frequency response of filter object

  **Call shape [`iirfilt_cccf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L16446):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_freqresponse(input__q input__fc input__H)
  ```

  **C implementation:** [iirfilt.proto.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-678)

  Source: [liquid.h:4015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4015) · [LMX adapter: audio.lm2:16436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16436) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:16436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16436)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fc62e576076cb6be).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4044 (liquid_dsp: iirfilt_cccf_freqresponse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:16436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16436)

- [`audio\dsp\iirfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L10229)

  Return number of coefficients for iirfilt object (maximum between the feed-forward and feed-back coefficients). Note that the filter length = filter order + 1

  **Call shape [`iirfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L10229):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_get_length(input__q)
  ```

  <a id="worked-capi_66ee32d55eb0c8d7"></a>
  **LMX example · `iirfilt_cccf_get_length`**

  Compare the result of `iirfilt_cccf_get_length` with a threshold of 16, including the boundary.

  ```lm2
  uint: measured := audio\dsp\liquid_dsp\iirfilt_cccf_get_length(_q)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [iirfilt.proto.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-669)

  Source: [liquid.h:4010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4010) · [LMX adapter: audio.lm2:10221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10221) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:10221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10221)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_66ee32d55eb0c8d7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4044 (liquid_dsp: iirfilt_cccf_get_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:10221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10221)

- [`audio\dsp\iirfilt_cccf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L16424)

  Compute power spectral density response of filter object in dB

  **Call shape [`iirfilt_cccf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L16424):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_get_psd(input__q input__fc)
  ```

  **C implementation:** [iirfilt.proto.c:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-723)

  Source: [liquid.h:4023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4023) · [LMX adapter: audio.lm2:16416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16416) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:16416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16416)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_04d73ba4e8339916).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4044 (liquid_dsp: iirfilt_cccf_get_psd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:16416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16416)

- [`audio\dsp\iirfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L16487)

  Get output scaling for filter

  **Call shape [`iirfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L16487):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_get_scale(input__q input__scale)
  ```

  **C implementation:** [iirfilt.proto.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-560)

  Source: [liquid.h:3985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3985) · [LMX adapter: audio.lm2:16479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16479) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:16479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16479)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cfa09b77684e7377).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4044 (liquid_dsp: iirfilt_cccf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:16479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16479)

- [`audio\dsp\iirfilt_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L16431)

  Compute and return group delay of filter object

  **Call shape [`iirfilt_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L16431):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [iirfilt.proto.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-733)

  Source: [liquid.h:4029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4029) · [LMX adapter: audio.lm2:16416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16416) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:16416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16416)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1f30d12a1fa77694).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4044 (liquid_dsp: iirfilt_cccf_groupdelay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:16416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16416)

- [`audio\dsp\iirfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L10210)

  Print iirfilt object properties to stdout

  **Call shape [`iirfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L10210):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_print(input__q)
  ```

  **C implementation:** [iirfilt.proto.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-506)

  Source: [liquid.h:3974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3974) · [LMX adapter: audio.lm2:10196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10196) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:10196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10196)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0b73af12654e1306).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4044 (liquid_dsp: iirfilt_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:10196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10196)

- [`audio\dsp\iirfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10217)

  Reset iirfilt object internals

  **Call shape [`iirfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10217):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_reset(input__q)
  ```

  **C implementation:** [iirfilt.proto.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-535)

  Source: [liquid.h:3977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3977) · [LMX adapter: audio.lm2:10196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10196) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:10196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10196)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5c4b0ab87b37c522).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4044 (liquid_dsp: iirfilt_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:10196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10196)

- [`audio\dsp\iirfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L16459)

  Set output scaling for filter

  **Call shape [`iirfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L16459):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_set_scale(input__q input__scale)
  ```

  **C implementation:** [iirfilt.proto.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-553)

  Source: [liquid.h:3980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3980) · [LMX adapter: audio.lm2:16451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16451) · [liquid.h:4044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:16451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16451)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_84d4f0536c5d227c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4044 (liquid_dsp: iirfilt_cccf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4044) · [LMX adapter: audio.lm2:16451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16451)

- [`audio\dsp\iirfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10253)

  Copy object including all internal objects and state

  **Call shape [`iirfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10253):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_copy(input__q)
  ```

  **C implementation:** [iirfilt.proto.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-434)

  Source: [liquid.h:3968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3968) · [LMX adapter: audio.lm2:10246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10246) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:10246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10246)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_efebcb997acb682a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4039 (liquid_dsp: iirfilt_crcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:10246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10246)

- [`audio\dsp\iirfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L21142)

  Create infinite impulse response filter from external coefficients. Note that the number of feed-forward and feed-back coefficients do not need to be equal, but they do need to be non-zero. Furthermore, the first feed-back coefficient \(a_0\) cannot be equal to zero, otherwise the filter will be invalid as this value is factored out from all coefficients. For stability reasons the number of coefficients should reasonably not exceed about 8 for single-precision floating-point.

  **Call shape [`iirfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L21142):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_create(input__b input__nb input__a input__na)
  ```

  **C implementation:** [iirfilt.proto.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-95)

  Source: [liquid.h:3897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3897) · [LMX adapter: audio.lm2:21127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21127) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:21127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21127)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c5213c569938aae3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4039 (liquid_dsp: iirfilt_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:21127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21127)

- [`audio\dsp\iirfilt_crcf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L8824)

  Create simple first-order DC-blocking filter with transfer function \( H(z) = \frac{1 - z^{-1}}{1 - (1-\alpha)z^{-1}} \)

  **Call shape [`iirfilt_crcf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L8824):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_create_dc_blocker(input__alpha)
  ```

  **C implementation:** [iirfilt.proto.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-382)

  Source: [liquid.h:3954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3954) · [LMX adapter: audio.lm2:8817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8817) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:8817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8817)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_87a943702ac10584).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4039 (liquid_dsp: iirfilt_crcf_create_dc_blocker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:8817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8817)

- [`audio\dsp\iirfilt_crcf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L29088)

  Create 8th-order differentiator filter

  **Call shape [`iirfilt_crcf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L29088):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_create_differentiator()
  ```

  **C implementation:** [iirfilt.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-329)

  Source: [liquid.h:3951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3951) · [LMX adapter: audio.lm2:29082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29082) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:29082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29082)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_266f00211ca19cc9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4039 (liquid_dsp: iirfilt_crcf_create_differentiator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:29082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29082)

- [`audio\dsp\iirfilt_crcf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L29094)

  Create 8th-order integrator filter

  **Call shape [`iirfilt_crcf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L29094):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_create_integrator()
  ```

  **C implementation:** [iirfilt.proto.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-280)

  Source: [liquid.h:3948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3948) · [LMX adapter: audio.lm2:29082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29082) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:29082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29082)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3eceada3c7eb7c0b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4039 (liquid_dsp: iirfilt_crcf_create_integrator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:29082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29082)

- [`audio\dsp\iirfilt_crcf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L25830)

  Create simplified low-pass Butterworth IIR filter

  **Call shape [`iirfilt_crcf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L25830):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_create_lowpass(input__order input__fc)
  ```

  **C implementation:** [iirfilt.proto.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-267)

  Source: [liquid.h:3942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3942) · [LMX adapter: audio.lm2:25822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25822) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:25822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25822)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6a9246dac4002952).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4039 (liquid_dsp: iirfilt_crcf_create_lowpass)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:25822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25822)

- [`audio\dsp\iirfilt_crcf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L9019)

  Create filter to operate as second-order integrating phase-locked loop (active lag design)

  **Call shape [`iirfilt_crcf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L9019):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_create_pll(input__w input__zeta input__K)
  ```

  **C implementation:** [iirfilt.proto.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-406)

  Source: [liquid.h:3959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3959) · [LMX adapter: audio.lm2:9011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9011) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:9011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9011)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3675e6b82de432e6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4039 (liquid_dsp: iirfilt_crcf_create_pll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:9011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9011)

- [`audio\dsp\iirfilt_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17907)

  Create IIR filter from design template

  **Call shape [`iirfilt_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17907):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_create_prototype(input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  **C implementation:** [iirfilt.proto.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-213)

  Source: [liquid.h:3923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3923) · [LMX adapter: audio.lm2:17890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17890) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:17890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17890)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bab63380b5ed3fd9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4039 (liquid_dsp: iirfilt_crcf_create_prototype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:17890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17890)

- [`audio\dsp\iirfilt_crcf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L20564)

  Create IIR filter using 2nd-order sections from external coefficients.

  **Call shape [`iirfilt_crcf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L20564):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_create_sos(input__b input__a input__nsos)
  ```

  **C implementation:** [iirfilt.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-164)

  Source: [liquid.h:3914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3914) · [LMX adapter: audio.lm2:20555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20555) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:20555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20555)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b2f9166f12aa60d6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4039 (liquid_dsp: iirfilt_crcf_create_sos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:20555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20555)

- [`audio\dsp\iirfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10264)

  Destroy iirfilt object, freeing all internal memory

  **Call shape [`iirfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10264):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_destroy(input__q)
  ```

  **C implementation:** [iirfilt.proto.c:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-481)

  Source: [liquid.h:3971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3971) · [LMX adapter: audio.lm2:10257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10257) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:10257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10257)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_89e519f21c706367).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4039 (liquid_dsp: iirfilt_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:10257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10257)

- [`audio\dsp\iirfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L16567)

  Compute filter output given a single input sample

  **Call shape [`iirfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L16567):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirfilt.proto.c:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-636)

  Source: [liquid.h:3990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3990) · [LMX adapter: audio.lm2:16557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16557) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:16557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16557)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3114fb1ee36e83eb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4039 (liquid_dsp: iirfilt_crcf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:16557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16557)

- [`audio\dsp\iirfilt_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L16598)

  Execute the filter on a block of input samples; in-place operation is permitted (the input and output buffers may be the same)

  **Call shape [`iirfilt_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L16598):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [iirfilt.proto.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-654)

  Source: [liquid.h:3998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3998) · [LMX adapter: audio.lm2:16585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16585) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:16585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16585)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d3a6b76d983157a5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4039 (liquid_dsp: iirfilt_crcf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:16585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16585)

- [`audio\dsp\iirfilt_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L16552)

  Compute complex frequency response of filter object

  **Call shape [`iirfilt_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L16552):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_freqresponse(input__q input__fc input__H)
  ```

  **C implementation:** [iirfilt.proto.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-678)

  Source: [liquid.h:4015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4015) · [LMX adapter: audio.lm2:16542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16542) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:16542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16542)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5205f1e584292267).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4039 (liquid_dsp: iirfilt_crcf_freqresponse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:16542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16542)

- [`audio\dsp\iirfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L10290)

  Return number of coefficients for iirfilt object (maximum between the feed-forward and feed-back coefficients). Note that the filter length = filter order + 1

  **Call shape [`iirfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L10290):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_get_length(input__q)
  ```

  **C implementation:** [iirfilt.proto.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-669)

  Source: [liquid.h:4010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4010) · [LMX adapter: audio.lm2:10282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10282) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:10282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10282)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4865e593d72cfdb1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4039 (liquid_dsp: iirfilt_crcf_get_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:10282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10282)

- [`audio\dsp\iirfilt_crcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L16518)

  Compute power spectral density response of filter object in dB

  **Call shape [`iirfilt_crcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L16518):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_get_psd(input__q input__fc)
  ```

  **C implementation:** [iirfilt.proto.c:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-723)

  Source: [liquid.h:4023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4023) · [LMX adapter: audio.lm2:16510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16510) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:16510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16510)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2bde63e499122739).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4039 (liquid_dsp: iirfilt_crcf_get_psd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:16510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16510)

- [`audio\dsp\iirfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L16580)

  Get output scaling for filter

  **Call shape [`iirfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L16580):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_get_scale(input__q input__scale)
  ```

  **C implementation:** [iirfilt.proto.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-560)

  Source: [liquid.h:3985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3985) · [LMX adapter: audio.lm2:16572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16572) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:16572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16572)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f6a697807dce48f1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4039 (liquid_dsp: iirfilt_crcf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:16572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16572)

- [`audio\dsp\iirfilt_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L16525)

  Compute and return group delay of filter object

  **Call shape [`iirfilt_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L16525):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [iirfilt.proto.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-733)

  Source: [liquid.h:4029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4029) · [LMX adapter: audio.lm2:16510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16510) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:16510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16510)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_465409cdb8485d86).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4039 (liquid_dsp: iirfilt_crcf_groupdelay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:16510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16510)

- [`audio\dsp\iirfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L10271)

  Print iirfilt object properties to stdout

  **Call shape [`iirfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L10271):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_print(input__q)
  ```

  **C implementation:** [iirfilt.proto.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-506)

  Source: [liquid.h:3974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3974) · [LMX adapter: audio.lm2:10257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10257) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:10257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10257)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_10a35d770f21b6f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4039 (liquid_dsp: iirfilt_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:10257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10257)

- [`audio\dsp\iirfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10278)

  Reset iirfilt object internals

  **Call shape [`iirfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10278):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_reset(input__q)
  ```

  **C implementation:** [iirfilt.proto.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-535)

  Source: [liquid.h:3977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3977) · [LMX adapter: audio.lm2:10257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10257) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:10257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10257)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4d2a8e49214cdcc7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4039 (liquid_dsp: iirfilt_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:10257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10257)

- [`audio\dsp\iirfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L16537)

  Set output scaling for filter

  **Call shape [`iirfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L16537):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_set_scale(input__q input__scale)
  ```

  **C implementation:** [iirfilt.proto.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-553)

  Source: [liquid.h:3980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3980) · [LMX adapter: audio.lm2:16529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16529) · [liquid.h:4039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:16529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16529)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_62795bb12f7bcb12).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4039 (liquid_dsp: iirfilt_crcf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4039) · [LMX adapter: audio.lm2:16529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16529)

- [`audio\dsp\iirfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10314)

  Copy object including all internal objects and state

  **Call shape [`iirfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10314):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_copy(input__q)
  ```

  **C implementation:** [iirfilt.proto.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-434)

  Source: [liquid.h:3968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3968) · [LMX adapter: audio.lm2:10307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10307) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:10307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10307)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_57be17301121f636).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4034 (liquid_dsp: iirfilt_rrrf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:10307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10307)

- [`audio\dsp\iirfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L21161)

  Create infinite impulse response filter from external coefficients. Note that the number of feed-forward and feed-back coefficients do not need to be equal, but they do need to be non-zero. Furthermore, the first feed-back coefficient \(a_0\) cannot be equal to zero, otherwise the filter will be invalid as this value is factored out from all coefficients. For stability reasons the number of coefficients should reasonably not exceed about 8 for single-precision floating-point.

  **Call shape [`iirfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L21161):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_create(input__b input__nb input__a input__na)
  ```

  **C implementation:** [iirfilt.proto.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-95)

  Source: [liquid.h:3897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3897) · [LMX adapter: audio.lm2:21146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21146) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:21146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21146)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4ba8fd4ac877e768).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4034 (liquid_dsp: iirfilt_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:21146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21146)

- [`audio\dsp\iirfilt_rrrf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L8835)

  Create simple first-order DC-blocking filter with transfer function \( H(z) = \frac{1 - z^{-1}}{1 - (1-\alpha)z^{-1}} \)

  **Call shape [`iirfilt_rrrf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L8835):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_create_dc_blocker(input__alpha)
  ```

  **C implementation:** [iirfilt.proto.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-382)

  Source: [liquid.h:3954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3954) · [LMX adapter: audio.lm2:8828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8828) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:8828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8828)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_089cb1bc2b113e79).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4034 (liquid_dsp: iirfilt_rrrf_create_dc_blocker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:8828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-8828)

- [`audio\dsp\iirfilt_rrrf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L29103)

  Create 8th-order differentiator filter

  **Call shape [`iirfilt_rrrf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L29103):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_create_differentiator()
  ```

  **C implementation:** [iirfilt.proto.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-329)

  Source: [liquid.h:3951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3951) · [LMX adapter: audio.lm2:29097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29097) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:29097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29097)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_683c778a487d46ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4034 (liquid_dsp: iirfilt_rrrf_create_differentiator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:29097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29097)

- [`audio\dsp\iirfilt_rrrf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L29109)

  Create 8th-order integrator filter

  **Call shape [`iirfilt_rrrf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L29109):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_create_integrator()
  ```

  **C implementation:** [iirfilt.proto.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-280)

  Source: [liquid.h:3948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3948) · [LMX adapter: audio.lm2:29097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29097) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:29097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29097)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c0a7653a277ed27f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4034 (liquid_dsp: iirfilt_rrrf_create_integrator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:29097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29097)

- [`audio\dsp\iirfilt_rrrf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L25842)

  Create simplified low-pass Butterworth IIR filter

  **Call shape [`iirfilt_rrrf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L25842):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_create_lowpass(input__order input__fc)
  ```

  **C implementation:** [iirfilt.proto.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-267)

  Source: [liquid.h:3942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3942) · [LMX adapter: audio.lm2:25834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25834) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:25834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25834)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4ceaccffb4d6697c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4034 (liquid_dsp: iirfilt_rrrf_create_lowpass)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:25834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-25834)

- [`audio\dsp\iirfilt_rrrf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L9031)

  Create filter to operate as second-order integrating phase-locked loop (active lag design)

  **Call shape [`iirfilt_rrrf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L9031):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_create_pll(input__w input__zeta input__K)
  ```

  **C implementation:** [iirfilt.proto.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-406)

  Source: [liquid.h:3959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3959) · [LMX adapter: audio.lm2:9023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9023) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:9023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9023)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5031cfb7a1bb3d5e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4034 (liquid_dsp: iirfilt_rrrf_create_pll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:9023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-9023)

- [`audio\dsp\iirfilt_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17928)

  Create IIR filter from design template

  **Call shape [`iirfilt_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17928):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_create_prototype(input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  **C implementation:** [iirfilt.proto.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-213)

  Source: [liquid.h:3923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3923) · [LMX adapter: audio.lm2:17911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17911) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:17911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17911)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_01a8e5d8be610d9f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4034 (liquid_dsp: iirfilt_rrrf_create_prototype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:17911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17911)

- [`audio\dsp\iirfilt_rrrf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L20577)

  Create IIR filter using 2nd-order sections from external coefficients.

  **Call shape [`iirfilt_rrrf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L20577):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_create_sos(input__b input__a input__nsos)
  ```

  **C implementation:** [iirfilt.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-164)

  Source: [liquid.h:3914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3914) · [LMX adapter: audio.lm2:20568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20568) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:20568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20568)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_abbc5c457af66e6e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4034 (liquid_dsp: iirfilt_rrrf_create_sos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:20568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20568)

- [`audio\dsp\iirfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10325)

  Destroy iirfilt object, freeing all internal memory

  **Call shape [`iirfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10325):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_destroy(input__q)
  ```

  **C implementation:** [iirfilt.proto.c:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-481)

  Source: [liquid.h:3971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3971) · [LMX adapter: audio.lm2:10318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10318) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:10318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10318)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c7a376c026621be2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4034 (liquid_dsp: iirfilt_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:10318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10318)

- [`audio\dsp\iirfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L16645)

  Compute filter output given a single input sample

  **Call shape [`iirfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L16645):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirfilt.proto.c:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-636)

  Source: [liquid.h:3990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3990) · [LMX adapter: audio.lm2:16635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16635) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:16635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16635)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ab7a009bdc485393).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4034 (liquid_dsp: iirfilt_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:16635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16635)

- [`audio\dsp\iirfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L16691)

  Execute the filter on a block of input samples; in-place operation is permitted (the input and output buffers may be the same)

  **Call shape [`iirfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L16691):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [iirfilt.proto.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-654)

  Source: [liquid.h:3998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3998) · [LMX adapter: audio.lm2:16678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16678) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:16678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16678)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d2102cbe2dcd8ec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4034 (liquid_dsp: iirfilt_rrrf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:16678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16678)

- [`audio\dsp\iirfilt_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L16660)

  Compute complex frequency response of filter object

  **Call shape [`iirfilt_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L16660):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_freqresponse(input__q input__fc input__H)
  ```

  **C implementation:** [iirfilt.proto.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-678)

  Source: [liquid.h:4015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4015) · [LMX adapter: audio.lm2:16650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16650) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:16650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16650)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_77c1d1ee1e0928d8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4034 (liquid_dsp: iirfilt_rrrf_freqresponse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:16650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16650)

- [`audio\dsp\iirfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L10351)

  Return number of coefficients for iirfilt object (maximum between the feed-forward and feed-back coefficients). Note that the filter length = filter order + 1

  **Call shape [`iirfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L10351):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_get_length(input__q)
  ```

  **C implementation:** [iirfilt.proto.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-669)

  Source: [liquid.h:4010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4010) · [LMX adapter: audio.lm2:10343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10343) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:10343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10343)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_924eec9d76327512).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4034 (liquid_dsp: iirfilt_rrrf_get_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:10343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10343)

- [`audio\dsp\iirfilt_rrrf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L16611)

  Compute power spectral density response of filter object in dB

  **Call shape [`iirfilt_rrrf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L16611):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_get_psd(input__q input__fc)
  ```

  **C implementation:** [iirfilt.proto.c:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-723)

  Source: [liquid.h:4023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4023) · [LMX adapter: audio.lm2:16603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16603) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:16603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16603)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_48b63c57d0c3cc95).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4034 (liquid_dsp: iirfilt_rrrf_get_psd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:16603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16603)

- [`audio\dsp\iirfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L16673)

  Get output scaling for filter

  **Call shape [`iirfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L16673):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_get_scale(input__q input__scale)
  ```

  **C implementation:** [iirfilt.proto.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-560)

  Source: [liquid.h:3985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3985) · [LMX adapter: audio.lm2:16665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16665) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:16665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16665)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cc6d34676772b74e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4034 (liquid_dsp: iirfilt_rrrf_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:16665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16665)

- [`audio\dsp\iirfilt_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L16618)

  Compute and return group delay of filter object

  **Call shape [`iirfilt_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L16618):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [iirfilt.proto.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-733)

  Source: [liquid.h:4029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4029) · [LMX adapter: audio.lm2:16603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16603) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:16603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16603)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4dd5ff2a8644f794).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4034 (liquid_dsp: iirfilt_rrrf_groupdelay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:16603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16603)

- [`audio\dsp\iirfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L10332)

  Print iirfilt object properties to stdout

  **Call shape [`iirfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L10332):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_print(input__q)
  ```

  **C implementation:** [iirfilt.proto.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-506)

  Source: [liquid.h:3974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3974) · [LMX adapter: audio.lm2:10318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10318) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:10318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10318)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4155ed582496446b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4034 (liquid_dsp: iirfilt_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:10318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10318)

- [`audio\dsp\iirfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10339)

  Reset iirfilt object internals

  **Call shape [`iirfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10339):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_reset(input__q)
  ```

  **C implementation:** [iirfilt.proto.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-535)

  Source: [liquid.h:3977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3977) · [LMX adapter: audio.lm2:10318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10318) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:10318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10318)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a9d2210b31c5cb54).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4034 (liquid_dsp: iirfilt_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:10318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10318)

- [`audio\dsp\iirfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L16630)

  Set output scaling for filter

  **Call shape [`iirfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L16630):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_set_scale(input__q input__scale)
  ```

  **C implementation:** [iirfilt.proto.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfilt.proto.c&lang=en#line-553)

  Source: [liquid.h:3980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3980) · [LMX adapter: audio.lm2:16622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16622) · [liquid.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:16622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16622)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_84431ba189449465).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4034 (liquid_dsp: iirfilt_rrrf_set_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4034) · [LMX adapter: audio.lm2:16622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16622)

<a id="family-dsp-iirfiltsos"></a>
### Second-order sections

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_b`, `_a` | Three numerator and three denominator coefficients of the second-order section. |
| `_x`, `_y` | One input sample and destination for one output sample. |
| `_fc` | Normalized frequency for evaluating group delay. |

- [`audio\dsp\iirfiltsos_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10374)

  Copy object including all internal objects and state

  **Call shape [`iirfiltsos_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10374):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_cccf_copy(input__q)
  ```

  <a id="worked-capi_bed88f9e91f5635b"></a>
  **LMX example · `iirfiltsos_cccf_copy`**

  Collect the inputs of `iirfiltsos_cccf_copy` in one method description.

  ```lm2
  ReadIirfiltsosCccfCopy:
      audio\dsp\liquid_dsp\iirfiltsos_cccf: _q
      return: audio\dsp\liquid_dsp\iirfiltsos_cccf
      run:
          return: audio\dsp\liquid_dsp\iirfiltsos_cccf_copy(_q)
  ```

  Calling `run` yields a `iirfiltsos_cccf` value that another method of the same input type can receive.

  **C implementation:** [iirfiltsos.proto.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-103)

  Source: [liquid.h:4068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4068) · [LMX adapter: audio.lm2:10368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10368) · [liquid.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4128) · [LMX adapter: audio.lm2:10368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10368)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bed88f9e91f5635b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4128 (liquid_dsp: iirfiltsos_cccf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4128) · [LMX adapter: audio.lm2:10368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10368)

- [`audio\dsp\iirfiltsos_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L30419)

  create 2nd-order infinite impulse response filter

  **Call shape [`iirfiltsos_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L30419):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_cccf_create(input__b input__a)
  ```

  **C implementation:** [iirfiltsos.proto.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-57)

  Source: [liquid.h:4062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4062) · [LMX adapter: audio.lm2:30412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30412) · [liquid.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4128) · [LMX adapter: audio.lm2:30412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30412)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f55f85fe4cf86041).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4128 (liquid_dsp: iirfiltsos_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4128) · [LMX adapter: audio.lm2:30412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30412)

- [`audio\dsp\iirfiltsos_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10384)

  destroy iirfiltsos object, freeing all internal memory

  **Call shape [`iirfiltsos_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10384):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_cccf_destroy(input__q)
  ```

  **C implementation:** [iirfiltsos.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-124)

  Source: [liquid.h:4079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4079) · [LMX adapter: audio.lm2:10378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10378) · [liquid.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4128) · [LMX adapter: audio.lm2:10378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10378)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6133e279589d5e7f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4128 (liquid_dsp: iirfiltsos_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4128) · [LMX adapter: audio.lm2:10378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10378)

- [`audio\dsp\iirfiltsos_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L16719)

  compute filter output

  **Call shape [`iirfiltsos_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L16719):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_cccf_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirfiltsos.proto.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-175)

  Source: [liquid.h:4088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4088) · [LMX adapter: audio.lm2:16709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16709) · [liquid.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4128) · [LMX adapter: audio.lm2:16709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16709)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3655d19fe2cf4cee).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4128 (liquid_dsp: iirfiltsos_cccf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4128) · [LMX adapter: audio.lm2:16709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16709)

- [`audio\dsp\iirfiltsos_cccf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L16727)

  compute filter output, direct-form I method

  **Call shape [`iirfiltsos_cccf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L16727):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_cccf_execute_df1(input__q input__x input__y)
  ```

  **C implementation:** [iirfiltsos.proto.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-188)

  Source: [liquid.h:4096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4096) · [LMX adapter: audio.lm2:16709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16709) · [liquid.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4128) · [LMX adapter: audio.lm2:16709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16709)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_707ef84f525a8088).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4128 (liquid_dsp: iirfiltsos_cccf_execute_df1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4128) · [LMX adapter: audio.lm2:16709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16709)

- [`audio\dsp\iirfiltsos_cccf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L16735)

  compute filter output, direct-form II method

  **Call shape [`iirfiltsos_cccf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L16735):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_cccf_execute_df2(input__q input__x input__y)
  ```

  **C implementation:** [iirfiltsos.proto.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-232)

  Source: [liquid.h:4104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4104) · [LMX adapter: audio.lm2:16709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16709) · [liquid.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4128) · [LMX adapter: audio.lm2:16709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16709)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_85e026624dc21bbf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4128 (liquid_dsp: iirfiltsos_cccf_execute_df2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4128) · [LMX adapter: audio.lm2:16709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16709)

- [`audio\dsp\iirfiltsos_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L16704)

  compute and return group delay of filter object

  **Call shape [`iirfiltsos_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L16704):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_cccf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [iirfiltsos.proto.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-267)

  Source: [liquid.h:4112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4112) · [LMX adapter: audio.lm2:16696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16696) · [liquid.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4128) · [LMX adapter: audio.lm2:16696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16696)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3c303501ffa97df1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4128 (liquid_dsp: iirfiltsos_cccf_groupdelay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4128) · [LMX adapter: audio.lm2:16696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16696)

- [`audio\dsp\iirfiltsos_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L10390)

  print iirfiltsos object properties to stdout

  **Call shape [`iirfiltsos_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L10390):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_cccf_print(input__q)
  ```

  **C implementation:** [iirfiltsos.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-135)

  Source: [liquid.h:4082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4082) · [LMX adapter: audio.lm2:10378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10378) · [liquid.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4128) · [LMX adapter: audio.lm2:10378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10378)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_22fda9da52eff7e4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4128 (liquid_dsp: iirfiltsos_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4128) · [LMX adapter: audio.lm2:10378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10378)

- [`audio\dsp\iirfiltsos_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10396)

  clear/reset iirfiltsos object internals

  **Call shape [`iirfiltsos_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10396):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_cccf_reset(input__q)
  ```

  **C implementation:** [iirfiltsos.proto.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-154)

  Source: [liquid.h:4085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4085) · [LMX adapter: audio.lm2:10378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10378) · [liquid.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4128) · [LMX adapter: audio.lm2:10378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10378)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4ddc69b5c4a3f0f7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4128 (liquid_dsp: iirfiltsos_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4128) · [LMX adapter: audio.lm2:10378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10378)

- [`audio\dsp\iirfiltsos_cccf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L16749)

  explicitly set 2nd-order IIR filter coefficients

  **Call shape [`iirfiltsos_cccf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L16749):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_cccf_set_coefficients(input__q input__b input__a)
  ```

  **C implementation:** [iirfiltsos.proto.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-78)

  Source: [liquid.h:4071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4071) · [LMX adapter: audio.lm2:16740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16740) · [liquid.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4128) · [LMX adapter: audio.lm2:16740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16740)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f47b2e483746ab68).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4128 (liquid_dsp: iirfiltsos_cccf_set_coefficients)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4128) · [LMX adapter: audio.lm2:16740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16740)

- [`audio\dsp\iirfiltsos_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10419)

  Copy object including all internal objects and state

  **Call shape [`iirfiltsos_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10419):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_crcf_copy(input__q)
  ```

  **C implementation:** [iirfiltsos.proto.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-103)

  Source: [liquid.h:4068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4068) · [LMX adapter: audio.lm2:10413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10413) · [liquid.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4123) · [LMX adapter: audio.lm2:10413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10413)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_980f2a134890dd46).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4123 (liquid_dsp: iirfiltsos_crcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4123) · [LMX adapter: audio.lm2:10413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10413)

- [`audio\dsp\iirfiltsos_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L30349)

  create 2nd-order infinite impulse response filter

  **Call shape [`iirfiltsos_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L30349):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_crcf_create(input__b input__a)
  ```

  **C implementation:** [iirfiltsos.proto.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-57)

  Source: [liquid.h:4062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4062) · [LMX adapter: audio.lm2:30342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30342) · [liquid.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4123) · [LMX adapter: audio.lm2:30342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30342)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9f17d2dce2861778).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4123 (liquid_dsp: iirfiltsos_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4123) · [LMX adapter: audio.lm2:30342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30342)

- [`audio\dsp\iirfiltsos_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10429)

  destroy iirfiltsos object, freeing all internal memory

  **Call shape [`iirfiltsos_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10429):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_crcf_destroy(input__q)
  ```

  **C implementation:** [iirfiltsos.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-124)

  Source: [liquid.h:4079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4079) · [LMX adapter: audio.lm2:10423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10423) · [liquid.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4123) · [LMX adapter: audio.lm2:10423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10423)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8b390ba193fd8ac).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4123 (liquid_dsp: iirfiltsos_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4123) · [LMX adapter: audio.lm2:10423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10423)

- [`audio\dsp\iirfiltsos_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L16777)

  compute filter output

  **Call shape [`iirfiltsos_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L16777):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_crcf_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirfiltsos.proto.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-175)

  Source: [liquid.h:4088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4088) · [LMX adapter: audio.lm2:16767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16767) · [liquid.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4123) · [LMX adapter: audio.lm2:16767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16767)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_418de1b6e64c269e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4123 (liquid_dsp: iirfiltsos_crcf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4123) · [LMX adapter: audio.lm2:16767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16767)

- [`audio\dsp\iirfiltsos_crcf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L16785)

  compute filter output, direct-form I method

  **Call shape [`iirfiltsos_crcf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L16785):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_crcf_execute_df1(input__q input__x input__y)
  ```

  **C implementation:** [iirfiltsos.proto.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-188)

  Source: [liquid.h:4096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4096) · [LMX adapter: audio.lm2:16767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16767) · [liquid.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4123) · [LMX adapter: audio.lm2:16767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16767)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c786075b4689b505).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4123 (liquid_dsp: iirfiltsos_crcf_execute_df1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4123) · [LMX adapter: audio.lm2:16767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16767)

- [`audio\dsp\iirfiltsos_crcf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L16793)

  compute filter output, direct-form II method

  **Call shape [`iirfiltsos_crcf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L16793):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_crcf_execute_df2(input__q input__x input__y)
  ```

  **C implementation:** [iirfiltsos.proto.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-232)

  Source: [liquid.h:4104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4104) · [LMX adapter: audio.lm2:16767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16767) · [liquid.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4123) · [LMX adapter: audio.lm2:16767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16767)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_51332b59f045d3c1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4123 (liquid_dsp: iirfiltsos_crcf_execute_df2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4123) · [LMX adapter: audio.lm2:16767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16767)

- [`audio\dsp\iirfiltsos_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L16762)

  compute and return group delay of filter object

  **Call shape [`iirfiltsos_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L16762):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_crcf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [iirfiltsos.proto.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-267)

  Source: [liquid.h:4112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4112) · [LMX adapter: audio.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16754) · [liquid.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4123) · [LMX adapter: audio.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16754)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4d12711665afd291).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4123 (liquid_dsp: iirfiltsos_crcf_groupdelay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4123) · [LMX adapter: audio.lm2:16754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16754)

- [`audio\dsp\iirfiltsos_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L10435)

  print iirfiltsos object properties to stdout

  **Call shape [`iirfiltsos_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L10435):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_crcf_print(input__q)
  ```

  **C implementation:** [iirfiltsos.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-135)

  Source: [liquid.h:4082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4082) · [LMX adapter: audio.lm2:10423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10423) · [liquid.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4123) · [LMX adapter: audio.lm2:10423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10423)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_de4674e7119f09bd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4123 (liquid_dsp: iirfiltsos_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4123) · [LMX adapter: audio.lm2:10423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10423)

- [`audio\dsp\iirfiltsos_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10441)

  clear/reset iirfiltsos object internals

  **Call shape [`iirfiltsos_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10441):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_crcf_reset(input__q)
  ```

  **C implementation:** [iirfiltsos.proto.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-154)

  Source: [liquid.h:4085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4085) · [LMX adapter: audio.lm2:10423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10423) · [liquid.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4123) · [LMX adapter: audio.lm2:10423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10423)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e857547d35264866).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4123 (liquid_dsp: iirfiltsos_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4123) · [LMX adapter: audio.lm2:10423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10423)

- [`audio\dsp\iirfiltsos_crcf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L16807)

  explicitly set 2nd-order IIR filter coefficients

  **Call shape [`iirfiltsos_crcf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L16807):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_crcf_set_coefficients(input__q input__b input__a)
  ```

  **C implementation:** [iirfiltsos.proto.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-78)

  Source: [liquid.h:4071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4071) · [LMX adapter: audio.lm2:16798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16798) · [liquid.h:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4123) · [LMX adapter: audio.lm2:16798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16798)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f991b26970849b7f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4123 (liquid_dsp: iirfiltsos_crcf_set_coefficients)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4123) · [LMX adapter: audio.lm2:16798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16798)

- [`audio\dsp\iirfiltsos_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10464)

  Copy object including all internal objects and state

  **Call shape [`iirfiltsos_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10464):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_rrrf_copy(input__q)
  ```

  **C implementation:** [iirfiltsos.proto.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-103)

  Source: [liquid.h:4068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4068) · [LMX adapter: audio.lm2:10458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10458) · [liquid.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4118) · [LMX adapter: audio.lm2:10458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10458)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cc0a5b69d097f2f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4118 (liquid_dsp: iirfiltsos_rrrf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4118) · [LMX adapter: audio.lm2:10458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10458)

- [`audio\dsp\iirfiltsos_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L30360)

  create 2nd-order infinite impulse response filter

  **Call shape [`iirfiltsos_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L30360):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_rrrf_create(input__b input__a)
  ```

  **C implementation:** [iirfiltsos.proto.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-57)

  Source: [liquid.h:4062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4062) · [LMX adapter: audio.lm2:30353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30353) · [liquid.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4118) · [LMX adapter: audio.lm2:30353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30353)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_df596f096cf070e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4118 (liquid_dsp: iirfiltsos_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4118) · [LMX adapter: audio.lm2:30353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-30353)

- [`audio\dsp\iirfiltsos_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10474)

  destroy iirfiltsos object, freeing all internal memory

  **Call shape [`iirfiltsos_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10474):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_rrrf_destroy(input__q)
  ```

  **C implementation:** [iirfiltsos.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-124)

  Source: [liquid.h:4079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4079) · [LMX adapter: audio.lm2:10468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10468) · [liquid.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4118) · [LMX adapter: audio.lm2:10468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10468)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_612427eb2f9af6c2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4118 (liquid_dsp: iirfiltsos_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4118) · [LMX adapter: audio.lm2:10468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10468)

- [`audio\dsp\iirfiltsos_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L16835)

  compute filter output

  **Call shape [`iirfiltsos_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L16835):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_rrrf_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirfiltsos.proto.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-175)

  Source: [liquid.h:4088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4088) · [LMX adapter: audio.lm2:16825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16825) · [liquid.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4118) · [LMX adapter: audio.lm2:16825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16825)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_46a5b54d11316a16).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4118 (liquid_dsp: iirfiltsos_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4118) · [LMX adapter: audio.lm2:16825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16825)

- [`audio\dsp\iirfiltsos_rrrf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L16843)

  compute filter output, direct-form I method

  **Call shape [`iirfiltsos_rrrf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L16843):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_rrrf_execute_df1(input__q input__x input__y)
  ```

  **C implementation:** [iirfiltsos.proto.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-188)

  Source: [liquid.h:4096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4096) · [LMX adapter: audio.lm2:16825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16825) · [liquid.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4118) · [LMX adapter: audio.lm2:16825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16825)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1fd470a31396f526).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4118 (liquid_dsp: iirfiltsos_rrrf_execute_df1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4118) · [LMX adapter: audio.lm2:16825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16825)

- [`audio\dsp\iirfiltsos_rrrf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L16851)

  compute filter output, direct-form II method

  **Call shape [`iirfiltsos_rrrf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L16851):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_rrrf_execute_df2(input__q input__x input__y)
  ```

  **C implementation:** [iirfiltsos.proto.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-232)

  Source: [liquid.h:4104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4104) · [LMX adapter: audio.lm2:16825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16825) · [liquid.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4118) · [LMX adapter: audio.lm2:16825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16825)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e509f1f28a0cf488).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4118 (liquid_dsp: iirfiltsos_rrrf_execute_df2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4118) · [LMX adapter: audio.lm2:16825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16825)

- [`audio\dsp\iirfiltsos_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L16820)

  compute and return group delay of filter object

  **Call shape [`iirfiltsos_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L16820):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_rrrf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [iirfiltsos.proto.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-267)

  Source: [liquid.h:4112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4112) · [LMX adapter: audio.lm2:16812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16812) · [liquid.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4118) · [LMX adapter: audio.lm2:16812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16812)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a221c7613609bc8a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4118 (liquid_dsp: iirfiltsos_rrrf_groupdelay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4118) · [LMX adapter: audio.lm2:16812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16812)

- [`audio\dsp\iirfiltsos_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L10480)

  print iirfiltsos object properties to stdout

  **Call shape [`iirfiltsos_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L10480):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_rrrf_print(input__q)
  ```

  **C implementation:** [iirfiltsos.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-135)

  Source: [liquid.h:4082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4082) · [LMX adapter: audio.lm2:10468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10468) · [liquid.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4118) · [LMX adapter: audio.lm2:10468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10468)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f64d11be41a7c085).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4118 (liquid_dsp: iirfiltsos_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4118) · [LMX adapter: audio.lm2:10468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10468)

- [`audio\dsp\iirfiltsos_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10486)

  clear/reset iirfiltsos object internals

  **Call shape [`iirfiltsos_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10486):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_rrrf_reset(input__q)
  ```

  **C implementation:** [iirfiltsos.proto.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-154)

  Source: [liquid.h:4085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4085) · [LMX adapter: audio.lm2:10468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10468) · [liquid.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4118) · [LMX adapter: audio.lm2:10468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10468)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b20b8ef1fe89ecf3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4118 (liquid_dsp: iirfiltsos_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4118) · [LMX adapter: audio.lm2:10468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10468)

- [`audio\dsp\iirfiltsos_rrrf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L16865)

  explicitly set 2nd-order IIR filter coefficients

  **Call shape [`iirfiltsos_rrrf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L16865):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_rrrf_set_coefficients(input__q input__b input__a)
  ```

  **C implementation:** [iirfiltsos.proto.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirfiltsos.proto.c&lang=en#line-78)

  Source: [liquid.h:4071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4071) · [LMX adapter: audio.lm2:16856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16856) · [liquid.h:4118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4118) · [LMX adapter: audio.lm2:16856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16856)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_53df9d715b13434a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4118 (liquid_dsp: iirfiltsos_rrrf_set_coefficients)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4118) · [LMX adapter: audio.lm2:16856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16856)

<a id="family-dsp-hilbert"></a>
### Hilbert transforms

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | Hilbert decimator: `2×_n` real input samples → `_n` complex outputs. Interpolator: `_n` complex inputs → `2×_n` real outputs. |
| `_ftype`, `_as`, `_ap` | FIR semi-length or IIR prototype type; attenuation/ripple are in dB. |

- [`audio\dsp\iirhilbf_c2r_execute`](../../docs/core_catalog/bindings/audio.lm2#L16895)

  Execute Hilbert transform (complex to real)

  **Call shape [`iirhilbf_c2r_execute`](../../docs/core_catalog/bindings/audio.lm2#L16895):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_c2r_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirhilb.proto.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=en#line-190)

  Source: [liquid.h:3744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3744) · [LMX adapter: audio.lm2:16885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16885) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:16885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16885)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bbc86634a5a64948).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3800 (liquid_dsp: iirhilbf_c2r_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:16885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16885)

- [`audio\dsp\iirhilbf_c2r_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L16961)

  Execute Hilbert transform (complex to real) on a block of samples

  **Call shape [`iirhilbf_c2r_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L16961):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_c2r_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [iirhilb.proto.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=en#line-226)

  Source: [liquid.h:3752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3752) · [LMX adapter: audio.lm2:16949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16949) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:16949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16949)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d47842fb32c8b4a5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3800 (liquid_dsp: iirhilbf_c2r_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:16949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16949)

- [`audio\dsp\iirhilbf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10509)

  Copy object including all internal objects and state

  **Call shape [`iirhilbf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10509):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_copy(input__q)
  ```

  <a id="worked-capi_06031fdb66c1548b"></a>
  **LMX example · `iirhilbf_copy`**

  Collect the inputs of `iirhilbf_copy` in one method description.

  ```lm2
  ReadIirhilbfCopy:
      audio\dsp\liquid_dsp\iirhilbf: _q
      return: audio\dsp\liquid_dsp\iirhilbf
      run:
          return: audio\dsp\liquid_dsp\iirhilbf_copy(_q)
  ```

  Calling `run` yields a `iirhilbf` value that another method of the same input type can receive.

  **C implementation:** [iirhilb.proto.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=en#line-81)

  Source: [liquid.h:3709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3709) · [LMX adapter: audio.lm2:10503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10503) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:10503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10503)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_06031fdb66c1548b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3800 (liquid_dsp: iirhilbf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:10503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10503)

- [`audio\dsp\iirhilbf_create`](../../docs/core_catalog/bindings/audio.lm2#L17969)

  Create a iirhilb object with a particular filter type, order, and desired pass- and stop-band attenuation.

  **Call shape [`iirhilbf_create`](../../docs/core_catalog/bindings/audio.lm2#L17969):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_create(input__ftype input__n input__ap input__as)
  ```

  **C implementation:** [iirhilb.proto.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=en#line-42)

  Source: [liquid.h:3698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3698) · [LMX adapter: audio.lm2:17958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17958) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:17958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17958)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_56b053aa2803171d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3800 (liquid_dsp: iirhilbf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:17958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17958)

- [`audio\dsp\iirhilbf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L33091)

  Create a default iirhilb object with a particular filter order.

  **Call shape [`iirhilbf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L33091):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_create_default(input__n)
  ```

  **C implementation:** [iirhilb.proto.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=en#line-69)

  Source: [liquid.h:3712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3712) · [LMX adapter: audio.lm2:33085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33085) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:33085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33085)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0f9e1651450232d2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3800 (liquid_dsp: iirhilbf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:33085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33085)

- [`audio\dsp\iirhilbf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L16918)

  Execute Hilbert transform decimator (real to complex)

  **Call shape [`iirhilbf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L16918):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_decim_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirhilb.proto.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=en#line-241)

  Source: [liquid.h:3762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3762) · [LMX adapter: audio.lm2:16908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16908) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:16908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16908)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_13686fc3217d9321).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3800 (liquid_dsp: iirhilbf_decim_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:16908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16908)

- [`audio\dsp\iirhilbf_decim_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L16935)

  Execute Hilbert transform decimator (real to complex) on a block of samples

  **Call shape [`iirhilbf_decim_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L16935):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_decim_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [iirhilb.proto.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=en#line-273)

  Source: [liquid.h:3770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3770) · [LMX adapter: audio.lm2:16923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16923) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:16923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16923)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ebb354da26f926ed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3800 (liquid_dsp: iirhilbf_decim_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:16923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16923)

- [`audio\dsp\iirhilbf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10519)

  Destroy finite impulse response Hilbert transform, freeing all internally-allocated memory and objects.

  **Call shape [`iirhilbf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10519):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_destroy(input__q)
  ```

  **C implementation:** [iirhilb.proto.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=en#line-99)

  Source: [liquid.h:3716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3716) · [LMX adapter: audio.lm2:10513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10513) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:10513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10513)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0148bb9754f390ab).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3800 (liquid_dsp: iirhilbf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:10513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10513)

- [`audio\dsp\iirhilbf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L16903)

  Execute Hilbert transform interpolator (real to complex)

  **Call shape [`iirhilbf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L16903):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_interp_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirhilb.proto.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=en#line-289)

  Source: [liquid.h:3781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3781) · [LMX adapter: audio.lm2:16885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16885) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:16885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16885)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eaaf6621cd9f57ff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3800 (liquid_dsp: iirhilbf_interp_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:16885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16885)

- [`audio\dsp\iirhilbf_interp_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L16970)

  Execute Hilbert transform interpolator (complex to real) on a block of samples

  **Call shape [`iirhilbf_interp_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L16970):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_interp_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [iirhilb.proto.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=en#line-321)

  Source: [liquid.h:3789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3789) · [LMX adapter: audio.lm2:16949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16949) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:16949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16949)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_431343c1135cae17).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3800 (liquid_dsp: iirhilbf_interp_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:16949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16949)

- [`audio\dsp\iirhilbf_print`](../../docs/core_catalog/bindings/audio.lm2#L10525)

  Print iirhilb object internals to stdout

  **Call shape [`iirhilbf_print`](../../docs/core_catalog/bindings/audio.lm2#L10525):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_print(input__q)
  ```

  **C implementation:** [iirhilb.proto.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=en#line-114)

  Source: [liquid.h:3720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3720) · [LMX adapter: audio.lm2:10513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10513) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:10513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10513)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_86d392ab90bbca34).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3800 (liquid_dsp: iirhilbf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:10513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10513)

- [`audio\dsp\iirhilbf_r2c_execute`](../../docs/core_catalog/bindings/audio.lm2#L16880)

  Execute Hilbert transform (real to complex)

  **Call shape [`iirhilbf_r2c_execute`](../../docs/core_catalog/bindings/audio.lm2#L16880):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_r2c_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirhilb.proto.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=en#line-138)

  Source: [liquid.h:3726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3726) · [LMX adapter: audio.lm2:16870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16870) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:16870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16870)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d93e5dc257ad87be).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3800 (liquid_dsp: iirhilbf_r2c_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:16870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16870)

- [`audio\dsp\iirhilbf_r2c_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L16944)

  Execute Hilbert transform (real to complex) on a block of samples

  **Call shape [`iirhilbf_r2c_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L16944):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_r2c_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [iirhilb.proto.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=en#line-175)

  Source: [liquid.h:3734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3734) · [LMX adapter: audio.lm2:16923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16923) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:16923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16923)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_92e5103f2b16e543).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3800 (liquid_dsp: iirhilbf_r2c_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:16923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16923)

- [`audio\dsp\iirhilbf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10531)

  Reset iirhilb object internal state

  **Call shape [`iirhilbf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10531):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_reset(input__q)
  ```

  **C implementation:** [iirhilb.proto.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirhilb.proto.c&lang=en#line-121)

  Source: [liquid.h:3723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3723) · [LMX adapter: audio.lm2:10513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10513) · [liquid.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:10513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10513)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5b5b21be41b7a071).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3800 (liquid_dsp: iirhilbf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3800) · [LMX adapter: audio.lm2:10513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10513)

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

- [`audio\dsp\iirinterp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10554)

  Copy object including all internal objects and state

  **Call shape [`iirinterp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10554):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_cccf_copy(input__q)
  ```

  <a id="worked-capi_b832d9d742c8849e"></a>
  **LMX example · `iirinterp_cccf_copy`**

  Collect the inputs of `iirinterp_cccf_copy` in one method description.

  ```lm2
  ReadIirinterpCccfCopy:
      audio\dsp\liquid_dsp\iirinterp_cccf: _q
      return: audio\dsp\liquid_dsp\iirinterp_cccf
      run:
          return: audio\dsp\liquid_dsp\iirinterp_cccf_copy(_q)
  ```

  Calling `run` yields a `iirinterp_cccf` value that another method of the same input type can receive.

  **C implementation:** [iirinterp.proto.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-115)

  Source: [liquid.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4482) · [LMX adapter: audio.lm2:10548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10548) · [liquid.h:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4529) · [LMX adapter: audio.lm2:10548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10548)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b832d9d742c8849e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4529 (liquid_dsp: iirinterp_cccf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4529) · [LMX adapter: audio.lm2:10548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10548)

- [`audio\dsp\iirinterp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L26996)

  Create infinite impulse response interpolator from external coefficients. Note that the number of feed-forward and feed-back coefficients do not need to be equal, but they do need to be non-zero. Furthermore, the first feed-back coefficient \(a_0\) cannot be equal to zero, otherwise the filter will be invalid as this value is factored out from all coefficients. For stability reasons the number of coefficients should reasonably not exceed about 8 for single-precision floating-point.

  **Call shape [`iirinterp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L26996):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_cccf_create(input__M input__b input__nb input__a input__na)
  ```

  **C implementation:** [iirinterp.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-45)

  Source: [liquid.h:4435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4435) · [LMX adapter: audio.lm2:26979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26979) · [liquid.h:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4529) · [LMX adapter: audio.lm2:26979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26979)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3b2fb7f3966b13e4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4529 (liquid_dsp: iirinterp_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4529) · [LMX adapter: audio.lm2:26979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26979)

- [`audio\dsp\iirinterp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L32547)

  Create interpolator object with default Butterworth prototype

  **Call shape [`iirinterp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L32547):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_cccf_create_default(input__M input__order)
  ```

  **C implementation:** [iirinterp.proto.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-69)

  Source: [liquid.h:4455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4455) · [LMX adapter: audio.lm2:32540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32540) · [liquid.h:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4529) · [LMX adapter: audio.lm2:32540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32540)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a756881d3259e3f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4529 (liquid_dsp: iirinterp_cccf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4529) · [LMX adapter: audio.lm2:32540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32540)

- [`audio\dsp\iirinterp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L26464)

  Create IIR interpolator from prototype

  **Call shape [`iirinterp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L26464):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_cccf_create_prototype(input__M input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  **C implementation:** [iirinterp.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-85)

  Source: [liquid.h:4461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4461) · [LMX adapter: audio.lm2:26445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26445) · [liquid.h:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4529) · [LMX adapter: audio.lm2:26445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26445)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cdaf7a2859bf96bb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4529 (liquid_dsp: iirinterp_cccf_create_prototype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4529) · [LMX adapter: audio.lm2:26445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26445)

- [`audio\dsp\iirinterp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10564)

  Destroy interpolator object and free internal memory

  **Call shape [`iirinterp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10564):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_cccf_destroy(input__q)
  ```

  **C implementation:** [iirinterp.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-131)

  Source: [liquid.h:4485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4485) · [LMX adapter: audio.lm2:10558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10558) · [liquid.h:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4529) · [LMX adapter: audio.lm2:10558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10558)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4374b2abdbd66b38).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4529 (liquid_dsp: iirinterp_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4529) · [LMX adapter: audio.lm2:10558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10558)

- [`audio\dsp\iirinterp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L16998)

  Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)

  **Call shape [`iirinterp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L16998):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_cccf_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirinterp.proto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-155)

  Source: [liquid.h:4494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4494) · [LMX adapter: audio.lm2:16988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16988) · [liquid.h:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4529) · [LMX adapter: audio.lm2:16988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16988)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_30a5a57e160e1db5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4529 (liquid_dsp: iirinterp_cccf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4529) · [LMX adapter: audio.lm2:16988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16988)

- [`audio\dsp\iirinterp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17015)

  Execute interpolation on block of input samples

  **Call shape [`iirinterp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17015):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_cccf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [iirinterp.proto.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-171)

  Source: [liquid.h:4503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4503) · [LMX adapter: audio.lm2:17003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17003) · [liquid.h:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4529) · [LMX adapter: audio.lm2:17003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17003)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_140f302dfb0e1077).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4529 (liquid_dsp: iirinterp_cccf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4529) · [LMX adapter: audio.lm2:17003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17003)

- [`audio\dsp\iirinterp_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L16983)

  Compute and return group delay of object

  **Call shape [`iirinterp_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L16983):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_cccf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [iirinterp.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-187)

  Source: [liquid.h:4513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4513) · [LMX adapter: audio.lm2:16975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16975) · [liquid.h:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4529) · [LMX adapter: audio.lm2:16975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16975)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a33249ad7ff16934).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4529 (liquid_dsp: iirinterp_cccf_groupdelay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4529) · [LMX adapter: audio.lm2:16975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-16975)

- [`audio\dsp\iirinterp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L10570)

  Print interpolator object internals to stdout

  **Call shape [`iirinterp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L10570):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_cccf_print(input__q)
  ```

  **C implementation:** [iirinterp.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-139)

  Source: [liquid.h:4488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4488) · [LMX adapter: audio.lm2:10558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10558) · [liquid.h:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4529) · [LMX adapter: audio.lm2:10558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10558)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e58def10e6c8a86c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4529 (liquid_dsp: iirinterp_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4529) · [LMX adapter: audio.lm2:10558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10558)

- [`audio\dsp\iirinterp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10576)

  Reset interpolator object

  **Call shape [`iirinterp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10576):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_cccf_reset(input__q)
  ```

  **C implementation:** [iirinterp.proto.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-146)

  Source: [liquid.h:4491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4491) · [LMX adapter: audio.lm2:10558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10558) · [liquid.h:4529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4529) · [LMX adapter: audio.lm2:10558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10558)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b4fa7cb3f75932ae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4529 (liquid_dsp: iirinterp_cccf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4529) · [LMX adapter: audio.lm2:10558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10558)

- [`audio\dsp\iirinterp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10599)

  Copy object including all internal objects and state

  **Call shape [`iirinterp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10599):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_crcf_copy(input__q)
  ```

  **C implementation:** [iirinterp.proto.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-115)

  Source: [liquid.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4482) · [LMX adapter: audio.lm2:10593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10593) · [liquid.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4524) · [LMX adapter: audio.lm2:10593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10593)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ec932455b6464e3f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4524 (liquid_dsp: iirinterp_crcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4524) · [LMX adapter: audio.lm2:10593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10593)

- [`audio\dsp\iirinterp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26767)

  Create infinite impulse response interpolator from external coefficients. Note that the number of feed-forward and feed-back coefficients do not need to be equal, but they do need to be non-zero. Furthermore, the first feed-back coefficient \(a_0\) cannot be equal to zero, otherwise the filter will be invalid as this value is factored out from all coefficients. For stability reasons the number of coefficients should reasonably not exceed about 8 for single-precision floating-point.

  **Call shape [`iirinterp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26767):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_crcf_create(input__M input__b input__nb input__a input__na)
  ```

  **C implementation:** [iirinterp.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-45)

  Source: [liquid.h:4435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4435) · [LMX adapter: audio.lm2:26750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26750) · [liquid.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4524) · [LMX adapter: audio.lm2:26750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26750)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9793eefb841489d2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4524 (liquid_dsp: iirinterp_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4524) · [LMX adapter: audio.lm2:26750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26750)

- [`audio\dsp\iirinterp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L32558)

  Create interpolator object with default Butterworth prototype

  **Call shape [`iirinterp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L32558):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_crcf_create_default(input__M input__order)
  ```

  **C implementation:** [iirinterp.proto.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-69)

  Source: [liquid.h:4455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4455) · [LMX adapter: audio.lm2:32551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32551) · [liquid.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4524) · [LMX adapter: audio.lm2:32551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32551)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e583350925eddc4d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4524 (liquid_dsp: iirinterp_crcf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4524) · [LMX adapter: audio.lm2:32551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32551)

- [`audio\dsp\iirinterp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L26487)

  Create IIR interpolator from prototype

  **Call shape [`iirinterp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L26487):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_crcf_create_prototype(input__M input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  **C implementation:** [iirinterp.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-85)

  Source: [liquid.h:4461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4461) · [LMX adapter: audio.lm2:26468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26468) · [liquid.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4524) · [LMX adapter: audio.lm2:26468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26468)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d6663cc2a424d91).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4524 (liquid_dsp: iirinterp_crcf_create_prototype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4524) · [LMX adapter: audio.lm2:26468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26468)

- [`audio\dsp\iirinterp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10609)

  Destroy interpolator object and free internal memory

  **Call shape [`iirinterp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10609):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_crcf_destroy(input__q)
  ```

  **C implementation:** [iirinterp.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-131)

  Source: [liquid.h:4485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4485) · [LMX adapter: audio.lm2:10603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10603) · [liquid.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4524) · [LMX adapter: audio.lm2:10603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10603)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bdca21278ea09bd1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4524 (liquid_dsp: iirinterp_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4524) · [LMX adapter: audio.lm2:10603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10603)

- [`audio\dsp\iirinterp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17043)

  Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)

  **Call shape [`iirinterp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17043):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_crcf_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirinterp.proto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-155)

  Source: [liquid.h:4494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4494) · [LMX adapter: audio.lm2:17033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17033) · [liquid.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4524) · [LMX adapter: audio.lm2:17033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17033)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_723d944c0614b79a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4524 (liquid_dsp: iirinterp_crcf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4524) · [LMX adapter: audio.lm2:17033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17033)

- [`audio\dsp\iirinterp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17060)

  Execute interpolation on block of input samples

  **Call shape [`iirinterp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17060):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_crcf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [iirinterp.proto.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-171)

  Source: [liquid.h:4503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4503) · [LMX adapter: audio.lm2:17048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17048) · [liquid.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4524) · [LMX adapter: audio.lm2:17048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17048)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_781885c46e2b9b8a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4524 (liquid_dsp: iirinterp_crcf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4524) · [LMX adapter: audio.lm2:17048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17048)

- [`audio\dsp\iirinterp_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17028)

  Compute and return group delay of object

  **Call shape [`iirinterp_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17028):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_crcf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [iirinterp.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-187)

  Source: [liquid.h:4513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4513) · [LMX adapter: audio.lm2:17020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17020) · [liquid.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4524) · [LMX adapter: audio.lm2:17020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17020)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d332240456ae23e2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4524 (liquid_dsp: iirinterp_crcf_groupdelay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4524) · [LMX adapter: audio.lm2:17020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17020)

- [`audio\dsp\iirinterp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L10615)

  Print interpolator object internals to stdout

  **Call shape [`iirinterp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L10615):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_crcf_print(input__q)
  ```

  **C implementation:** [iirinterp.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-139)

  Source: [liquid.h:4488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4488) · [LMX adapter: audio.lm2:10603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10603) · [liquid.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4524) · [LMX adapter: audio.lm2:10603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10603)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_97871099d92dbec7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4524 (liquid_dsp: iirinterp_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4524) · [LMX adapter: audio.lm2:10603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10603)

- [`audio\dsp\iirinterp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10621)

  Reset interpolator object

  **Call shape [`iirinterp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10621):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_crcf_reset(input__q)
  ```

  **C implementation:** [iirinterp.proto.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-146)

  Source: [liquid.h:4491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4491) · [LMX adapter: audio.lm2:10603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10603) · [liquid.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4524) · [LMX adapter: audio.lm2:10603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10603)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3ffb3685db6520de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4524 (liquid_dsp: iirinterp_crcf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4524) · [LMX adapter: audio.lm2:10603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10603)

- [`audio\dsp\iirinterp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10644)

  Copy object including all internal objects and state

  **Call shape [`iirinterp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L10644):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_rrrf_copy(input__q)
  ```

  **C implementation:** [iirinterp.proto.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-115)

  Source: [liquid.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4482) · [LMX adapter: audio.lm2:10638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10638) · [liquid.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4519) · [LMX adapter: audio.lm2:10638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10638)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_604977bb147f2ecf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4519 (liquid_dsp: iirinterp_rrrf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4519) · [LMX adapter: audio.lm2:10638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10638)

- [`audio\dsp\iirinterp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26788)

  Create infinite impulse response interpolator from external coefficients. Note that the number of feed-forward and feed-back coefficients do not need to be equal, but they do need to be non-zero. Furthermore, the first feed-back coefficient \(a_0\) cannot be equal to zero, otherwise the filter will be invalid as this value is factored out from all coefficients. For stability reasons the number of coefficients should reasonably not exceed about 8 for single-precision floating-point.

  **Call shape [`iirinterp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26788):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_rrrf_create(input__M input__b input__nb input__a input__na)
  ```

  **C implementation:** [iirinterp.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-45)

  Source: [liquid.h:4435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4435) · [LMX adapter: audio.lm2:26771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26771) · [liquid.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4519) · [LMX adapter: audio.lm2:26771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26771)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0cdfc5a18edfb57d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4519 (liquid_dsp: iirinterp_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4519) · [LMX adapter: audio.lm2:26771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26771)

- [`audio\dsp\iirinterp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L32569)

  Create interpolator object with default Butterworth prototype

  **Call shape [`iirinterp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L32569):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_rrrf_create_default(input__M input__order)
  ```

  **C implementation:** [iirinterp.proto.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-69)

  Source: [liquid.h:4455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4455) · [LMX adapter: audio.lm2:32562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32562) · [liquid.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4519) · [LMX adapter: audio.lm2:32562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32562)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_691eb069a440f3f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4519 (liquid_dsp: iirinterp_rrrf_create_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4519) · [LMX adapter: audio.lm2:32562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32562)

- [`audio\dsp\iirinterp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L26510)

  Create IIR interpolator from prototype

  **Call shape [`iirinterp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L26510):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_rrrf_create_prototype(input__M input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  **C implementation:** [iirinterp.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-85)

  Source: [liquid.h:4461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4461) · [LMX adapter: audio.lm2:26491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26491) · [liquid.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4519) · [LMX adapter: audio.lm2:26491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26491)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_71538ce751a1b8f4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4519 (liquid_dsp: iirinterp_rrrf_create_prototype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4519) · [LMX adapter: audio.lm2:26491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-26491)

- [`audio\dsp\iirinterp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10654)

  Destroy interpolator object and free internal memory

  **Call shape [`iirinterp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10654):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_rrrf_destroy(input__q)
  ```

  **C implementation:** [iirinterp.proto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-131)

  Source: [liquid.h:4485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4485) · [LMX adapter: audio.lm2:10648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10648) · [liquid.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4519) · [LMX adapter: audio.lm2:10648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10648)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_12245c799040fe02).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4519 (liquid_dsp: iirinterp_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4519) · [LMX adapter: audio.lm2:10648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10648)

- [`audio\dsp\iirinterp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17088)

  Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)

  **Call shape [`iirinterp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17088):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_rrrf_execute(input__q input__x input__y)
  ```

  **C implementation:** [iirinterp.proto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-155)

  Source: [liquid.h:4494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4494) · [LMX adapter: audio.lm2:17078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17078) · [liquid.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4519) · [LMX adapter: audio.lm2:17078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17078)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dd04a1b8c86e9d05).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4519 (liquid_dsp: iirinterp_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4519) · [LMX adapter: audio.lm2:17078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17078)

- [`audio\dsp\iirinterp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17105)

  Execute interpolation on block of input samples

  **Call shape [`iirinterp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17105):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [iirinterp.proto.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-171)

  Source: [liquid.h:4503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4503) · [LMX adapter: audio.lm2:17093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17093) · [liquid.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4519) · [LMX adapter: audio.lm2:17093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17093)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bd9f37ed3dceaf5a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4519 (liquid_dsp: iirinterp_rrrf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4519) · [LMX adapter: audio.lm2:17093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17093)

- [`audio\dsp\iirinterp_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17073)

  Compute and return group delay of object

  **Call shape [`iirinterp_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17073):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_rrrf_groupdelay(input__q input__fc)
  ```

  **C implementation:** [iirinterp.proto.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-187)

  Source: [liquid.h:4513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4513) · [LMX adapter: audio.lm2:17065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17065) · [liquid.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4519) · [LMX adapter: audio.lm2:17065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17065)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0691e72cc69a7942).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4519 (liquid_dsp: iirinterp_rrrf_groupdelay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4519) · [LMX adapter: audio.lm2:17065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17065)

- [`audio\dsp\iirinterp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L10660)

  Print interpolator object internals to stdout

  **Call shape [`iirinterp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L10660):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_rrrf_print(input__q)
  ```

  **C implementation:** [iirinterp.proto.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-139)

  Source: [liquid.h:4488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4488) · [LMX adapter: audio.lm2:10648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10648) · [liquid.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4519) · [LMX adapter: audio.lm2:10648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10648)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4639f9321fde3eaf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4519 (liquid_dsp: iirinterp_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4519) · [LMX adapter: audio.lm2:10648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10648)

- [`audio\dsp\iirinterp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10666)

  Reset interpolator object

  **Call shape [`iirinterp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L10666):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_rrrf_reset(input__q)
  ```

  **C implementation:** [iirinterp.proto.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fiirinterp.proto.c&lang=en#line-146)

  Source: [liquid.h:4491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4491) · [LMX adapter: audio.lm2:10648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10648) · [liquid.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4519) · [LMX adapter: audio.lm2:10648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10648)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_640bbc83219e6102).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Infinite impulse response](https://en.wikipedia.org/wiki/Infinite_impulse_response) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4519 (liquid_dsp: iirinterp_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4519) · [LMX adapter: audio.lm2:10648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-10648)

<a id="family-dsp-filter-analysis"></a>
### Filter characteristics

| Arguments | Meaning and use |
| --- | --- |
| `_h`, `_h_len` | Filter coefficients and their count. |
| `_g`, `_g_len`, `_lag` | Second filter and its length for correlation; `_lag` is a sample offset. |
| `_fc`, `_H`, `_nfft` | Normalized frequency, complex-response destination and FFT size for response evaluation. |
| `_rms`, `_max` | Output RMS and maximum values of the characteristic computed by the selected function. |

- [`audio\dsp\liquid_filter_autocorr`](../../docs/core_catalog/bindings/audio.lm2#L20984)

  liquid_filter_autocorr()

  **Call shape [`liquid_filter_autocorr`](../../docs/core_catalog/bindings/audio.lm2#L20984):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_filter_autocorr(input__h input__h_len input__lag)
  ```

  <a id="worked-capi_bb3d0c17aae3734f"></a>
  **LMX example · `liquid_filter_autocorr`**

  Measure how far the result of `liquid_filter_autocorr` lies from `reference`.

  ```lm2
  float:
      observed := audio\dsp\liquid_dsp\liquid_filter_autocorr(_h _h_len _lag)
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

  Source: [firdes.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-492) · [liquid.h:2879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2879) · [LMX adapter: audio.lm2:20974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20974)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bb3d0c17aae3734f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2886 (liquid_dsp: liquid_filter_autocorr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2886) · [LMX adapter: audio.lm2:20974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20974)

- [`audio\dsp\liquid_filter_crosscorr`](../../docs/core_catalog/bindings/audio.lm2#L21199)

  liquid_filter_crosscorr()

  **Call shape [`liquid_filter_crosscorr`](../../docs/core_catalog/bindings/audio.lm2#L21199):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_filter_crosscorr(input__h input__h_len input__g input__g_len input__lag)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Compute cross-correlation of two filters at a specific lag.

  liquid_filter_crosscorr()

  Compute cross-correlation of two filters at a specific lag.

  </details>

  **C implementation:** [firdes.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-531)

  Source: [firdes.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-522) · [liquid.h:2890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2890) · [LMX adapter: audio.lm2:21185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21185)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bc5bc098c9c19d9e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2899 (liquid_dsp: liquid_filter_crosscorr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2899) · [LMX adapter: audio.lm2:21185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21185)

- [`audio\dsp\liquid_filter_energy`](../../docs/core_catalog/bindings/audio.lm2#L20969)

  Compute relative out-of-band energy

  **Call shape [`liquid_filter_energy`](../../docs/core_catalog/bindings/audio.lm2#L20969):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_filter_energy(input__h input__h_len input__fc input__nfft)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Compute relative out-of-band energy

  </details>

  **C implementation:** [firdes.c:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-621)

  Source: [firdes.c:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-615) · [liquid.h:2921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2921) · [LMX adapter: audio.lm2:20957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20957)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c8364b87c175e8a7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2927 (liquid_dsp: liquid_filter_energy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2927) · [LMX adapter: audio.lm2:20957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20957)

- [`audio\dsp\liquid_filter_isi`](../../docs/core_catalog/bindings/audio.lm2#L21472)

  liquid_filter_isi()

  **Call shape [`liquid_filter_isi`](../../docs/core_catalog/bindings/audio.lm2#L21472):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_filter_isi(input__h input__k input__m input__rms input__max)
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

  Source: [firdes.c:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-575) · [liquid.h:2905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2905) · [LMX adapter: audio.lm2:21461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21461)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_530fbdcccb9f56fe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital filter](https://en.wikipedia.org/wiki/Digital_filter) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2915 (liquid_dsp: liquid_filter_isi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2915) · [LMX adapter: audio.lm2:21461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21461)

- [`audio\dsp\liquid_freqrespcf`](../../docs/core_catalog/bindings/audio.lm2#L22612)

  Get static frequency response from filter coefficients at particular frequency with complex coefficients

  **Call shape [`liquid_freqrespcf`](../../docs/core_catalog/bindings/audio.lm2#L22612):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_freqrespcf(input__h input__h_len input__fc input__H)
  ```

  **C implementation:** [firdes.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-702)

  Source: [liquid.h:2943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2943) · [LMX adapter: audio.lm2:22600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22600) · [liquid.h:2949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2949) · [LMX adapter: audio.lm2:22600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22600)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_16e5e76aae4d02ac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2949 (liquid_dsp: liquid_freqrespcf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2949) · [LMX adapter: audio.lm2:22600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22600)

- [`audio\dsp\liquid_freqrespf`](../../docs/core_catalog/bindings/audio.lm2#L20952)

  Get static frequency response from filter coefficients at particular frequency with real-valued coefficients

  **Call shape [`liquid_freqrespf`](../../docs/core_catalog/bindings/audio.lm2#L20952):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_freqrespf(input__h input__h_len input__fc input__H)
  ```

  **C implementation:** [firdes.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Ffirdes.c&lang=en#line-680)

  Source: [liquid.h:2932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2932) · [LMX adapter: audio.lm2:20940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20940) · [liquid.h:2938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2938) · [LMX adapter: audio.lm2:20940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20940)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6d6666447cca4f27).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:2938 (liquid_dsp: liquid_freqrespf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-2938) · [LMX adapter: audio.lm2:20940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20940)

- [`audio\dsp\liquid_levinson`](../../docs/core_catalog/bindings/audio.lm2#L21094)

  solve the Yule-Walker equations using Levinson-Durbin recursion for _symmetric_ autocorrelation

  **Call shape [`liquid_levinson`](../../docs/core_catalog/bindings/audio.lm2#L21094):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_levinson(input__r input__p input__a input__e)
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

  Source: [lpc.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Flpc.c&lang=en#line-69) · [liquid.h:3195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3195) · [LMX adapter: audio.lm2:21084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21084)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a6c9fe3fefa004f6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3204 (liquid_dsp: liquid_levinson)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3204) · [LMX adapter: audio.lm2:21084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21084)

- [`audio\dsp\liquid_lpc`](../../docs/core_catalog/bindings/audio.lm2#L21488)

  linear prediction

  **Call shape [`liquid_lpc`](../../docs/core_catalog/bindings/audio.lm2#L21488):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lpc(input__x input__n input__p input__a input__g)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  compute the linear prediction coefficients for an input signal _x
  _e      :   prediction error variance, [size: _p+1 x 1]

  compute the linear prediction coefficients for an input signal _x
  _e      :   prediction error variance [size: _p+1 x 1]

  </details>

  **C implementation:** [lpc.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Flpc.c&lang=en#line-39)

  Source: [lpc.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Flpc.c&lang=en#line-34) · [liquid.h:3179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3179) · [LMX adapter: audio.lm2:21476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21476)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f02b66c8a16d644b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:3189 (liquid_dsp: liquid_lpc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-3189) · [LMX adapter: audio.lm2:21476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21476)

<a id="family-dsp-ordfilt"></a>
### Order statistics

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_n`, `_k`, `_m` | Window length and selected rank; the constructor specifies a window of `_n` or `2×_m+1`. |
| `_x`, `_y`, `_n` | Input `_x` and output `_y` samples; block forms process `_n` elements. |

- [`audio\dsp\ordfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29456)

  Copy object including all internal objects and state

  **Call shape [`ordfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L29456):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_copy(input__q)
  ```

  <a id="worked-capi_b6d2ad944d6ef065"></a>
  **LMX example · `ordfilt_rrrf_copy`**

  Collect the inputs of `ordfilt_rrrf_copy` in one method description.

  ```lm2
  ReadOrdfiltRrrfCopy:
      audio\dsp\liquid_dsp\ordfilt_rrrf: _q
      return: audio\dsp\liquid_dsp\ordfilt_rrrf
      run:
          return: audio\dsp\liquid_dsp\ordfilt_rrrf_copy(_q)
  ```

  Calling `run` yields a `ordfilt_rrrf` value that another method of the same input type can receive.

  **C implementation:** [ordfilt.proto.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=en#line-100)

  Source: [liquid.h:5687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5687) · [LMX adapter: audio.lm2:29450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29450) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:29450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29450)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b6d2ad944d6ef065).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5738 (liquid_dsp: ordfilt_rrrf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:29450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29450)

- [`audio\dsp\ordfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L33041)

  Create a order-statistic filter (ordfilt) object by specifying the buffer size and appropriate sample index of order statistic.

  **Call shape [`ordfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L33041):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_create(input__n input__k)
  ```

  **C implementation:** [ordfilt.proto.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=en#line-66)

  Source: [liquid.h:5676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5676) · [LMX adapter: audio.lm2:33033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33033) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:33033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33033)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e63ea472b822ee87).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5738 (liquid_dsp: ordfilt_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:33033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33033)

- [`audio\dsp\ordfilt_rrrf_create_medfilt`](../../docs/core_catalog/bindings/audio.lm2#L32952)

  Create a median filter by specifying buffer semi-length.

  **Call shape [`ordfilt_rrrf_create_medfilt`](../../docs/core_catalog/bindings/audio.lm2#L32952):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_create_medfilt(input__m)
  ```

  **C implementation:** [ordfilt.proto.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=en#line-94)

  Source: [liquid.h:5683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5683) · [LMX adapter: audio.lm2:32946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32946) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:32946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32946)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d92ffab98b3a9b0f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5738 (liquid_dsp: ordfilt_rrrf_create_medfilt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:32946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-32946)

- [`audio\dsp\ordfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29466)

  Destroy filter object and free all internal memory

  **Call shape [`ordfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L29466):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_destroy(input__q)
  ```

  **C implementation:** [ordfilt.proto.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=en#line-124)

  Source: [liquid.h:5690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5690) · [LMX adapter: audio.lm2:29460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29460) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:29460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29460)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_99b54beec7d06f1b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5738 (liquid_dsp: ordfilt_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:29460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29460)

- [`audio\dsp\ordfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L19201)

  Execute on the filter's internal buffer

  **Call shape [`ordfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L19201):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_execute(input__q input__y)
  ```

  **C implementation:** [ordfilt.proto.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=en#line-183)

  Source: [liquid.h:5713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5713) · [LMX adapter: audio.lm2:19193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19193) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:19193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19193)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3295943aae9b33bc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5738 (liquid_dsp: ordfilt_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:19193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19193)

- [`audio\dsp\ordfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L19234)

  Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`ordfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L19234):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  **C implementation:** [ordfilt.proto.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=en#line-222)

  Source: [liquid.h:5727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5727) · [LMX adapter: audio.lm2:19221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19221) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:19221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19221)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2726d7cbb51a2897).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5738 (liquid_dsp: ordfilt_rrrf_execute_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:19221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19221)

- [`audio\dsp\ordfilt_rrrf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L19188)

  Execute filter on one sample, equivalent to push() and execute()

  **Call shape [`ordfilt_rrrf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L19188):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_execute_one(input__q input__x input__y)
  ```

  **C implementation:** [ordfilt.proto.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=en#line-208)

  Source: [liquid.h:5719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5719) · [LMX adapter: audio.lm2:19178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19178) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:19178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19178)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8f3b2709397e6fef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5738 (liquid_dsp: ordfilt_rrrf_execute_one)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:19178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19178)

- [`audio\dsp\ordfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L29472)

  Print filter object information to stdout

  **Call shape [`ordfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L29472):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_print(input__q)
  ```

  **C implementation:** [ordfilt.proto.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=en#line-146)

  Source: [liquid.h:5696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5696) · [LMX adapter: audio.lm2:29460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29460) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:29460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29460)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c9edd97f126cf422).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5738 (liquid_dsp: ordfilt_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:29460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29460)

- [`audio\dsp\ordfilt_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L19173)

  Push sample into filter object's internal buffer

  **Call shape [`ordfilt_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L19173):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_push(input__q input__x)
  ```

  **C implementation:** [ordfilt.proto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=en#line-155)

  Source: [liquid.h:5699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5699) · [LMX adapter: audio.lm2:19165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19165) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:19165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19165)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2e334bd17d4312a8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5738 (liquid_dsp: ordfilt_rrrf_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:19165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19165)

- [`audio\dsp\ordfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29478)

  Reset filter object's internal buffer

  **Call shape [`ordfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L29478):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_reset(input__q)
  ```

  **C implementation:** [ordfilt.proto.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=en#line-136)

  Source: [liquid.h:5693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5693) · [LMX adapter: audio.lm2:29460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29460) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:29460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29460)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b437fcc5cdbf9753).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5738 (liquid_dsp: ordfilt_rrrf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:29460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-29460)

- [`audio\dsp\ordfilt_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L19216)

  Write block of samples into object's internal buffer

  **Call shape [`ordfilt_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L19216):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_write(input__q input__x input__n)
  ```

  **C implementation:** [ordfilt.proto.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fordfilt.proto.c&lang=en#line-169)

  Source: [liquid.h:5705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5705) · [LMX adapter: audio.lm2:19206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19206) · [liquid.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:19206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19206)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3523466aba4fbc7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:5738 (liquid_dsp: ordfilt_rrrf_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-5738) · [LMX adapter: audio.lm2:19206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19206)

<a id="family-dsp-resamp2"></a>
### Factor-of-two rate changes

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y0`, `_y1` | Two input samples `_x` and the bank’s low-pass `_y0` and high-pass `_y1` outputs. |

- [`audio\dsp\resamp2_cccf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L23622)

  Execute resampler as half-band filter for a single input sample \(x\) where \(y_0\) is the output of the effective low-pass filter, and \(y_1\) is the output of the effective high-pass filter.

  **Call shape [`resamp2_cccf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L23622):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_cccf_filter_execute(input__q input__x input__y0 input__y1)
  ```

  <a id="worked-capi_5fa3003f71bfeae4"></a>
  **LMX example · `resamp2_cccf_filter_execute`**

  Compare the result of `resamp2_cccf_filter_execute` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := audio\dsp\liquid_dsp\resamp2_cccf_filter_execute(_q _x _y0 _y1)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [resamp2.proto.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-250)

  Source: [liquid.h:4815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4815) · [LMX adapter: audio.lm2:23610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23610) · [liquid.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:23610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23610)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5fa3003f71bfeae4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4876 (liquid_dsp: resamp2_cccf_filter_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4876) · [LMX adapter: audio.lm2:23610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23610)

- [`audio\dsp\resamp2_crcf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L23729)

  Execute resampler as half-band filter for a single input sample \(x\) where \(y_0\) is the output of the effective low-pass filter, and \(y_1\) is the output of the effective high-pass filter.

  **Call shape [`resamp2_crcf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L23729):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_crcf_filter_execute(input__q input__x input__y0 input__y1)
  ```

  **C implementation:** [resamp2.proto.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-250)

  Source: [liquid.h:4815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4815) · [LMX adapter: audio.lm2:23717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23717) · [liquid.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:23717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23717)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_57460425a7c8ca2b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4871 (liquid_dsp: resamp2_crcf_filter_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4871) · [LMX adapter: audio.lm2:23717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23717)

- [`audio\dsp\resamp2_rrrf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L23836)

  Execute resampler as half-band filter for a single input sample \(x\) where \(y_0\) is the output of the effective low-pass filter, and \(y_1\) is the output of the effective high-pass filter.

  **Call shape [`resamp2_rrrf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L23836):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_rrrf_filter_execute(input__q input__x input__y0 input__y1)
  ```

  **C implementation:** [resamp2.proto.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Ffilter%2Fsrc%2Fresamp2.proto.c&lang=en#line-250)

  Source: [liquid.h:4815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4815) · [LMX adapter: audio.lm2:23824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23824) · [liquid.h:4866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:23824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23824)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4e7e437a0ab37ed2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sample-rate conversion](https://en.wikipedia.org/wiki/Sample-rate_conversion) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:4866 (liquid_dsp: resamp2_rrrf_filter_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-4866) · [LMX adapter: audio.lm2:23824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23824)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
