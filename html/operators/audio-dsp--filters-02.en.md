# Filters — 2

Filters — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

An IIR filter uses feedback and retains internal state. SOS variants represent it as a cascade of second-order sections; order-statistic filters select a result from a sample window. Prepare an object once for successive processing of a stream.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L3835) | Streaming filters, modulation, resampling and signal-processing primitives. |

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

- [`audio\dsp\iirdecim_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7259)

  Copy object including all internal objects and state

  **Call shape [`iirdecim_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7259):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_cccf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4704](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4704) · [liquid.h:4750](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4750)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f951827394502537).

- [`audio\dsp\iirdecim_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L28215)

  Create infinite impulse response decimator from external coefficients. Note that the number of feed-forward and feed-back coefficients do not need to be equal, but they do need to be non-zero. Furthermore, the first feed-back coefficient \(a_0\) cannot be equal to zero, otherwise the filter will be invalid as this value is factored out from all coefficients. For stability reasons the number of coefficients should reasonably not exceed about 8 for single-precision floating-point.

  **Call shape [`iirdecim_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L28215):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_cccf_create(input__M input__b input__nb input__a input__na)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4657](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4657) · [liquid.h:4750](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4750)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0d0772737af82254).

- [`audio\dsp\iirdecim_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L29797)

  Create decimator object with default Butterworth prototype

  **Call shape [`iirdecim_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L29797):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_cccf_create_default(input__M input__order)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4677](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4677) · [liquid.h:4750](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4750)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ec41918f1e88f498).

- [`audio\dsp\iirdecim_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L27187)

  Create IIR decimator from prototype

  **Call shape [`iirdecim_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L27187):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_cccf_create_prototype(input__M input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4683](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4683) · [liquid.h:4750](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4750)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ead4581a7806ead8).

- [`audio\dsp\iirdecim_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7269)

  Destroy decimator object and free internal memory

  **Call shape [`iirdecim_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7269):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_cccf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4707](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4707) · [liquid.h:4750](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4750)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_184e465fd2afb17e).

- [`audio\dsp\iirdecim_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17057)

  Execute decimator on _M input samples

  **Call shape [`iirdecim_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17057):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_cccf_execute(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4716](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4716) · [liquid.h:4750](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4750)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f4b8b1a51f239353).

- [`audio\dsp\iirdecim_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17074)

  Execute decimator on block of _n*_M input samples

  **Call shape [`iirdecim_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17074):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_cccf_execute_block(input__q input__x input__n input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4724](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4724) · [liquid.h:4750](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4750)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_50a3c8ab8e5e21d3).

- [`audio\dsp\iirdecim_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17042)

  Compute and return group delay of object

  **Call shape [`iirdecim_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17042):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_cccf_groupdelay(input__q input__fc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4734](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4734) · [liquid.h:4750](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4750)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_75589827200d679b).

- [`audio\dsp\iirdecim_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7275)

  Print decimator object internals

  **Call shape [`iirdecim_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7275):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_cccf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4710](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4710) · [liquid.h:4750](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4750)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_35416d1127c0cc83).

- [`audio\dsp\iirdecim_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7281)

  Reset decimator object

  **Call shape [`iirdecim_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7281):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_cccf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4713](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4713) · [liquid.h:4750](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4750)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_99141d900c87ef16).

- [`audio\dsp\iirdecim_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7292)

  Copy object including all internal objects and state

  **Call shape [`iirdecim_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7292):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_crcf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4704](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4704) · [liquid.h:4745](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4745)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aec6f13b9db4b728).

- [`audio\dsp\iirdecim_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L28471)

  Create infinite impulse response decimator from external coefficients. Note that the number of feed-forward and feed-back coefficients do not need to be equal, but they do need to be non-zero. Furthermore, the first feed-back coefficient \(a_0\) cannot be equal to zero, otherwise the filter will be invalid as this value is factored out from all coefficients. For stability reasons the number of coefficients should reasonably not exceed about 8 for single-precision floating-point.

  **Call shape [`iirdecim_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L28471):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_crcf_create(input__M input__b input__nb input__a input__na)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4657](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4657) · [liquid.h:4745](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4745)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_94d93cf139439260).

- [`audio\dsp\iirdecim_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L29809)

  Create decimator object with default Butterworth prototype

  **Call shape [`iirdecim_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L29809):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_crcf_create_default(input__M input__order)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4677](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4677) · [liquid.h:4745](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4745)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2301fa36b7b77765).

- [`audio\dsp\iirdecim_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L27213)

  Create IIR decimator from prototype

  **Call shape [`iirdecim_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L27213):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_crcf_create_prototype(input__M input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4683](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4683) · [liquid.h:4745](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4745)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0c9fcfc89d8415d).

- [`audio\dsp\iirdecim_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7302)

  Destroy decimator object and free internal memory

  **Call shape [`iirdecim_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7302):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_crcf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4707](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4707) · [liquid.h:4745](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4745)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2dd7368f7fbcf799).

- [`audio\dsp\iirdecim_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17102)

  Execute decimator on _M input samples

  **Call shape [`iirdecim_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17102):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_crcf_execute(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4716](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4716) · [liquid.h:4745](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4745)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2da1f1a086111c60).

- [`audio\dsp\iirdecim_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17119)

  Execute decimator on block of _n*_M input samples

  **Call shape [`iirdecim_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17119):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_crcf_execute_block(input__q input__x input__n input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4724](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4724) · [liquid.h:4745](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4745)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8d5dc8833e3c50c3).

- [`audio\dsp\iirdecim_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17087)

  Compute and return group delay of object

  **Call shape [`iirdecim_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17087):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_crcf_groupdelay(input__q input__fc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4734](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4734) · [liquid.h:4745](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4745)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4cb0d2ae4522a265).

- [`audio\dsp\iirdecim_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7308)

  Print decimator object internals

  **Call shape [`iirdecim_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7308):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_crcf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4710](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4710) · [liquid.h:4745](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4745)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6730cd7820fc7297).

- [`audio\dsp\iirdecim_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7314)

  Reset decimator object

  **Call shape [`iirdecim_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7314):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_crcf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4713](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4713) · [liquid.h:4745](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4745)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_491ff575ab335059).

- [`audio\dsp\iirdecim_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7325)

  Copy object including all internal objects and state

  **Call shape [`iirdecim_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7325):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_rrrf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4704](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4704) · [liquid.h:4740](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4740)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_65c0b428e5056b2e).

- [`audio\dsp\iirdecim_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L28492)

  Create infinite impulse response decimator from external coefficients. Note that the number of feed-forward and feed-back coefficients do not need to be equal, but they do need to be non-zero. Furthermore, the first feed-back coefficient \(a_0\) cannot be equal to zero, otherwise the filter will be invalid as this value is factored out from all coefficients. For stability reasons the number of coefficients should reasonably not exceed about 8 for single-precision floating-point.

  **Call shape [`iirdecim_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L28492):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_rrrf_create(input__M input__b input__nb input__a input__na)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4657](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4657) · [liquid.h:4740](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4740)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_39a1032aae981347).

- [`audio\dsp\iirdecim_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L29821)

  Create decimator object with default Butterworth prototype

  **Call shape [`iirdecim_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L29821):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_rrrf_create_default(input__M input__order)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4677](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4677) · [liquid.h:4740](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4740)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d384a5881b24bd97).

- [`audio\dsp\iirdecim_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L27239)

  Create IIR decimator from prototype

  **Call shape [`iirdecim_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L27239):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_rrrf_create_prototype(input__M input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4683](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4683) · [liquid.h:4740](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4740)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a4b9e6947a2ca7f4).

- [`audio\dsp\iirdecim_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7335)

  Destroy decimator object and free internal memory

  **Call shape [`iirdecim_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7335):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_rrrf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4707](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4707) · [liquid.h:4740](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4740)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a6ec964eb0fe8c82).

- [`audio\dsp\iirdecim_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17147)

  Execute decimator on _M input samples

  **Call shape [`iirdecim_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17147):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_rrrf_execute(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4716](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4716) · [liquid.h:4740](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4740)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c1aaced5cf8586ce).

- [`audio\dsp\iirdecim_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17164)

  Execute decimator on block of _n*_M input samples

  **Call shape [`iirdecim_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17164):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4724](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4724) · [liquid.h:4740](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4740)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9385b807a84d862c).

- [`audio\dsp\iirdecim_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17132)

  Compute and return group delay of object

  **Call shape [`iirdecim_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17132):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_rrrf_groupdelay(input__q input__fc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4734](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4734) · [liquid.h:4740](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4740)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_92e04c2b85da27f9).

- [`audio\dsp\iirdecim_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7341)

  Print decimator object internals

  **Call shape [`iirdecim_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7341):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_rrrf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4710](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4710) · [liquid.h:4740](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4740)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b13eb93c5a3ce2ef).

- [`audio\dsp\iirdecim_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7347)

  Reset decimator object

  **Call shape [`iirdecim_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7347):**

  ```lm2
  audio\dsp\liquid_dsp\iirdecim_rrrf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4713](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4713) · [liquid.h:4740](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4740)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ad6553d58e3b6ec1).

<a id="family-dsp-design"></a>
### Filter coefficients and prototypes

| Arguments | Meaning and use |
| --- | --- |
| `_h`, `_k`, `_m`, `_beta`, `_dt` | Pulse-filter coefficients; `_k` is samples per symbol, `_m` delay in symbols, `_beta` roll-off and `_dt` fractional offset. |
| `_b`, `_a`, `_n` | Numerator/denominator coefficients and filter order. |
| `_zd`, `_pd`, `_kd`, `_zdt`, `_pdt` | Digital zeros, poles and gain before/after prototype transformation. |
| `_fc`, `_f0`, `_as`, `_ap` | Frequency/bandwidth are normalized to sample rate; attenuation `_as`/`_As` and passband ripple `_ap` are in dB. |
| `_w`, `_zeta`, `_K` | Frequency, damping ratio and gain for PLL-loop design. |

- [`audio\dsp\iirdes_dzpk2sosf`](../../docs/core_catalog/bindings/audio.lm2#L24358)

  convert discrete z/p/k form to second-order sections where r = _n%2, L = (_n-r)/2

  **Call shape [`iirdes_dzpk2sosf`](../../docs/core_catalog/bindings/audio.lm2#L24358):**

  ```lm2
  audio\dsp\liquid_dsp\iirdes_dzpk2sosf(input__zd input__pd input__n input__kd input__b input__a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3122](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3122) · [liquid.h:3130](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3130)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c91a32cf67c3a4ba).

- [`audio\dsp\iirdes_dzpk2tff`](../../docs/core_catalog/bindings/audio.lm2#L24369)

  convert discrete z/p/k form to transfer function

  **Call shape [`iirdes_dzpk2tff`](../../docs/core_catalog/bindings/audio.lm2#L24369):**

  ```lm2
  audio\dsp\liquid_dsp\iirdes_dzpk2tff(input__zd input__pd input__n input__kd input__b input__a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3108](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3108) · [liquid.h:3115](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3115)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6e19cdb17c0ca886).

- [`audio\dsp\iirdes_dzpk_lp2bp`](../../docs/core_catalog/bindings/audio.lm2#L24409)

  digital z/p/k low-pass to band-pass

  **Call shape [`iirdes_dzpk_lp2bp`](../../docs/core_catalog/bindings/audio.lm2#L24409):**

  ```lm2
  audio\dsp\liquid_dsp\iirdes_dzpk_lp2bp(input__zd input__pd input__n input__f0 input__zdt input__pdt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [iirdes.c:539](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/iirdes.c#L539) · [liquid.h:3094](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3094)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9ec41cdfc1ae417d).

- [`audio\dsp\iirdes_dzpk_lp2hp`](../../docs/core_catalog/bindings/audio.lm2#L24514)

  digital z/p/k low-pass to high-pass

  **Call shape [`iirdes_dzpk_lp2hp`](../../docs/core_catalog/bindings/audio.lm2#L24514):**

  ```lm2
  audio\dsp\liquid_dsp\iirdes_dzpk_lp2hp(input__zd input__pd input__n input__zdt input__pdt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [iirdes.c:518](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/iirdes.c#L518) · [liquid.h:3082](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3082)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e0507fc001c40d8b).

- [`audio\dsp\iirdes_freqprewarp`](../../docs/core_catalog/bindings/audio.lm2#L18011)

  compute frequency pre-warping factor

  **Call shape [`iirdes_freqprewarp`](../../docs/core_catalog/bindings/audio.lm2#L18011):**

  ```lm2
  audio\dsp\liquid_dsp\iirdes_freqprewarp(input__btype input__fc input__f0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [iirdes.c:183](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/iirdes.c#L183) · [liquid.h:3030](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3030)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8ebe600ae186a43e).

- [`audio\dsp\iirdes_isstable`](../../docs/core_catalog/bindings/audio.lm2#L26118)

  checks stability of iir filter

  **Call shape [`iirdes_isstable`](../../docs/core_catalog/bindings/audio.lm2#L26118):**

  ```lm2
  audio\dsp\liquid_dsp\iirdes_isstable(input__b input__a input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [iirdes.c:765](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/iirdes.c#L765) · [liquid.h:3171](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3171)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bff475880c477dad).

- [`audio\dsp\iirdes_pll_active_PI`](../../docs/core_catalog/bindings/audio.lm2#L22734)

  design 2nd-order IIR filter (active PI) 1 + t2 * s F(s) = ------------ t1 * s

  **Call shape [`iirdes_pll_active_PI`](../../docs/core_catalog/bindings/audio.lm2#L22734):**

  ```lm2
  audio\dsp\liquid_dsp\iirdes_pll_active_PI(input__w input__zeta input__K input__b input__a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [iirdes.pll.c:77](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/iirdes.pll.c#L77) · [liquid.h:3155](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3155)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_aaa7fd3b0520dc24).

- [`audio\dsp\iirdes_pll_active_lag`](../../docs/core_catalog/bindings/audio.lm2#L22744)

  additional IIR filter design templates

  **Call shape [`iirdes_pll_active_lag`](../../docs/core_catalog/bindings/audio.lm2#L22744):**

  ```lm2
  audio\dsp\liquid_dsp\iirdes_pll_active_lag(input__w input__zeta input__K input__b input__a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [iirdes.pll.c:36](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/iirdes.pll.c#L36) · [liquid.h:3137](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3137)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ba1079866259537c).

- [`audio\dsp\liquid_firdes_arkaiser`](../../docs/core_catalog/bindings/audio.lm2#L28910)

  Design (approximate) root-Nyquist Kaiser filter

  **Call shape [`liquid_firdes_arkaiser`](../../docs/core_catalog/bindings/audio.lm2#L28910):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_arkaiser(input__k input__m input__beta input__dt input__h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [rkaiser.c:68](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/rkaiser.c#L68) · [liquid.h:2836](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2836)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0015becbddabcf01).

- [`audio\dsp\liquid_firdes_doppler`](../../docs/core_catalog/bindings/audio.lm2#L27750)

  Design FIR doppler filter

  **Call shape [`liquid_firdes_doppler`](../../docs/core_catalog/bindings/audio.lm2#L27750):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_doppler(input__n input__fd input__K input__theta input__h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [firdes.c:454](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdes.c#L454) · [liquid.h:2805](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2805)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_430fd4734ea9b9a7).

- [`audio\dsp\liquid_firdes_farcsech`](../../docs/core_catalog/bindings/audio.lm2#L28920)

  Design flipped arc-hyperbolic secant Nyquist/root-Nyquist filters

  **Call shape [`liquid_firdes_farcsech`](../../docs/core_catalog/bindings/audio.lm2#L28920):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_farcsech(input__k input__m input__beta input__dt input__h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fnyquist.c:254](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/fnyquist.c#L254) · [liquid.h:2854](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2854)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bb80220de0b7c500).

- [`audio\dsp\liquid_firdes_fexp`](../../docs/core_catalog/bindings/audio.lm2#L28930)

  Design flipped exponential Nyquist/root-Nyquist filters

  **Call shape [`liquid_firdes_fexp`](../../docs/core_catalog/bindings/audio.lm2#L28930):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_fexp(input__k input__m input__beta input__dt input__h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fnyquist.c:100](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/fnyquist.c#L100) · [liquid.h:2846](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2846)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f62e6bf6ab77ef09).

- [`audio\dsp\liquid_firdes_fsech`](../../docs/core_catalog/bindings/audio.lm2#L28940)

  Design flipped hyperbolic secant Nyquist/root-Nyquist filters

  **Call shape [`liquid_firdes_fsech`](../../docs/core_catalog/bindings/audio.lm2#L28940):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_fsech(input__k input__m input__beta input__dt input__h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fnyquist.c:177](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/fnyquist.c#L177) · [liquid.h:2850](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2850)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c4c0bc94f155402e).

- [`audio\dsp\liquid_firdes_gmskrx`](../../docs/core_catalog/bindings/audio.lm2#L28950)

  Design GMSK receive filter

  **Call shape [`liquid_firdes_gmskrx`](../../docs/core_catalog/bindings/audio.lm2#L28950):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_gmskrx(input__k input__m input__beta input__dt input__h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gmsk.c:80](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/gmsk.c#L80) · [liquid.h:2844](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2844)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9a62f9d1f507ba65).

- [`audio\dsp\liquid_firdes_gmsktx`](../../docs/core_catalog/bindings/audio.lm2#L28960)

  Design GMSK transmit and receive filters

  **Call shape [`liquid_firdes_gmsktx`](../../docs/core_catalog/bindings/audio.lm2#L28960):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_gmsktx(input__k input__m input__beta input__dt input__h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gmsk.c:34](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/gmsk.c#L34) · [liquid.h:2842](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2842)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_29a82d61c31d8c32).

- [`audio\dsp\liquid_firdes_hM3`](../../docs/core_catalog/bindings/audio.lm2#L28970)

  Design root-Nyquist harris-Moerder filter

  **Call shape [`liquid_firdes_hM3`](../../docs/core_catalog/bindings/audio.lm2#L28970):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_hM3(input__k input__m input__beta input__dt input__h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [hM3.c:41](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/hM3.c#L41) · [liquid.h:2839](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2839)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e1d29d2c16f16363).

- [`audio\dsp\liquid_firdes_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27732)

  Design FIR using Kaiser window

  **Call shape [`liquid_firdes_kaiser`](../../docs/core_catalog/bindings/audio.lm2#L27732):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_kaiser(input__n input__fc input__as input__mu input__h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [firdes.c:303](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdes.c#L303) · [liquid.h:2783](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2783)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7718a7c4d3756d1a).

- [`audio\dsp\liquid_firdes_notch`](../../docs/core_catalog/bindings/audio.lm2#L27787)

  Design finite impulse response notch filter

  **Call shape [`liquid_firdes_notch`](../../docs/core_catalog/bindings/audio.lm2#L27787):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_notch(input__m input__f0 input__as input__h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [firdes.c:348](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdes.c#L348) · [liquid.h:2795](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2795)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d6ff549c2fadf57f).

- [`audio\dsp\liquid_firdes_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17969)

  Design (root-)Nyquist filter from prototype

  **Call shape [`liquid_firdes_prototype`](../../docs/core_catalog/bindings/audio.lm2#L17969):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_prototype(input__type input__k input__m input__beta input__dt input__h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [firdes.c:396](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdes.c#L396) · [liquid.h:2607](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2607)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1f4d171844c3cdcf).

- [`audio\dsp\liquid_firdes_rcos`](../../docs/core_catalog/bindings/audio.lm2#L28980)

  Design Nyquist raised-cosine filter

  **Call shape [`liquid_firdes_rcos`](../../docs/core_catalog/bindings/audio.lm2#L28980):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_rcos(input__k input__m input__beta input__dt input__h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [rcos.c:33](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/rcos.c#L33) · [liquid.h:2818](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2818)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fecc6f1a6d309eb2).

- [`audio\dsp\liquid_firdes_rfarcsech`](../../docs/core_catalog/bindings/audio.lm2#L28990)

  Design farcsech square-root Nyquist filter

  **Call shape [`liquid_firdes_rfarcsech`](../../docs/core_catalog/bindings/audio.lm2#L28990):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_rfarcsech(input__k input__m input__beta input__dt input__h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fnyquist.c:270](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/fnyquist.c#L270) · [liquid.h:2856](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2856)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_54dc891aa32d13f3).

- [`audio\dsp\liquid_firdes_rfexp`](../../docs/core_catalog/bindings/audio.lm2#L29000)

  Design fexp square-root Nyquist filter

  **Call shape [`liquid_firdes_rfexp`](../../docs/core_catalog/bindings/audio.lm2#L29000):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_rfexp(input__k input__m input__beta input__dt input__h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fnyquist.c:116](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/fnyquist.c#L116) · [liquid.h:2848](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2848)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8e3cfe2538de6f0c).

- [`audio\dsp\liquid_firdes_rfsech`](../../docs/core_catalog/bindings/audio.lm2#L29010)

  Design fsech square-root Nyquist filter

  **Call shape [`liquid_firdes_rfsech`](../../docs/core_catalog/bindings/audio.lm2#L29010):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_rfsech(input__k input__m input__beta input__dt input__h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fnyquist.c:193](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/fnyquist.c#L193) · [liquid.h:2852](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2852)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7e9230425ca3c622).

- [`audio\dsp\liquid_firdes_rkaiser`](../../docs/core_catalog/bindings/audio.lm2#L29020)

  Design root-Nyquist Kaiser filter

  **Call shape [`liquid_firdes_rkaiser`](../../docs/core_catalog/bindings/audio.lm2#L29020):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_rkaiser(input__k input__m input__beta input__dt input__h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [rkaiser.c:39](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/rkaiser.c#L39) · [liquid.h:2833](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2833)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fad5b9dca22a8f23).

- [`audio\dsp\liquid_firdes_rrcos`](../../docs/core_catalog/bindings/audio.lm2#L29030)

  Design root-Nyquist raised-cosine filter

  **Call shape [`liquid_firdes_rrcos`](../../docs/core_catalog/bindings/audio.lm2#L29030):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_rrcos(input__k input__m input__beta input__dt input__h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [rrcos.c:32](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/rrcos.c#L32) · [liquid.h:2830](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2830)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a82d0a21670df0e1).

- [`audio\dsp\liquid_firdes_windowf`](../../docs/core_catalog/bindings/audio.lm2#L22975)

  Design FIR filter using generic window/taper method

  **Call shape [`liquid_firdes_windowf`](../../docs/core_catalog/bindings/audio.lm2#L22975):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdes_windowf(input__wtype input__n input__fc input__arg input__h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [firdes.c:266](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdes.c#L266) · [liquid.h:2771](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2771)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fb80f4fd7da1bed4).

- [`audio\dsp\liquid_firdespm_halfband_as`](../../docs/core_catalog/bindings/audio.lm2#L27844)

  Design halfband filter using Parks-McClellan algorithm given the filter length and desired stop-band suppression

  **Call shape [`liquid_firdespm_halfband_as`](../../docs/core_catalog/bindings/audio.lm2#L27844):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdespm_halfband_as(input__m input__as input__h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [firdespm_halfband.c:215](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdespm_halfband.c#L215) · [liquid.h:2762](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2762)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1ab9f1ebb8a25063).

- [`audio\dsp\liquid_firdespm_halfband_ft`](../../docs/core_catalog/bindings/audio.lm2#L27858)

  Design halfband filter using Parks-McClellan algorithm given the filter length and desired transition band

  **Call shape [`liquid_firdespm_halfband_ft`](../../docs/core_catalog/bindings/audio.lm2#L27858):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_firdespm_halfband_ft(input__m input__ft input__h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2753](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2753) · [liquid.h:2758](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2758)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a1914b89e43b1c5c).

- [`audio\dsp\liquid_iirdes`](../../docs/core_catalog/bindings/audio.lm2#L18113)

  IIR filter design template

  **Call shape [`liquid_iirdes`](../../docs/core_catalog/bindings/audio.lm2#L18113):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_iirdes(input__ftype input__btype input__format input__n input__fc input__f0 input__ap input__as input__b input__a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [iirdes.c:570](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/iirdes.c#L570) · [liquid.h:2982](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2982)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_171472f8a094af4c).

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

- [`audio\dsp\iirfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7358)

  Copy object including all internal objects and state

  **Call shape [`iirfilt_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7358):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3968](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3968) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6ab3ec7edfdaf895).

- [`audio\dsp\iirfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25014)

  Create infinite impulse response filter from external coefficients. Note that the number of feed-forward and feed-back coefficients do not need to be equal, but they do need to be non-zero. Furthermore, the first feed-back coefficient \(a_0\) cannot be equal to zero, otherwise the filter will be invalid as this value is factored out from all coefficients. For stability reasons the number of coefficients should reasonably not exceed about 8 for single-precision floating-point.

  **Call shape [`iirfilt_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L25014):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_create(input__b input__nb input__a input__na)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3897](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3897) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dba48ca4fe265ab9).

- [`audio\dsp\iirfilt_cccf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L11492)

  Create simple first-order DC-blocking filter with transfer function \( H(z) = \frac{1 - z^{-1}}{1 - (1-\alpha)z^{-1}} \)

  **Call shape [`iirfilt_cccf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L11492):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_create_dc_blocker(input__alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3954](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3954) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6d926da1205d20e8).

- [`audio\dsp\iirfilt_cccf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L29516)

  Create 8th-order differentiator filter

  **Call shape [`iirfilt_cccf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L29516):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_create_differentiator()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [liquid.h:3951](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3951) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a97d52c632c80d33).

- [`audio\dsp\iirfilt_cccf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L29522)

  Create 8th-order integrator filter

  **Call shape [`iirfilt_cccf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L29522):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_create_integrator()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [liquid.h:3948](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3948) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a5f798f6b0fc3e80).

- [`audio\dsp\iirfilt_cccf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L27440)

  Create simplified low-pass Butterworth IIR filter

  **Call shape [`iirfilt_cccf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L27440):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_create_lowpass(input__order input__fc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3942](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3942) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6cbba6e60e9e9186).

- [`audio\dsp\iirfilt_cccf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L11694)

  Create filter to operate as second-order integrating phase-locked loop (active lag design)

  **Call shape [`iirfilt_cccf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L11694):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_create_pll(input__w input__zeta input__K)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3959](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3959) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_26b724349ef518af).

- [`audio\dsp\iirfilt_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L18036)

  Create IIR filter from design template

  **Call shape [`iirfilt_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L18036):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_create_prototype(input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3923](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3923) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f9d8d2367545f094).

- [`audio\dsp\iirfilt_cccf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L24337)

  Create IIR filter using 2nd-order sections from external coefficients.

  **Call shape [`iirfilt_cccf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L24337):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_create_sos(input__b input__a input__nsos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3914](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3914) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_887eea422096e200).

- [`audio\dsp\iirfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7368)

  Destroy iirfilt object, freeing all internal memory

  **Call shape [`iirfilt_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7368):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3971](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3971) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a02f879b182f8be8).

- [`audio\dsp\iirfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17192)

  Compute filter output given a single input sample

  **Call shape [`iirfilt_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17192):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_execute(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3990](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3990) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_15e469ad60f97c30).

- [`audio\dsp\iirfilt_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17258)

  Execute the filter on a block of input samples; in-place operation is permitted (the input and output buffers may be the same)

  **Call shape [`iirfilt_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17258):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_execute_block(input__q input__x input__n input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3998](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3998) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a75aa1265d7fa01d).

- [`audio\dsp\iirfilt_cccf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L17227)

  Compute complex frequency response of filter object

  **Call shape [`iirfilt_cccf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L17227):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_freqresponse(input__q input__fc input__H)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4015](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4015) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fc62e576076cb6be).

- [`audio\dsp\iirfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7391)

  Return number of coefficients for iirfilt object (maximum between the feed-forward and feed-back coefficients). Note that the filter length = filter order + 1

  **Call shape [`iirfilt_cccf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7391):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_get_length(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4010](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4010) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_66ee32d55eb0c8d7).

- [`audio\dsp\iirfilt_cccf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L17205)

  Compute power spectral density response of filter object in dB

  **Call shape [`iirfilt_cccf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L17205):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_get_psd(input__q input__fc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4023](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4023) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_04d73ba4e8339916).

- [`audio\dsp\iirfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L17240)

  Get output scaling for filter

  **Call shape [`iirfilt_cccf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L17240):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_get_scale(input__q input__scale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3985](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3985) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cfa09b77684e7377).

- [`audio\dsp\iirfilt_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17212)

  Compute and return group delay of filter object

  **Call shape [`iirfilt_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17212):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_groupdelay(input__q input__fc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4029](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4029) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1f30d12a1fa77694).

- [`audio\dsp\iirfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7374)

  Print iirfilt object properties to stdout

  **Call shape [`iirfilt_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7374):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3974](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3974) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0b73af12654e1306).

- [`audio\dsp\iirfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7380)

  Reset iirfilt object internals

  **Call shape [`iirfilt_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7380):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3977](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3977) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5c4b0ab87b37c522).

- [`audio\dsp\iirfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L17177)

  Set output scaling for filter

  **Call shape [`iirfilt_cccf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L17177):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_cccf_set_scale(input__q input__scale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3980](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3980) · [liquid.h:4044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4044)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_84d4f0536c5d227c).

- [`audio\dsp\iirfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7402)

  Copy object including all internal objects and state

  **Call shape [`iirfilt_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7402):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3968](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3968) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_efebcb997acb682a).

- [`audio\dsp\iirfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26700)

  Create infinite impulse response filter from external coefficients. Note that the number of feed-forward and feed-back coefficients do not need to be equal, but they do need to be non-zero. Furthermore, the first feed-back coefficient \(a_0\) cannot be equal to zero, otherwise the filter will be invalid as this value is factored out from all coefficients. For stability reasons the number of coefficients should reasonably not exceed about 8 for single-precision floating-point.

  **Call shape [`iirfilt_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L26700):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_create(input__b input__nb input__a input__na)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3897](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3897) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c5213c569938aae3).

- [`audio\dsp\iirfilt_crcf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L11503)

  Create simple first-order DC-blocking filter with transfer function \( H(z) = \frac{1 - z^{-1}}{1 - (1-\alpha)z^{-1}} \)

  **Call shape [`iirfilt_crcf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L11503):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_create_dc_blocker(input__alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3954](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3954) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_87a943702ac10584).

- [`audio\dsp\iirfilt_crcf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L29531)

  Create 8th-order differentiator filter

  **Call shape [`iirfilt_crcf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L29531):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_create_differentiator()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [liquid.h:3951](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3951) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_266f00211ca19cc9).

- [`audio\dsp\iirfilt_crcf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L29537)

  Create 8th-order integrator filter

  **Call shape [`iirfilt_crcf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L29537):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_create_integrator()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [liquid.h:3948](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3948) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3eceada3c7eb7c0b).

- [`audio\dsp\iirfilt_crcf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L27452)

  Create simplified low-pass Butterworth IIR filter

  **Call shape [`iirfilt_crcf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L27452):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_create_lowpass(input__order input__fc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3942](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3942) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6a9246dac4002952).

- [`audio\dsp\iirfilt_crcf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L11708)

  Create filter to operate as second-order integrating phase-locked loop (active lag design)

  **Call shape [`iirfilt_crcf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L11708):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_create_pll(input__w input__zeta input__K)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3959](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3959) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3675e6b82de432e6).

- [`audio\dsp\iirfilt_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L18060)

  Create IIR filter from design template

  **Call shape [`iirfilt_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L18060):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_create_prototype(input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3923](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3923) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bab63380b5ed3fd9).

- [`audio\dsp\iirfilt_crcf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L26132)

  Create IIR filter using 2nd-order sections from external coefficients.

  **Call shape [`iirfilt_crcf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L26132):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_create_sos(input__b input__a input__nsos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3914](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3914) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b2f9166f12aa60d6).

- [`audio\dsp\iirfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7412)

  Destroy iirfilt object, freeing all internal memory

  **Call shape [`iirfilt_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7412):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3971](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3971) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_89e519f21c706367).

- [`audio\dsp\iirfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17273)

  Compute filter output given a single input sample

  **Call shape [`iirfilt_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17273):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_execute(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3990](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3990) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3114fb1ee36e83eb).

- [`audio\dsp\iirfilt_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17338)

  Execute the filter on a block of input samples; in-place operation is permitted (the input and output buffers may be the same)

  **Call shape [`iirfilt_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17338):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_execute_block(input__q input__x input__n input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3998](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3998) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d3a6b76d983157a5).

- [`audio\dsp\iirfilt_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L17320)

  Compute complex frequency response of filter object

  **Call shape [`iirfilt_crcf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L17320):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_freqresponse(input__q input__fc input__H)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4015](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4015) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5205f1e584292267).

- [`audio\dsp\iirfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7435)

  Return number of coefficients for iirfilt object (maximum between the feed-forward and feed-back coefficients). Note that the filter length = filter order + 1

  **Call shape [`iirfilt_crcf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7435):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_get_length(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4010](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4010) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4865e593d72cfdb1).

- [`audio\dsp\iirfilt_crcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L17286)

  Compute power spectral density response of filter object in dB

  **Call shape [`iirfilt_crcf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L17286):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_get_psd(input__q input__fc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4023](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4023) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2bde63e499122739).

- [`audio\dsp\iirfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L17351)

  Get output scaling for filter

  **Call shape [`iirfilt_crcf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L17351):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_get_scale(input__q input__scale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3985](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3985) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f6a697807dce48f1).

- [`audio\dsp\iirfilt_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17293)

  Compute and return group delay of filter object

  **Call shape [`iirfilt_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17293):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_groupdelay(input__q input__fc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4029](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4029) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_465409cdb8485d86).

- [`audio\dsp\iirfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7418)

  Print iirfilt object properties to stdout

  **Call shape [`iirfilt_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7418):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3974](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3974) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_10a35d770f21b6f5).

- [`audio\dsp\iirfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7424)

  Reset iirfilt object internals

  **Call shape [`iirfilt_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7424):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3977](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3977) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4d2a8e49214cdcc7).

- [`audio\dsp\iirfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L17305)

  Set output scaling for filter

  **Call shape [`iirfilt_crcf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L17305):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_crcf_set_scale(input__q input__scale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3980](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3980) · [liquid.h:4039](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4039)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_62795bb12f7bcb12).

- [`audio\dsp\iirfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7446)

  Copy object including all internal objects and state

  **Call shape [`iirfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7446):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3968](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3968) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_57be17301121f636).

- [`audio\dsp\iirfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26719)

  Create infinite impulse response filter from external coefficients. Note that the number of feed-forward and feed-back coefficients do not need to be equal, but they do need to be non-zero. Furthermore, the first feed-back coefficient \(a_0\) cannot be equal to zero, otherwise the filter will be invalid as this value is factored out from all coefficients. For stability reasons the number of coefficients should reasonably not exceed about 8 for single-precision floating-point.

  **Call shape [`iirfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L26719):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_create(input__b input__nb input__a input__na)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3897](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3897) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4ba8fd4ac877e768).

- [`audio\dsp\iirfilt_rrrf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L11514)

  Create simple first-order DC-blocking filter with transfer function \( H(z) = \frac{1 - z^{-1}}{1 - (1-\alpha)z^{-1}} \)

  **Call shape [`iirfilt_rrrf_create_dc_blocker`](../../docs/core_catalog/bindings/audio.lm2#L11514):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_create_dc_blocker(input__alpha)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3954](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3954) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_089cb1bc2b113e79).

- [`audio\dsp\iirfilt_rrrf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L29546)

  Create 8th-order differentiator filter

  **Call shape [`iirfilt_rrrf_create_differentiator`](../../docs/core_catalog/bindings/audio.lm2#L29546):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_create_differentiator()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [liquid.h:3951](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3951) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_683c778a487d46ef).

- [`audio\dsp\iirfilt_rrrf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L29552)

  Create 8th-order integrator filter

  **Call shape [`iirfilt_rrrf_create_integrator`](../../docs/core_catalog/bindings/audio.lm2#L29552):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_create_integrator()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [liquid.h:3948](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3948) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c0a7653a277ed27f).

- [`audio\dsp\iirfilt_rrrf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L27464)

  Create simplified low-pass Butterworth IIR filter

  **Call shape [`iirfilt_rrrf_create_lowpass`](../../docs/core_catalog/bindings/audio.lm2#L27464):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_create_lowpass(input__order input__fc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3942](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3942) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4ceaccffb4d6697c).

- [`audio\dsp\iirfilt_rrrf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L11722)

  Create filter to operate as second-order integrating phase-locked loop (active lag design)

  **Call shape [`iirfilt_rrrf_create_pll`](../../docs/core_catalog/bindings/audio.lm2#L11722):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_create_pll(input__w input__zeta input__K)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3959](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3959) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5031cfb7a1bb3d5e).

- [`audio\dsp\iirfilt_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L18084)

  Create IIR filter from design template

  **Call shape [`iirfilt_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L18084):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_create_prototype(input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3923](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3923) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_01a8e5d8be610d9f).

- [`audio\dsp\iirfilt_rrrf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L26146)

  Create IIR filter using 2nd-order sections from external coefficients.

  **Call shape [`iirfilt_rrrf_create_sos`](../../docs/core_catalog/bindings/audio.lm2#L26146):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_create_sos(input__b input__a input__nsos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3914](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3914) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_abbc5c457af66e6e).

- [`audio\dsp\iirfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7456)

  Destroy iirfilt object, freeing all internal memory

  **Call shape [`iirfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7456):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3971](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3971) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c7a376c026621be2).

- [`audio\dsp\iirfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17413)

  Compute filter output given a single input sample

  **Call shape [`iirfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17413):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_execute(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3990](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3990) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ab7a009bdc485393).

- [`audio\dsp\iirfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17444)

  Execute the filter on a block of input samples; in-place operation is permitted (the input and output buffers may be the same)

  **Call shape [`iirfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17444):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3998](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3998) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d2102cbe2dcd8ec).

- [`audio\dsp\iirfilt_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L17398)

  Compute complex frequency response of filter object

  **Call shape [`iirfilt_rrrf_freqresponse`](../../docs/core_catalog/bindings/audio.lm2#L17398):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_freqresponse(input__q input__fc input__H)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4015](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4015) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_77c1d1ee1e0928d8).

- [`audio\dsp\iirfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7479)

  Return number of coefficients for iirfilt object (maximum between the feed-forward and feed-back coefficients). Note that the filter length = filter order + 1

  **Call shape [`iirfilt_rrrf_get_length`](../../docs/core_catalog/bindings/audio.lm2#L7479):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_get_length(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4010](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4010) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_924eec9d76327512).

- [`audio\dsp\iirfilt_rrrf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L17364)

  Compute power spectral density response of filter object in dB

  **Call shape [`iirfilt_rrrf_get_psd`](../../docs/core_catalog/bindings/audio.lm2#L17364):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_get_psd(input__q input__fc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4023](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4023) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_48b63c57d0c3cc95).

- [`audio\dsp\iirfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L17426)

  Get output scaling for filter

  **Call shape [`iirfilt_rrrf_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L17426):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_get_scale(input__q input__scale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3985](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3985) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cc6d34676772b74e).

- [`audio\dsp\iirfilt_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17371)

  Compute and return group delay of filter object

  **Call shape [`iirfilt_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17371):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_groupdelay(input__q input__fc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4029](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4029) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4dd5ff2a8644f794).

- [`audio\dsp\iirfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7462)

  Print iirfilt object properties to stdout

  **Call shape [`iirfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7462):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3974](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3974) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4155ed582496446b).

- [`audio\dsp\iirfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7468)

  Reset iirfilt object internals

  **Call shape [`iirfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7468):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3977](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3977) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a9d2210b31c5cb54).

- [`audio\dsp\iirfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L17383)

  Set output scaling for filter

  **Call shape [`iirfilt_rrrf_set_scale`](../../docs/core_catalog/bindings/audio.lm2#L17383):**

  ```lm2
  audio\dsp\liquid_dsp\iirfilt_rrrf_set_scale(input__q input__scale)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3980](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3980) · [liquid.h:4034](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4034)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_84431ba189449465).

<a id="family-dsp-iirfiltsos"></a>
### Second-order sections

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_b`, `_a` | Three numerator and three denominator coefficients of the second-order section. |
| `_x`, `_y` | One input sample and destination for one output sample. |
| `_fc` | Normalized frequency for evaluating group delay. |

- [`audio\dsp\iirfiltsos_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7490)

  Copy object including all internal objects and state

  **Call shape [`iirfiltsos_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7490):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_cccf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4068](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4068) · [liquid.h:4128](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4128)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bed88f9e91f5635b).

- [`audio\dsp\iirfiltsos_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L29717)

  create 2nd-order infinite impulse response filter

  **Call shape [`iirfiltsos_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L29717):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_cccf_create(input__b input__a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4062](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4062) · [liquid.h:4128](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4128)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f55f85fe4cf86041).

- [`audio\dsp\iirfiltsos_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7500)

  destroy iirfiltsos object, freeing all internal memory

  **Call shape [`iirfiltsos_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7500):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_cccf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4079](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4079) · [liquid.h:4128](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4128)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6133e279589d5e7f).

- [`audio\dsp\iirfiltsos_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17459)

  compute filter output

  **Call shape [`iirfiltsos_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17459):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_cccf_execute(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4088](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4088) · [liquid.h:4128](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4128)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3655d19fe2cf4cee).

- [`audio\dsp\iirfiltsos_cccf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L17467)

  compute filter output, direct-form I method

  **Call shape [`iirfiltsos_cccf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L17467):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_cccf_execute_df1(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4096](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4096) · [liquid.h:4128](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4128)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_707ef84f525a8088).

- [`audio\dsp\iirfiltsos_cccf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L17475)

  compute filter output, direct-form II method

  **Call shape [`iirfiltsos_cccf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L17475):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_cccf_execute_df2(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4104](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4104) · [liquid.h:4128](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4128)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_85e026624dc21bbf).

- [`audio\dsp\iirfiltsos_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17488)

  compute and return group delay of filter object

  **Call shape [`iirfiltsos_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17488):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_cccf_groupdelay(input__q input__fc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4112](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4112) · [liquid.h:4128](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4128)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3c303501ffa97df1).

- [`audio\dsp\iirfiltsos_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7506)

  print iirfiltsos object properties to stdout

  **Call shape [`iirfiltsos_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7506):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_cccf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4082](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4082) · [liquid.h:4128](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4128)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_22fda9da52eff7e4).

- [`audio\dsp\iirfiltsos_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7512)

  clear/reset iirfiltsos object internals

  **Call shape [`iirfiltsos_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7512):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_cccf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4085](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4085) · [liquid.h:4128](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4128)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4ddc69b5c4a3f0f7).

- [`audio\dsp\iirfiltsos_cccf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L17503)

  explicitly set 2nd-order IIR filter coefficients

  **Call shape [`iirfiltsos_cccf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L17503):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_cccf_set_coefficients(input__q input__b input__a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4071](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4071) · [liquid.h:4128](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4128)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f47b2e483746ab68).

- [`audio\dsp\iirfiltsos_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7523)

  Copy object including all internal objects and state

  **Call shape [`iirfiltsos_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7523):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_crcf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4068](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4068) · [liquid.h:4123](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4123)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_980f2a134890dd46).

- [`audio\dsp\iirfiltsos_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L29748)

  create 2nd-order infinite impulse response filter

  **Call shape [`iirfiltsos_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L29748):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_crcf_create(input__b input__a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4062](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4062) · [liquid.h:4123](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4123)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9f17d2dce2861778).

- [`audio\dsp\iirfiltsos_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7533)

  destroy iirfiltsos object, freeing all internal memory

  **Call shape [`iirfiltsos_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7533):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_crcf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4079](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4079) · [liquid.h:4123](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4123)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8b390ba193fd8ac).

- [`audio\dsp\iirfiltsos_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17518)

  compute filter output

  **Call shape [`iirfiltsos_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17518):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_crcf_execute(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4088](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4088) · [liquid.h:4123](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4123)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_418de1b6e64c269e).

- [`audio\dsp\iirfiltsos_crcf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L17526)

  compute filter output, direct-form I method

  **Call shape [`iirfiltsos_crcf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L17526):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_crcf_execute_df1(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4096](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4096) · [liquid.h:4123](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4123)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c786075b4689b505).

- [`audio\dsp\iirfiltsos_crcf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L17534)

  compute filter output, direct-form II method

  **Call shape [`iirfiltsos_crcf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L17534):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_crcf_execute_df2(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4104](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4104) · [liquid.h:4123](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4123)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_51332b59f045d3c1).

- [`audio\dsp\iirfiltsos_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17547)

  compute and return group delay of filter object

  **Call shape [`iirfiltsos_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17547):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_crcf_groupdelay(input__q input__fc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4112](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4112) · [liquid.h:4123](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4123)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4d12711665afd291).

- [`audio\dsp\iirfiltsos_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7539)

  print iirfiltsos object properties to stdout

  **Call shape [`iirfiltsos_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7539):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_crcf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4082](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4082) · [liquid.h:4123](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4123)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_de4674e7119f09bd).

- [`audio\dsp\iirfiltsos_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7545)

  clear/reset iirfiltsos object internals

  **Call shape [`iirfiltsos_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7545):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_crcf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4085](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4085) · [liquid.h:4123](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4123)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e857547d35264866).

- [`audio\dsp\iirfiltsos_crcf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L17562)

  explicitly set 2nd-order IIR filter coefficients

  **Call shape [`iirfiltsos_crcf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L17562):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_crcf_set_coefficients(input__q input__b input__a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4071](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4071) · [liquid.h:4123](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4123)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f991b26970849b7f).

- [`audio\dsp\iirfiltsos_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7556)

  Copy object including all internal objects and state

  **Call shape [`iirfiltsos_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7556):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_rrrf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4068](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4068) · [liquid.h:4118](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4118)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cc0a5b69d097f2f3).

- [`audio\dsp\iirfiltsos_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L29760)

  create 2nd-order infinite impulse response filter

  **Call shape [`iirfiltsos_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L29760):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_rrrf_create(input__b input__a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4062](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4062) · [liquid.h:4118](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4118)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_df596f096cf070e0).

- [`audio\dsp\iirfiltsos_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7566)

  destroy iirfiltsos object, freeing all internal memory

  **Call shape [`iirfiltsos_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7566):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_rrrf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4079](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4079) · [liquid.h:4118](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4118)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_612427eb2f9af6c2).

- [`audio\dsp\iirfiltsos_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17590)

  compute filter output

  **Call shape [`iirfiltsos_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17590):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_rrrf_execute(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4088](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4088) · [liquid.h:4118](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4118)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_46a5b54d11316a16).

- [`audio\dsp\iirfiltsos_rrrf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L17598)

  compute filter output, direct-form I method

  **Call shape [`iirfiltsos_rrrf_execute_df1`](../../docs/core_catalog/bindings/audio.lm2#L17598):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_rrrf_execute_df1(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4096](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4096) · [liquid.h:4118](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4118)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1fd470a31396f526).

- [`audio\dsp\iirfiltsos_rrrf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L17606)

  compute filter output, direct-form II method

  **Call shape [`iirfiltsos_rrrf_execute_df2`](../../docs/core_catalog/bindings/audio.lm2#L17606):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_rrrf_execute_df2(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4104](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4104) · [liquid.h:4118](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4118)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e509f1f28a0cf488).

- [`audio\dsp\iirfiltsos_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17575)

  compute and return group delay of filter object

  **Call shape [`iirfiltsos_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17575):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_rrrf_groupdelay(input__q input__fc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4112](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4112) · [liquid.h:4118](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4118)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a221c7613609bc8a).

- [`audio\dsp\iirfiltsos_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7572)

  print iirfiltsos object properties to stdout

  **Call shape [`iirfiltsos_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7572):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_rrrf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4082](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4082) · [liquid.h:4118](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4118)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f64d11be41a7c085).

- [`audio\dsp\iirfiltsos_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7578)

  clear/reset iirfiltsos object internals

  **Call shape [`iirfiltsos_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7578):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_rrrf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4085](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4085) · [liquid.h:4118](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4118)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b20b8ef1fe89ecf3).

- [`audio\dsp\iirfiltsos_rrrf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L17621)

  explicitly set 2nd-order IIR filter coefficients

  **Call shape [`iirfiltsos_rrrf_set_coefficients`](../../docs/core_catalog/bindings/audio.lm2#L17621):**

  ```lm2
  audio\dsp\liquid_dsp\iirfiltsos_rrrf_set_coefficients(input__q input__b input__a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4071](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4071) · [liquid.h:4118](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4118)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_53df9d715b13434a).

<a id="family-dsp-hilbert"></a>
### Hilbert transforms

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | Hilbert decimator: `2×_n` real input samples → `_n` complex outputs. Interpolator: `_n` complex inputs → `2×_n` real outputs. |
| `_ftype`, `_as`, `_ap` | FIR semi-length or IIR prototype type; attenuation/ripple are in dB. |

- [`audio\dsp\iirhilbf_c2r_execute`](../../docs/core_catalog/bindings/audio.lm2#L17636)

  Execute Hilbert transform (complex to real)

  **Call shape [`iirhilbf_c2r_execute`](../../docs/core_catalog/bindings/audio.lm2#L17636):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_c2r_execute(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3744](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3744) · [liquid.h:3800](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3800)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bbc86634a5a64948).

- [`audio\dsp\iirhilbf_c2r_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17676)

  Execute Hilbert transform (complex to real) on a block of samples

  **Call shape [`iirhilbf_c2r_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17676):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_c2r_execute_block(input__q input__x input__n input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3752](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3752) · [liquid.h:3800](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3800)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d47842fb32c8b4a5).

- [`audio\dsp\iirhilbf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7589)

  Copy object including all internal objects and state

  **Call shape [`iirhilbf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7589):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3709](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3709) · [liquid.h:3800](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3800)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_06031fdb66c1548b).

- [`audio\dsp\iirhilbf_create`](../../docs/core_catalog/bindings/audio.lm2#L18130)

  Create a iirhilb object with a particular filter type, order, and desired pass- and stop-band attenuation.

  **Call shape [`iirhilbf_create`](../../docs/core_catalog/bindings/audio.lm2#L18130):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_create(input__ftype input__n input__ap input__as)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3698](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3698) · [liquid.h:3800](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3800)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_56b053aa2803171d).

- [`audio\dsp\iirhilbf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30393)

  Create a default iirhilb object with a particular filter order.

  **Call shape [`iirhilbf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30393):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_create_default(input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3712](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3712) · [liquid.h:3800](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3800)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0f9e1651450232d2).

- [`audio\dsp\iirhilbf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L17700)

  Execute Hilbert transform decimator (real to complex)

  **Call shape [`iirhilbf_decim_execute`](../../docs/core_catalog/bindings/audio.lm2#L17700):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_decim_execute(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3762](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3762) · [liquid.h:3800](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3800)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_13686fc3217d9321).

- [`audio\dsp\iirhilbf_decim_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17717)

  Execute Hilbert transform decimator (real to complex) on a block of samples

  **Call shape [`iirhilbf_decim_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17717):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_decim_execute_block(input__q input__x input__n input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3770](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3770) · [liquid.h:3800](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3800)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ebb354da26f926ed).

- [`audio\dsp\iirhilbf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7599)

  Destroy finite impulse response Hilbert transform, freeing all internally-allocated memory and objects.

  **Call shape [`iirhilbf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7599):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3716](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3716) · [liquid.h:3800](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3800)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0148bb9754f390ab).

- [`audio\dsp\iirhilbf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L17644)

  Execute Hilbert transform interpolator (real to complex)

  **Call shape [`iirhilbf_interp_execute`](../../docs/core_catalog/bindings/audio.lm2#L17644):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_interp_execute(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3781](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3781) · [liquid.h:3800](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3800)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eaaf6621cd9f57ff).

- [`audio\dsp\iirhilbf_interp_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17685)

  Execute Hilbert transform interpolator (complex to real) on a block of samples

  **Call shape [`iirhilbf_interp_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17685):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_interp_execute_block(input__q input__x input__n input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3789](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3789) · [liquid.h:3800](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3800)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_431343c1135cae17).

- [`audio\dsp\iirhilbf_print`](../../docs/core_catalog/bindings/audio.lm2#L7605)

  Print iirhilb object internals to stdout

  **Call shape [`iirhilbf_print`](../../docs/core_catalog/bindings/audio.lm2#L7605):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3720](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3720) · [liquid.h:3800](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3800)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_86d392ab90bbca34).

- [`audio\dsp\iirhilbf_r2c_execute`](../../docs/core_catalog/bindings/audio.lm2#L17659)

  Execute Hilbert transform (real to complex)

  **Call shape [`iirhilbf_r2c_execute`](../../docs/core_catalog/bindings/audio.lm2#L17659):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_r2c_execute(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3726](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3726) · [liquid.h:3800](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3800)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d93e5dc257ad87be).

- [`audio\dsp\iirhilbf_r2c_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17726)

  Execute Hilbert transform (real to complex) on a block of samples

  **Call shape [`iirhilbf_r2c_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17726):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_r2c_execute_block(input__q input__x input__n input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3734](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3734) · [liquid.h:3800](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3800)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_92e5103f2b16e543).

- [`audio\dsp\iirhilbf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7611)

  Reset iirhilb object internal state

  **Call shape [`iirhilbf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7611):**

  ```lm2
  audio\dsp\liquid_dsp\iirhilbf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3723](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3723) · [liquid.h:3800](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3800)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5b5b21be41b7a071).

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

- [`audio\dsp\iirinterp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7622)

  Copy object including all internal objects and state

  **Call shape [`iirinterp_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7622):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_cccf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4482](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4482) · [liquid.h:4529](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4529)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b832d9d742c8849e).

- [`audio\dsp\iirinterp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L28236)

  Create infinite impulse response interpolator from external coefficients. Note that the number of feed-forward and feed-back coefficients do not need to be equal, but they do need to be non-zero. Furthermore, the first feed-back coefficient \(a_0\) cannot be equal to zero, otherwise the filter will be invalid as this value is factored out from all coefficients. For stability reasons the number of coefficients should reasonably not exceed about 8 for single-precision floating-point.

  **Call shape [`iirinterp_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L28236):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_cccf_create(input__M input__b input__nb input__a input__na)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4435](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4435) · [liquid.h:4529](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4529)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3b2fb7f3966b13e4).

- [`audio\dsp\iirinterp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L29833)

  Create interpolator object with default Butterworth prototype

  **Call shape [`iirinterp_cccf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L29833):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_cccf_create_default(input__M input__order)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4455](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4455) · [liquid.h:4529](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4529)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a756881d3259e3f2).

- [`audio\dsp\iirinterp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L27265)

  Create IIR interpolator from prototype

  **Call shape [`iirinterp_cccf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L27265):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_cccf_create_prototype(input__M input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4461](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4461) · [liquid.h:4529](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4529)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cdaf7a2859bf96bb).

- [`audio\dsp\iirinterp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7632)

  Destroy interpolator object and free internal memory

  **Call shape [`iirinterp_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7632):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_cccf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4485](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4485) · [liquid.h:4529](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4529)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4374b2abdbd66b38).

- [`audio\dsp\iirinterp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17741)

  Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)

  **Call shape [`iirinterp_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17741):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_cccf_execute(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4494](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4494) · [liquid.h:4529](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4529)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_30a5a57e160e1db5).

- [`audio\dsp\iirinterp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17771)

  Execute interpolation on block of input samples

  **Call shape [`iirinterp_cccf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17771):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_cccf_execute_block(input__q input__x input__n input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4503](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4503) · [liquid.h:4529](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4529)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_140f302dfb0e1077).

- [`audio\dsp\iirinterp_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17754)

  Compute and return group delay of object

  **Call shape [`iirinterp_cccf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17754):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_cccf_groupdelay(input__q input__fc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4513](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4513) · [liquid.h:4529](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4529)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a33249ad7ff16934).

- [`audio\dsp\iirinterp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7638)

  Print interpolator object internals to stdout

  **Call shape [`iirinterp_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L7638):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_cccf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4488](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4488) · [liquid.h:4529](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4529)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e58def10e6c8a86c).

- [`audio\dsp\iirinterp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7644)

  Reset interpolator object

  **Call shape [`iirinterp_cccf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7644):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_cccf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4491](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4491) · [liquid.h:4529](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4529)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b4fa7cb3f75932ae).

- [`audio\dsp\iirinterp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7655)

  Copy object including all internal objects and state

  **Call shape [`iirinterp_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7655):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_crcf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4482](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4482) · [liquid.h:4524](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4524)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ec932455b6464e3f).

- [`audio\dsp\iirinterp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L28513)

  Create infinite impulse response interpolator from external coefficients. Note that the number of feed-forward and feed-back coefficients do not need to be equal, but they do need to be non-zero. Furthermore, the first feed-back coefficient \(a_0\) cannot be equal to zero, otherwise the filter will be invalid as this value is factored out from all coefficients. For stability reasons the number of coefficients should reasonably not exceed about 8 for single-precision floating-point.

  **Call shape [`iirinterp_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L28513):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_crcf_create(input__M input__b input__nb input__a input__na)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4435](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4435) · [liquid.h:4524](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4524)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9793eefb841489d2).

- [`audio\dsp\iirinterp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L29845)

  Create interpolator object with default Butterworth prototype

  **Call shape [`iirinterp_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L29845):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_crcf_create_default(input__M input__order)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4455](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4455) · [liquid.h:4524](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4524)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e583350925eddc4d).

- [`audio\dsp\iirinterp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L27291)

  Create IIR interpolator from prototype

  **Call shape [`iirinterp_crcf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L27291):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_crcf_create_prototype(input__M input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4461](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4461) · [liquid.h:4524](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4524)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d6663cc2a424d91).

- [`audio\dsp\iirinterp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7665)

  Destroy interpolator object and free internal memory

  **Call shape [`iirinterp_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7665):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_crcf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4485](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4485) · [liquid.h:4524](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4524)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bdca21278ea09bd1).

- [`audio\dsp\iirinterp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17786)

  Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)

  **Call shape [`iirinterp_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17786):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_crcf_execute(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4494](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4494) · [liquid.h:4524](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4524)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_723d944c0614b79a).

- [`audio\dsp\iirinterp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17816)

  Execute interpolation on block of input samples

  **Call shape [`iirinterp_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17816):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_crcf_execute_block(input__q input__x input__n input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4503](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4503) · [liquid.h:4524](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4524)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_781885c46e2b9b8a).

- [`audio\dsp\iirinterp_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17799)

  Compute and return group delay of object

  **Call shape [`iirinterp_crcf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17799):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_crcf_groupdelay(input__q input__fc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4513](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4513) · [liquid.h:4524](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4524)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d332240456ae23e2).

- [`audio\dsp\iirinterp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7671)

  Print interpolator object internals to stdout

  **Call shape [`iirinterp_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L7671):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_crcf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4488](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4488) · [liquid.h:4524](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4524)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_97871099d92dbec7).

- [`audio\dsp\iirinterp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7677)

  Reset interpolator object

  **Call shape [`iirinterp_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7677):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_crcf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4491](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4491) · [liquid.h:4524](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4524)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3ffb3685db6520de).

- [`audio\dsp\iirinterp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7688)

  Copy object including all internal objects and state

  **Call shape [`iirinterp_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L7688):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_rrrf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4482](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4482) · [liquid.h:4519](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4519)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_604977bb147f2ecf).

- [`audio\dsp\iirinterp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L28534)

  Create infinite impulse response interpolator from external coefficients. Note that the number of feed-forward and feed-back coefficients do not need to be equal, but they do need to be non-zero. Furthermore, the first feed-back coefficient \(a_0\) cannot be equal to zero, otherwise the filter will be invalid as this value is factored out from all coefficients. For stability reasons the number of coefficients should reasonably not exceed about 8 for single-precision floating-point.

  **Call shape [`iirinterp_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L28534):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_rrrf_create(input__M input__b input__nb input__a input__na)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4435](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4435) · [liquid.h:4519](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4519)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0cdfc5a18edfb57d).

- [`audio\dsp\iirinterp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L29857)

  Create interpolator object with default Butterworth prototype

  **Call shape [`iirinterp_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L29857):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_rrrf_create_default(input__M input__order)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4455](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4455) · [liquid.h:4519](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4519)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_691eb069a440f3f6).

- [`audio\dsp\iirinterp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L27317)

  Create IIR interpolator from prototype

  **Call shape [`iirinterp_rrrf_create_prototype`](../../docs/core_catalog/bindings/audio.lm2#L27317):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_rrrf_create_prototype(input__M input__ftype input__btype input__format input__order input__fc input__f0 input__ap input__as)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4461](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4461) · [liquid.h:4519](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4519)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_71538ce751a1b8f4).

- [`audio\dsp\iirinterp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7698)

  Destroy interpolator object and free internal memory

  **Call shape [`iirinterp_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L7698):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_rrrf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4485](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4485) · [liquid.h:4519](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4519)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_12245c799040fe02).

- [`audio\dsp\iirinterp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17844)

  Execute interpolation on single input sample and write \(M\) output samples (\(M\) is the interpolation factor)

  **Call shape [`iirinterp_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L17844):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_rrrf_execute(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4494](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4494) · [liquid.h:4519](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4519)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dd04a1b8c86e9d05).

- [`audio\dsp\iirinterp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17861)

  Execute interpolation on block of input samples

  **Call shape [`iirinterp_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L17861):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4503](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4503) · [liquid.h:4519](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4519)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bd9f37ed3dceaf5a).

- [`audio\dsp\iirinterp_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17829)

  Compute and return group delay of object

  **Call shape [`iirinterp_rrrf_groupdelay`](../../docs/core_catalog/bindings/audio.lm2#L17829):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_rrrf_groupdelay(input__q input__fc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4513](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4513) · [liquid.h:4519](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4519)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0691e72cc69a7942).

- [`audio\dsp\iirinterp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7704)

  Print interpolator object internals to stdout

  **Call shape [`iirinterp_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L7704):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_rrrf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4488](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4488) · [liquid.h:4519](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4519)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4639f9321fde3eaf).

- [`audio\dsp\iirinterp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7710)

  Reset interpolator object

  **Call shape [`iirinterp_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L7710):**

  ```lm2
  audio\dsp\liquid_dsp\iirinterp_rrrf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4491](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4491) · [liquid.h:4519](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4519)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_640bbc83219e6102).

<a id="family-dsp-filter-analysis"></a>
### Filter characteristics

| Arguments | Meaning and use |
| --- | --- |
| `_h`, `_h_len` | Filter coefficients and their count. |
| `_g`, `_g_len`, `_lag` | Second filter and its length for correlation; `_lag` is a sample offset. |
| `_fc`, `_H`, `_nfft` | Normalized frequency, complex-response destination and FFT size for response evaluation. |
| `_rms`, `_max` | Output RMS and maximum values of the characteristic computed by the selected function. |

- [`audio\dsp\liquid_filter_autocorr`](../../docs/core_catalog/bindings/audio.lm2#L26514)

  liquid_filter_autocorr()

  **Call shape [`liquid_filter_autocorr`](../../docs/core_catalog/bindings/audio.lm2#L26514):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_filter_autocorr(input__h input__h_len input__lag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [firdes.c:492](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdes.c#L492) · [liquid.h:2879](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2879)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bb3d0c17aae3734f).

- [`audio\dsp\liquid_filter_crosscorr`](../../docs/core_catalog/bindings/audio.lm2#L26757)

  liquid_filter_crosscorr()

  **Call shape [`liquid_filter_crosscorr`](../../docs/core_catalog/bindings/audio.lm2#L26757):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_filter_crosscorr(input__h input__h_len input__g input__g_len input__lag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [firdes.c:522](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdes.c#L522) · [liquid.h:2890](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2890)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bc5bc098c9c19d9e).

- [`audio\dsp\liquid_filter_energy`](../../docs/core_catalog/bindings/audio.lm2#L26499)

  Compute relative out-of-band energy

  **Call shape [`liquid_filter_energy`](../../docs/core_catalog/bindings/audio.lm2#L26499):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_filter_energy(input__h input__h_len input__fc input__nfft)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [firdes.c:615](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdes.c#L615) · [liquid.h:2921](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2921)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c8364b87c175e8a7).

- [`audio\dsp\liquid_filter_isi`](../../docs/core_catalog/bindings/audio.lm2#L27016)

  liquid_filter_isi()

  **Call shape [`liquid_filter_isi`](../../docs/core_catalog/bindings/audio.lm2#L27016):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_filter_isi(input__h input__k input__m input__rms input__max)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [firdes.c:575](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/firdes.c#L575) · [liquid.h:2905](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2905)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_530fbdcccb9f56fe).

- [`audio\dsp\liquid_freqrespcf`](../../docs/core_catalog/bindings/audio.lm2#L24742)

  Get static frequency response from filter coefficients at particular frequency with complex coefficients

  **Call shape [`liquid_freqrespcf`](../../docs/core_catalog/bindings/audio.lm2#L24742):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_freqrespcf(input__h input__h_len input__fc input__H)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2943](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2943) · [liquid.h:2949](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2949)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_16e5e76aae4d02ac).

- [`audio\dsp\liquid_freqrespf`](../../docs/core_catalog/bindings/audio.lm2#L26457)

  Get static frequency response from filter coefficients at particular frequency with real-valued coefficients

  **Call shape [`liquid_freqrespf`](../../docs/core_catalog/bindings/audio.lm2#L26457):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_freqrespf(input__h input__h_len input__fc input__H)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:2932](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2932) · [liquid.h:2938](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L2938)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6d6666447cca4f27).

- [`audio\dsp\liquid_levinson`](../../docs/core_catalog/bindings/audio.lm2#L26651)

  solve the Yule-Walker equations using Levinson-Durbin recursion for _symmetric_ autocorrelation

  **Call shape [`liquid_levinson`](../../docs/core_catalog/bindings/audio.lm2#L26651):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_levinson(input__r input__p input__a input__e)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lpc.c:69](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/lpc.c#L69) · [liquid.h:3195](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3195)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a6c9fe3fefa004f6).

- [`audio\dsp\liquid_lpc`](../../docs/core_catalog/bindings/audio.lm2#L27033)

  linear prediction

  **Call shape [`liquid_lpc`](../../docs/core_catalog/bindings/audio.lm2#L27033):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lpc(input__x input__n input__p input__a input__g)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lpc.c:34](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/filter/src/lpc.c#L34) · [liquid.h:3179](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3179)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f02b66c8a16d644b).

<a id="family-dsp-ordfilt"></a>
### Order statistics

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_n`, `_k`, `_m` | Window length and selected rank; the constructor specifies a window of `_n` or `2×_m+1`. |
| `_x`, `_y`, `_n` | Input `_x` and output `_y` samples; block forms process `_n` elements. |

- [`audio\dsp\ordfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L8934)

  Copy object including all internal objects and state

  **Call shape [`ordfilt_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L8934):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:5687](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5687) · [liquid.h:5738](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5738)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b6d2ad944d6ef065).

- [`audio\dsp\ordfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L30341)

  Create a order-statistic filter (ordfilt) object by specifying the buffer size and appropriate sample index of order statistic.

  **Call shape [`ordfilt_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L30341):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_create(input__n input__k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:5676](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5676) · [liquid.h:5738](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5738)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e63ea472b822ee87).

- [`audio\dsp\ordfilt_rrrf_create_medfilt`](../../docs/core_catalog/bindings/audio.lm2#L30260)

  Create a median filter by specifying buffer semi-length.

  **Call shape [`ordfilt_rrrf_create_medfilt`](../../docs/core_catalog/bindings/audio.lm2#L30260):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_create_medfilt(input__m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:5683](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5683) · [liquid.h:5738](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5738)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d92ffab98b3a9b0f).

- [`audio\dsp\ordfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8944)

  Destroy filter object and free all internal memory

  **Call shape [`ordfilt_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L8944):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:5690](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5690) · [liquid.h:5738](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5738)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_99b54beec7d06f1b).

- [`audio\dsp\ordfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L19751)

  Execute on the filter's internal buffer

  **Call shape [`ordfilt_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L19751):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_execute(input__q input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:5713](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5713) · [liquid.h:5738](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5738)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3295943aae9b33bc).

- [`audio\dsp\ordfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L19784)

  Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`ordfilt_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L19784):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:5727](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5727) · [liquid.h:5738](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5738)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2726d7cbb51a2897).

- [`audio\dsp\ordfilt_rrrf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L19738)

  Execute filter on one sample, equivalent to push() and execute()

  **Call shape [`ordfilt_rrrf_execute_one`](../../docs/core_catalog/bindings/audio.lm2#L19738):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_execute_one(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:5719](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5719) · [liquid.h:5738](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5738)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8f3b2709397e6fef).

- [`audio\dsp\ordfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L8950)

  Print filter object information to stdout

  **Call shape [`ordfilt_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L8950):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:5696](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5696) · [liquid.h:5738](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5738)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c9edd97f126cf422).

- [`audio\dsp\ordfilt_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L19723)

  Push sample into filter object's internal buffer

  **Call shape [`ordfilt_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L19723):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_push(input__q input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:5699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5699) · [liquid.h:5738](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5738)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2e334bd17d4312a8).

- [`audio\dsp\ordfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L8956)

  Reset filter object's internal buffer

  **Call shape [`ordfilt_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L8956):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:5693](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5693) · [liquid.h:5738](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5738)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b437fcc5cdbf9753).

- [`audio\dsp\ordfilt_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L19766)

  Write block of samples into object's internal buffer

  **Call shape [`ordfilt_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L19766):**

  ```lm2
  audio\dsp\liquid_dsp\ordfilt_rrrf_write(input__q input__x input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:5705](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5705) · [liquid.h:5738](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L5738)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f3523466aba4fbc7).

<a id="family-dsp-resamp2"></a>
### Factor-of-two rate changes

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y0`, `_y1` | Two input samples `_x` and the bank’s low-pass `_y0` and high-pass `_y1` outputs. |

- [`audio\dsp\resamp2_cccf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L20343)

  Execute resampler as half-band filter for a single input sample \(x\) where \(y_0\) is the output of the effective low-pass filter, and \(y_1\) is the output of the effective high-pass filter.

  **Call shape [`resamp2_cccf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L20343):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_cccf_filter_execute(input__q input__x input__y0 input__y1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4815](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4815) · [liquid.h:4876](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4876)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5fa3003f71bfeae4).

- [`audio\dsp\resamp2_crcf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L20440)

  Execute resampler as half-band filter for a single input sample \(x\) where \(y_0\) is the output of the effective low-pass filter, and \(y_1\) is the output of the effective high-pass filter.

  **Call shape [`resamp2_crcf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L20440):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_crcf_filter_execute(input__q input__x input__y0 input__y1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4815](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4815) · [liquid.h:4871](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4871)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_57460425a7c8ca2b).

- [`audio\dsp\resamp2_rrrf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L20578)

  Execute resampler as half-band filter for a single input sample \(x\) where \(y_0\) is the output of the effective low-pass filter, and \(y_1\) is the output of the effective high-pass filter.

  **Call shape [`resamp2_rrrf_filter_execute`](../../docs/core_catalog/bindings/audio.lm2#L20578):**

  ```lm2
  audio\dsp\liquid_dsp\resamp2_rrrf_filter_execute(input__q input__x input__y0 input__y1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:4815](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4815) · [liquid.h:4866](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L4866)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4e7e437a0ab37ed2).

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
